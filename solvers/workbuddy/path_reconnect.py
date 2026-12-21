"""Path reconnect solver (PLAN R56 follow-up): replace shared values using a donor program.

Implements the new route described in PLAN.md (commit 3ec848d):
- select a donor Q for P0 (L <= len(Q) <= L+2, d>=2, first per value-set);
- for each shared value h in H(P)∩H(P0) absent from Q, ban h and search a
  beam of working sets W (old V plus newly added values) with closure over
  allowed values, expanding along Q and by inverse arithmetic;
- when all targets are reachable, trace, prune, schedule/repack, replay and
  keep strictly shorter complete programs; iterate up to 4 replacements.

Only local CPU, no Kaggle submission.
"""

import argparse
import csv
import hashlib
import json
import os
import random
import sys
import time
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from frontier import load_puzzles, read_bank, replay, peak_live  # noqa: E402
import splice  # noqa: E402
import tail_join  # noqa: E402

OPS = "+-*/"
POOL_PATH = ROOT / "data" / "wb_r54" / "pool.json"


def ev(op, a, b, limit=None):
    """Evaluate a legal op; return None if illegal. Subtraction strict >, division exact."""
    if a is None or b is None:
        return None
    if op == "+":
        r = a + b
    elif op == "-":
        if a <= b:
            return None
        r = a - b
    elif op == "*":
        r = a * b
    elif op == "/":
        if b == 0 or a % b:
            return None
        r = a // b
    else:
        return None
    if r < 1 or (limit is not None and r > limit):
        return None
    return r


def replay_graph(puzzle, program):
    """Return (registers step values, produced list, vals set, first recipe map, duplicates)."""
    start = puzzle["start"]
    regs = list(start) + [None] * (48 - len(start))
    produced = []
    seen = set(start)
    graph = {}
    dup = 0
    limit = puzzle["limit"]
    for op, i, j, d in program:
        a, b = regs[i], regs[j]
        r = ev(op, a, b, limit)
        if r is None:
            raise ValueError("illegal instruction during replay_graph")
        regs[d] = r
        produced.append(r)
        if r in seen:
            dup += 1
        else:
            seen.add(r)
            graph.setdefault(r, (op, a, b))
    return regs, produced, seen, graph, dup


def shared_values(puzzle, program):
    """H(P): non-start non-target values read by >=2 distinct instructions."""
    regs = list(puzzle["start"]) + [None] * (48 - len(puzzle["start"]))
    start = set(puzzle["start"])
    goal = puzzle["goal"]
    uses = {}
    limit = puzzle["limit"]
    for op, i, j, d in program:
        a, b = regs[i], regs[j]
        r = ev(op, a, b, limit)
        regs[d] = r
        for x in {a, b}:
            if x not in start and x not in goal:
                uses[x] = uses.get(x, 0) + 1
    return {v for v, c in uses.items() if c >= 2}, uses


def donor_candidates(puzzle, P, L, pool_list):
    """Qualified donors in original order, first legal per value set; plus short rows."""
    H, _ = shared_values(puzzle, P)
    seen_sets = set()
    out = []
    short_rows = []
    for idx, q in enumerate(pool_list):
        try:
            vals = replay(puzzle, q)
        except Exception:
            continue
        if len(q) < L:
            short_rows.append((idx, len(q)))
        if not (L <= len(q) <= L + 2):
            continue
        qset = frozenset(vals)
        if qset in seen_sets:
            continue
        seen_sets.add(qset)
        d = sum(1 for h in H if h not in vals)
        if d >= 2:
            out.append({"idx": idx, "len": len(q), "d": d, "prog": q, "vals": vals, "qset": qset})
    return out, short_rows


def pick_donors(cands):
    """Two trials: shortest first and max-d first; tie-break other metric then index."""
    if not cands:
        return None, None
    s1 = sorted(cands, key=lambda c: (c["len"], -c["d"], c["idx"]))
    s2 = sorted(cands, key=lambda c: (-c["d"], c["len"], c["idx"]))
    q1 = s1[0]
    q2 = s2[0]
    if q2["idx"] == q1["idx"] and len(s2) > 1:
        q2 = s2[1]
    return q1, q2


def build_q_graph(puzzle, qprog):
    """Map value -> (op,a,b,pc1) using last/first real instruction; q may be legal."""
    start = puzzle["start"]
    regs = list(start) + [None] * (48 - len(start))
    qmap = {}
    qvals = set(start)
    limit = puzzle["limit"]
    for pc, (op, i, j, d) in enumerate(qprog, start=1):
        a, b = regs[i], regs[j]
        r = ev(op, a, b, limit)
        if r is None:
            raise ValueError("illegal donor")
        regs[d] = r
        qvals.add(r)
        if r not in qmap:
            qmap[r] = (op, a, b, pc)
    return qmap, qvals


def closure(puzzle, W, banned, pref_sources=(), allowed=None):
    """Forward closure from S over allowed values W\\banned. Returns (K, wit)."""
    start = puzzle["start"]
    S = set(start)
    limit = puzzle["limit"]
    producible = set(W) - set(banned) - S
    if allowed is not None:
        producible &= set(allowed)
    K = set(S)
    wit = {}
    queue = deque()
    # Pre-seeded preferred recipes are tried first as new values become available.
    pref_list = list(pref_sources)

    def try_pref():
        added = []
        for src in pref_list:
            for v, rec in src.items():
                if v in K or v not in producible:
                    continue
                op, a, b = rec[0], rec[1], rec[2]
                if a in K and b in K and ev(op, a, b, limit) == v:
                    K.add(v)
                    wit[v] = (op, a, b)
                    addv = v
                    added.append(addv)
        return added

    def add_new(r, op, a, b):
        if r in producible and r not in K:
            K.add(r)
            wit[r] = (op, a, b)
            queue.append(r)
            return True
        return False

    # initial values in queue to combine among S
    for v in start:
        queue.append(v)
    while True:
        for v in try_pref():
            queue.append(v)
        while queue:
            a = queue.popleft()
            for b in list(K):
                if a == b:
                    # only sum/product/div (=1)
                    r = a + a
                    if r <= limit:
                        add_new(r, "+", a, a)
                    r = a * a
                    if r <= limit:
                        add_new(r, "*", a, a)
                    if 1 not in K:
                        add_new(1, "/", a, a)
                    continue
                r = a + b
                if r <= limit:
                    add_new(r, "+", a, b)
                r = a * b
                if r <= limit:
                    add_new(r, "*", a, b)
                if a > b:
                    add_new(a - b, "-", a, b)
                else:
                    add_new(b - a, "-", b, a)
                if a % b == 0:
                    add_new(a // b, "/", a, b)
                if b % a == 0:
                    add_new(b // a, "/", b, a)
        # pref may add more
        more = try_pref()
        if not more and not queue:
            # ensure queue drained above; if more added loop
            if not more:
                # re-check pref added in loop? try_pref called at top next iter only if more
                # But if try_pref returned empty now and queue empty, stable.
                break
            for v in more:
                queue.append(v)
        else:
            for v in more:
                queue.append(v)
    return K, wit


def one_step_map(K, limit):
    """F1: value -> first executable (op,a,b) from two operands in K."""
    arr = sorted(K)
    res = {}
    n = len(arr)
    for i in range(n):
        a = arr[i]
        for j in range(i, n):
            b = arr[j]
            if a == b:
                cand = []
                if a + a <= limit:
                    cand.append((a + a, "+", a, a))
                if a * a <= limit:
                    cand.append((a * a, "*", a, a))
                if a > 0 and a % a == 0:
                    cand.append((1, "/", a, a))
                for r, op, x, y in cand:
                    if r not in res:
                        res[r] = (op, x, y)
                continue
            if a + b <= limit and (a + b) not in res:
                res[a + b] = ("+", a, b)
            if a * b <= limit and (a * b) not in res:
                res[a * b] = ("*", a, b)
            if a > b and (a - b) not in res:
                res[a - b] = ("-", a, b)
            if a % b == 0 and (a // b) not in res:
                res[a // b] = ("/", a, b)
            if b % a == 0 and (b // a) not in res:
                res[b // a] = ("/", b, a)
    return res


def inverse_options(y, a, limit):
    """All x such that y = a op x or x op a; yield (x, op, left, right)."""
    out = []

    def ok(x, op, l, r):
        if x is None or not (1 <= x <= limit) or x == y:
            return
        if ev(op, l, r, limit) == y:
            out.append((x, op, l, r))

    # y = a + x ; y = a - x ; y = x - a
    ok(y - a, "+", a, y - a)
    ok(a - y, "-", a, a - y)
    ok(y + a, "-", y + a, a)
    # y = a * x
    if a and y % a == 0:
        ok(y // a, "*", a, y // a)
    # y = a / x -> x = a / y
    if y and a % y == 0:
        ok(a // y, "/", a, a // y)
    # y = x / a -> x = a * y
    if a * y <= limit:
        ok(a * y, "/", a * y, a)
    # de-dup x keep first
    seen = set()
    res = []
    for item in out:
        if item[0] in seen:
            continue
        seen.add(item[0])
        res.append(item)
    return res


def parse_prog(val):
    return [list(step) for step in json.loads(val)]


def h_priority(puzzle, P, h):
    _, uses = shared_values(puzzle, P)
    c = uses.get(h, 0)
    # 2 or 3 uses first, then fewer affected targets
    return (0 if c in (2, 3) else 1, c, h)


def affected_targets(puzzle, P, h):
    graph = replay_graph(puzzle, P)[3]
    # values whose ancestry includes h
    memo = {}

    def has(v, stack=frozenset()):
        if v == h:
            return True
        if v in memo:
            return memo[v]
        if v in puzzle["start"]:
            return False
        rec = graph.get(v)
        if rec is None:
            return False
        _, a, b = rec
        r = has(a) or has(b)
        memo[v] = r
        return r

    return sum(1 for t in puzzle["goal"] if has(t))


class Solver:
    def __init__(self, puzzle, P0, Q, budget_s, seed=0, restrict=False):
        self.p = puzzle
        self.start = set(puzzle["start"])
        self.T = set(puzzle["goal"])
        self.limit = puzzle["limit"]
        self.P0 = P0
        self.L = len(P0)
        self.Q = Q
        self.qmap, self.qvals = build_q_graph(puzzle, Q)
        self.V0 = set(replay_graph(puzzle, P0)[1]) - self.start
        self.H0, self.uses0 = shared_values(puzzle, P0)
        self.p0graph = replay_graph(puzzle, P0)[3]
        self.old_use = {}
        for op, i, j, d in P0:
            a, b = P0_regs(P0, self) if False else (None, None)
        # operand usage counts from real P0 replay
        regs = list(puzzle["start"]) + [None] * (48 - len(puzzle["start"]))
        self.old_use = {}
        for op, i, j, d in P0:
            a, b = regs[i], regs[j]
            regs[d] = ev(op, a, b, self.limit)
            for x in {a, b}:
                self.old_use[x] = self.old_use.get(x, 0) + 1
        # how many V0 values depend on each value (transitive users in P0 graph)
        children = {}
        for v, (op, a, b) in self.p0graph.items():
            for x in {a, b}:
                children.setdefault(x, set()).add(v)
        self.downstream = {}
        for v in self.V0:
            seen = set()
            stack = [v]
            while stack:
                u = stack.pop()
                for w in children.get(u, ()):
                    if w not in seen:
                        seen.add(w)
                        stack.append(w)
            self.downstream[v] = len(seen & self.V0)
        self.endpoints = self.V0 | self.qvals | self.start
        self.restrict = restrict
        self.allowed = self.endpoints if restrict else None
        self.budget = budget_s
        self.deadline = None
        self.seed = seed
        self.rng = random.Random(seed)
        self.clock_cpu = 0.0
        self.stats = {
            "expansions": 0, "children": 0, "closures": 0,
            "truncated_budget": 0, "truncated_limit": 0, "truncated_depth": 0,
            "h_trials": 0, "h_no_q_step": 0, "success_states": 0,
            "first_expand_cpu": None, "first_expand_wall": None,
            "first_recover_cpu": None, "first_recover_wall": None,
            "first_program": None, "programs": [],
            "schedule_fail": 0, "pruned_values": 0,
            "q_advances": 0, "inverse_adds": 0, "children_capped": 0,
            "max_beam_seen": 0,
        }
        self.t0_wall = time.time()
        self.t0_cpu = time.process_time()
        self.first_recorded = False

    def left(self):
        return self.budget - time.process_time()

    def recompute(self, W, banned, pref=()):
        self.stats["closures"] += 1
        return closure(self.p, W, banned, pref, allowed=self.allowed)

    # ---------- Q tracing / advances ----------
    def q_needed_nodes(self, t, K, banned):
        """Return needed values in Q's ancestry of t until K, mapping v->(op,a,b,pc)."""
        needed = {}
        stack = [t]
        seen = set()
        while stack:
            v = stack.pop()
            if v in K or v in seen:
                continue
            if v in self.start:
                continue
            if v in banned:
                return None
            rec = self.qmap.get(v)
            if rec is None:
                return None
            seen.add(v)
            needed[v] = rec
            op, a, b, pc = rec
            for x in (a, b):
                if x not in K and x not in self.start:
                    stack.append(x)
        return needed

    def q_next_ready(self, t, K, banned):
        needed = self.q_needed_nodes(t, K, banned)
        if not needed:
            return None
        ready = []
        for v, (op, a, b, pc) in needed.items():
            if a in K and b in K:
                ready.append((pc, v, op, a, b))
        if not ready:
            return None
        ready.sort()
        pc, v, op, a, b = ready[0]
        if v in banned:
            return None
        if v in self.qvals and ev(op, a, b, self.limit) != v:
            return None
        return v, op, a, b, pc

    def q_advance_path(self, state, t, max_steps, W_limit):
        """Advance along Q for target t. Returns list of (steps, child_info) variants."""
        results = []
        K = state["K"]
        W = state["W"]
        banned = state["banned"]
        for steps in range(1, max_steps + 1):
            nx = self.q_next_ready(t, K, banned)
            if nx is None:
                break
            v, op, a, b, pc = nx
            if v in W:
                # Should not happen if closure saturated; block
                break
            if len(W) + 1 > W_limit:
                self.stats["truncated_limit"] += 1
                break
            W = W | {v}
            K2, wit2 = self.recompute(W, banned)
            self.stats["q_advances"] += 1
            results.append((steps, W, K2, wit2, v, pc, True))
            K = K2
            if t in K:
                break
        return results

    # ---------- inverse arithmetic ----------
    def inverse_children(self, state, W_limit, f1_cache=None, max_y=1, max_eval=18):
        W = state["W"]
        K = state["K"]
        banned = state["banned"]
        U = self.T - K
        R = (self.V0 - K) - banned
        restrict = self.restrict
        allowed = self.endpoints
        if f1_cache is None or f1_cache.get("K") != K:
            f1 = one_step_map(K, self.limit)
            f1_cache = {"K": K, "f1": f1}
        F1 = f1_cache["f1"]
        F1set = set(F1)
        endpoints = self.endpoints
        # select y: missing targets first, then old values with many old downstream uses
        ylist = []
        if U:
            ylist.extend(sorted(U, key=lambda v: (-self.downstream.get(v, 0), v)))
        others = sorted(R - U, key=lambda v: (-self.downstream.get(v, 0), -self.old_use.get(v, 0), v))
        ylist.extend(others)
        ylist = ylist[:max_y]
        if not ylist:
            return [], f1_cache
        candidates = {}
        limit = self.limit

        def addcand(newvals, priority, info):
            key = frozenset(newvals)
            if len(W | key) > W_limit:
                self.stats["truncated_limit"] += 1
                return
            prev = candidates.get(key)
            if prev is None or priority < prev[0]:
                candidates[key] = (priority, info)

        for yi, y in enumerate(ylist):
            target_flag = 0 if y in U else 1
            ds = self.downstream.get(y, 0)
            base_pri = (target_flag, -ds, yi)

            def formula_x(a):
                """All x such that y = op(a,x) or op(x,a)."""
                out = []
                x = y - a
                if 1 <= x <= limit and x != y and a + x == y:
                    out.append(x)
                x = a - y
                if 1 <= x <= limit and x != y and a > x and a - x == y:
                    out.append(x)
                x = y + a
                if 1 <= x <= limit and x != y and x - a == y:
                    out.append(x)
                if a and y % a == 0:
                    x = y // a
                    if 1 <= x <= limit and x != y and a * x == y:
                        out.append(x)
                if y and a % y == 0:
                    x = a // y
                    if 1 <= x <= limit and x != y and x * y == a:
                        out.append(x)
                if a * y <= limit:
                    x = a * y
                    if 1 <= x <= limit and x != y and x // a == y:
                        out.append(x)
                return out

            # one new value x in F1, a in K
            for a in K:
                for x in formula_x(a):
                    if restrict:
                        if x in W or x in banned or x not in allowed or x in K:
                            continue
                    elif x in W or x in banned or x in endpoints or x not in F1set:
                        continue
                    addcand({x}, (base_pri[0], base_pri[1], 1, 0, x), ("inv1", y, x))
            # two new values a,x in F1 (a can equal x -> one distinct)
            if restrict:
                fvals = [v for v in allowed if v not in W and v not in banned and v not in K and v not in self.start]
            else:
                fvals = [v for v in F1 if v not in W and v not in banned and v not in endpoints]
            fcap = 60000
            if len(fvals) > fcap:
                fvals = fvals[:fcap]
            for a in fvals:
                if a in W or a in banned:
                    continue
                if not restrict and a in endpoints:
                    continue
                for x in formula_x(a):
                    if restrict:
                        if x in W or x in banned or x not in allowed or x in K:
                            continue
                    elif x in W or x in banned or x in endpoints or x not in F1set:
                        continue
                    if x == a:
                        addcand({a}, (base_pri[0], base_pri[1], 1, 4, a), ("inv1s", y, a))
                    else:
                        addcand({a, x}, (base_pri[0], base_pri[1], 2, 1, a, x), ("inv2", y, a, x))
            # depth-2 for missing targets (or heavily used old values)
            if yi == 0 and (y in U or self.old_use.get(y, 0) >= 2):
                missing_x = []
                for a in sorted(K):
                    for x in formula_x(a):
                        if restrict:
                            if x in W or x in banned or x in F1set or x not in allowed:
                                continue
                        elif x in W or x in banned or x in F1set or x in endpoints:
                            continue
                        if x in self.p0graph or x in self.qvals:
                            continue
                        missing_x.append(x)
                # dedupe deterministic, cap
                seen_mx = set()
                mx = []
                for x in missing_x:
                    if x not in seen_mx:
                        seen_mx.add(x)
                        mx.append(x)
                mcap = 80
                if len(mx) > mcap:
                    self.stats["truncated_limit"] += len(mx) - mcap
                    mx = mx[:mcap]
                for x in mx:
                    # solve x from c in K inline
                    for c in K:
                        cands2 = []
                        z = x - c
                        if 1 <= z <= limit and z != x and c + z == x:
                            cands2.append(z)
                        z = c - x
                        if 1 <= z <= limit and z != x and c > z and c - z == x:
                            cands2.append(z)
                        z = x + c
                        if 1 <= z <= limit and z != x and z - c == x:
                            cands2.append(z)
                        if c and x % c == 0:
                            z = x // c
                            if 1 <= z <= limit and z != x and c * z == x:
                                cands2.append(z)
                        if x and c % x == 0:
                            z = c // x
                            if 1 <= z <= limit and z != x and z * x == c:
                                cands2.append(z)
                        if c * x <= limit:
                            z = c * x
                            if 1 <= z <= limit and z != x and z // c == x:
                                cands2.append(z)
                        for x2 in cands2:
                            if x2 == x or x2 == c:
                                continue
                            if restrict:
                                if x2 in W or x2 in banned or x2 not in allowed or x in self.start:
                                    continue
                            elif x2 in W or x2 in banned or x2 in endpoints or x2 not in F1set:
                                continue
                            addcand({x, x2}, (base_pri[0], base_pri[1], 2, 2, x, x2), ("inv2d", y, x, x2))
        if not candidates:
            return [], f1_cache
        items = sorted(candidates.items(), key=lambda kv: kv[1][0])
        if len(items) > max_eval:
            self.stats["children_capped"] = self.stats.get("children_capped", 0) + (len(items) - max_eval)
            items = items[:max_eval]
        out = []
        for key, (pri, info) in items:
            if time.process_time() > self.deadline:
                self.stats["truncated_budget"] += 1
                break
            nw = W | key
            K2, wit2 = self.recompute(nw, banned)
            self.stats["inverse_adds"] += 1
            out.append({"W": nw, "K": K2, "wit": wit2, "move": info, "q_progress": False,
                        "new_val": bool(key - endpoints)})
        return out, f1_cache

    # ---------- beam search for one h ----------
    def run_h(self, P, banned0, h, W_limit, width=12, max_depth=64, max_y=6):
        banned = set(banned0) | {h}
        Pvals = set(replay_graph(self.p, P)[1]) - self.start
        # current program graph/values; W starts from values(P)
        W0 = set(Pvals)
        K0, wit0 = self.recompute(W0, banned)
        beam = [{"W": frozenset(W0), "K": K0, "wit": wit0, "banned": frozenset(banned),
                 "q_progress": True, "new_val": False, "depth": 0}]
        self.stats["h_trials"] += 1
        if self.stats["first_expand_cpu"] is None:
            self.stats["first_expand_cpu"] = time.process_time() - self.t0_cpu
            self.stats["first_expand_wall"] = time.time() - self.t0_wall
        f1_cache = None
        all_programs = []
        seen_succ = set()
        while beam:
            self.stats["max_beam_seen"] = max(self.stats["max_beam_seen"], len(beam))
            if time.process_time() > self.deadline:
                self.stats["truncated_budget"] += len(beam)
                break
            self.stats["expansions"] += len(beam)
            children = []
            for st in beam:
                if time.process_time() > self.deadline:
                    self.stats["truncated_budget"] += 1
                    break
                if self.T <= st["K"]:
                    # completion
                    continue
                U = self.T - st["K"]
                # A: along Q for each missing target, variants steps 1,2,recovery
                for t in sorted(U):
                    variants = self.q_advance_path(st, t, 2, W_limit)
                    # continue to recovery from the 2-step state if not recovered
                    if variants:
                        last = variants[-1]
                        steps_done = last[0]
                        W_cur, K_cur = last[1], last[2]
                        # already recorded 1/2; extend until t in K if >2
                        if steps_done >= 2 and t not in K_cur:
                            extra = []
                            W2 = W_cur
                            K2 = K_cur
                            wit2 = last[3]
                            guard = 0
                            while t not in K2 and guard < 100:
                                nx = self.q_next_ready(t, K2, banned)
                                if nx is None:
                                    break
                                v, op, a, b, pc = nx
                                if v in W2 or len(W2) + 1 > W_limit:
                                    self.stats["truncated_limit"] += 1
                                    break
                                W2 = W2 | {v}
                                K2, wit2 = self.recompute(W2, banned)
                                self.stats["q_advances"] += 1
                                guard += 1
                            if W2 != W_cur:
                                variants.append((steps_done + guard, W2, K2, wit2, v, pc, True))
                    for steps, Wn, Kn, witn, v, pc, qp in variants:
                        children.append({"W": frozenset(Wn), "K": Kn, "wit": witn,
                                         "banned": st["banned"], "q_progress": True,
                                         "new_val": bool(set(Wn) - W0 - self.endpoints),
                                         "depth": st["depth"] + 1, "move": ("Q", t, steps, pc)})
                # B: inverse arithmetic
                inv, f1_cache = self.inverse_children(st, W_limit, f1_cache, max_y=max_y)
                for ch in inv:
                    ch["banned"] = st["banned"]
                    ch["depth"] = st["depth"] + 1
                    children.append(ch)
            self.stats["children"] += len(children)
            if not children:
                break
            # Success children: targets recovered
            succ = [c for c in children if self.T <= c["K"]]
            if succ:
                self.stats["success_states"] += len(succ)
                if self.stats["first_recover_cpu"] is None:
                    self.stats["first_recover_cpu"] = time.process_time() - self.t0_cpu
                    self.stats["first_recover_wall"] = time.time() - self.t0_wall
                # dedupe identical successful W sets; prefer fewer added values
                uniq_succ = {}
                for c in succ:
                    key = (c["W"], c["banned"])
                    if key not in uniq_succ:
                        uniq_succ[key] = c
                succ_list = sorted(uniq_succ.values(), key=lambda c: len(c["W"]))
                fresh = [c for c in succ_list if c["W"] not in seen_succ]
                cap_complete = 8
                if len(fresh) > cap_complete:
                    self.stats["truncated_completion"] = self.stats.get("truncated_completion", 0) + len(fresh) - cap_complete
                    fresh = fresh[:cap_complete]
                for c in fresh:
                    if c["W"] in seen_succ:
                        continue
                    seen_succ.add(c["W"])
                    if time.process_time() > self.deadline:
                        self.stats["truncated_budget"] += 1
                        break
                    progs = self.complete_and_schedule(c)
                    for pr in progs:
                        all_programs.append(pr)
                        self.stats["programs"].append({
                            "len": len(pr["program"]),
                            "peak": peak_live(pr["program"]),
                            "new_used": pr["new_used"],
                            "d": pr["d_new"],
                            "pruned_values": pr["pruned_values"],
                        })
                        if self.stats["first_program"] is None:
                            self.stats["first_program"] = {
                                "len": len(pr["program"]), "peak": peak_live(pr["program"]),
                                "cpu": time.process_time() - self.t0_cpu, "wall": time.time() - self.t0_wall,
                                "class": pr["cls"],
                            }
            # next beam: exclude success states from expansion (they finished)
            non_succ = [c for c in children if not (self.T <= c["K"])]
            if not non_succ:
                break
            # dedupe by (W, banned) keeping best depth; same h W same merge
            uniq = {}
            for c in non_succ:
                key = c["W"]
                if key not in uniq or c["depth"] < uniq[key]["depth"]:
                    uniq[key] = c
            cand = list(uniq.values())
            # limit checks
            cand = [c for c in cand if c["depth"] <= max_depth or max_depth <= 0]
            # select beam
            def score(c):
                rec_t = len(self.T & c["K"])
                rec_old = len((self.V0 - c["banned"]) & c["K"])
                added = len(set(c["W"]) - W0)
                return (rec_t, rec_old, -added)

            # Reserve at least one q_progress (best), up to 2 new_val slots
            picks = []
            picked_W = set()
            qp = sorted([c for c in cand if c["q_progress"]], key=score, reverse=True)
            if qp:
                picks.append(qp[0])
                picked_W.add(qp[0]["W"])
            nv = sorted([c for c in cand if c["new_val"] and c["W"] not in picked_W],
                        key=score, reverse=True)
            nv_count = 0
            for c in nv:
                if nv_count >= 2 or len(picks) >= width:
                    break
                picks.append(c)
                picked_W.add(c["W"])
                nv_count += 1
            rest = sorted([c for c in cand if c["W"] not in picked_W],
                          key=score, reverse=True)
            for c in rest:
                if len(picks) >= width:
                    break
                picks.append(c)
                picked_W.add(c["W"])
            beam = picks
        return all_programs, banned

    # ---------- completion, prune, schedule ----------
    def complete_and_schedule(self, st):
        W = set(st["W"])
        banned = set(st["banned"])
        T = self.T
        L = len(self.P0)
        results = []
        pref_orders = [
            ("old>Q", [self.p0graph, self.qmap]),
            ("Q>old", [self.qmap, self.p0graph]),
            ("arith", []),
        ]
        seen_traces = set()
        if not hasattr(self, "comp_log"):
            self.comp_log = []
        for pname, prefs in pref_orders:
            if time.process_time() > self.deadline and results:
                break
            Kp, wit = closure(self.p, W, banned, prefs, allowed=self.allowed)
            if not (T <= Kp):
                continue
            trace = self.trace_targets(T, Kp, wit)
            if trace is None:
                continue
            tkey = frozenset((v, rec[0], rec[1], rec[2]) for v, rec in trace.items())
            if tkey in seen_traces:
                continue
            seen_traces.add(tkey)
            if len(trace) > L + 2:
                self.comp_log.append({"pref": pname, "nodes": len(trace), "skipped": "too_long_for_L2"})
                continue
            base_graph = trace
            Wcur = set(W)
            nodes_try = [v for v in list(base_graph) if v not in T and v not in self.start]
            pruned = 0
            graph_cur = dict(base_graph)
            prune_t0 = time.process_time()
            prune_cap_t = min(self.deadline, prune_t0 + 0.25)
            tried = 0
            max_try = 24
            for v in nodes_try:
                if tried >= max_try or time.process_time() > prune_cap_t:
                    self.stats["truncated_prune"] = self.stats.get("truncated_prune", 0) + (len(nodes_try) - tried)
                    break
                if time.process_time() > self.deadline:
                    break
                if v not in graph_cur:
                    continue
                tried += 1
                Ktry, wittry = closure(self.p, Wcur - {v}, banned, prefs, allowed=self.allowed)
                if T <= Ktry:
                    tr2 = self.trace_targets(T, Ktry, wittry)
                    if tr2 is not None:
                        Wcur = Wcur - {v}
                        graph_cur = tr2
                        pruned += 1
            self.comp_log.append({"pref": pname, "nodes": len(base_graph),
                                  "pruned": pruned, "nodes_after": len(graph_cur),
                                  "prune_done": time.process_time() - self.t0_cpu})
            graphs = [("pruned", graph_cur, pruned)]
            if pruned:
                graphs.append(("preprune", base_graph, 0))
            for variant, g, pcount in graphs:
                if len(g) > L + 2:
                    continue
                if time.process_time() > self.deadline and results:
                    break
                prog = None
                sched_used = None
                try:
                    prog = splice.schedule(self.p, g, {}, ())
                    if prog is not None:
                        try:
                            replay(self.p, prog)
                            sched_used = "schedule"
                        except Exception:
                            prog = None
                except RecursionError:
                    prog = None
                if prog is None:
                    pref_list = self._graph_topological(g)
                    for width in (12, 64):
                        if time.process_time() > self.deadline and results:
                            break
                        try:
                            candp = tail_join.repack(self.p, g, pref_list, width=width, seed=self.seed)
                        except Exception:
                            candp = None
                        if candp is not None:
                            try:
                                replay(self.p, candp)
                                prog = candp
                                sched_used = f"repack{width}"
                                break
                            except Exception:
                                pass
                if prog is None:
                    self.stats["schedule_fail"] += 1
                    self.comp_log.append({"pref": pname, "variant": variant,
                                          "nodes": len(g), "sched": "FAIL"})
                    continue
                vals = replay(self.p, prog)
                d_new = sum(1 for h in self.H0 if h not in vals)
                used_vals = vals - self.start
                new_used = len(used_vals - self.endpoints)
                rec = {
                    "program": prog, "len": len(prog), "graph": g, "pref": pname,
                    "variant": variant, "schedule": sched_used, "pruned": pcount,
                    "new_used": new_used, "d_new": d_new, "vals": vals,
                    "pruned_values": pcount,
                    "cls": "shorter" if len(prog) < L else "transition",
                }
                results.append(rec)
                self.comp_log.append({"pref": pname, "variant": variant,
                                      "nodes": len(g), "sched": sched_used, "len": len(prog)})
        return results

    def trace_targets(self, T, K, wit):
        needed = set()
        stack = list(T)
        while stack:
            v = stack.pop()
            if v in self.start:
                continue
            if v not in K:
                return None
            if v in needed:
                continue
            rec = wit.get(v)
            if rec is None:
                # v could be start only
                return None
            needed.add(v)
            op, a, b = rec
            if ev(op, a, b, self.limit) != v:
                return None
            for x in (a, b):
                if x not in self.start:
                    stack.append(x)
        graph = {v: wit[v] for v in needed}
        # verify DAG schedule later
        return graph

    def _graph_topological(self, g):
        order = []
        done = set(self.start)
        visiting = set()

        def visit(v):
            if v in done:
                return True
            if v in visiting:
                return False
            if v not in g:
                return False
            visiting.add(v)
            op, a, b = g[v]
            if not visit(a) or not visit(b):
                return False
            visiting.remove(v)
            done.add(v)
            order.append(v)
            return True

        for t in sorted(self.T):
            visit(t)
        for v in g:
            visit(v)
        return order

    # ---------- path reconnect driver (single donor trial) ----------
    def eligible_h(self, P, banned0, h_used):
        _, usesP = shared_values(self.p, P)
        cands = []
        for h in (self.H0 & set(usesP.keys())):
            if h in banned0 or h in h_used:
                continue
            if h in self.qvals:
                continue
            c = usesP.get(h, 0)
            if c < 2:
                continue
            aff = affected_targets(self.p, P, h)
            cands.append((h, 0 if c in (2, 3) else 1, c, aff))
        cands.sort(key=lambda x: (x[1], x[3], x[2], x[0]))
        return cands

    def run_trial(self, max_replacements=4, width=12, max_depth=64, max_y=6, W_slack=16,
                  max_h=6):
        """Search with fixed Q; returns best programs and logs."""
        L = len(self.P0)
        W_limit = L + W_slack
        best = self.P0
        short_candidates = []
        transitions = []
        pop = [(self.P0, frozenset())]
        for rep in range(max_replacements):
            if not pop:
                break
            next_pop = []
            used_h = set()
            for P, banned in pop:
                if time.process_time() > self.deadline:
                    break
                hlist = self.eligible_h(P, banned, used_h)[:max_h]
                for h, _, cu, aff in hlist:
                    if time.process_time() > self.deadline:
                        self.stats["truncated_budget"] += 1
                        break
                    used_h.add(h)
                    progs, banned_new = self.run_h(P, set(banned), h, W_limit,
                                                   width=width, max_depth=max_depth, max_y=max_y)
                    for pr in progs:
                        # exclude reproducing P0 or Q value sets
                        vset = frozenset(pr["vals"])
                        if vset == frozenset(replay(self.p, self.P0)) or vset == self.qvals:
                            continue
                        if len(pr["program"]) < len(best):
                            best = pr["program"]
                        if len(pr["program"]) < L:
                            short_candidates.append(pr)
                        if len(pr["program"]) <= L + 2:
                            transitions.append(pr)
                            # add to next population (record with banned)
                            next_pop.append((pr["program"], frozenset(banned_new)))
            # Select next population by distance buckets, <=4 per bucket, distinct value sets
            buckets = {"0": [], "1-3": [], "4-11": [], "ge12": []}
            seen_v = set()
            for P, banned in next_pop:
                vals = replay(self.p, P)
                if frozenset(vals) in seen_v:
                    continue
                seen_v.add(frozenset(vals))
                d = sum(1 for h in self.H0 if h not in vals)
                if d == 0:
                    buckets["0"].append((P, banned, d))
                elif d <= 3:
                    buckets["1-3"].append((P, banned, d))
                elif d <= 11:
                    buckets["4-11"].append((P, banned, d))
                else:
                    buckets["ge12"].append((P, banned, d))
            pop = []
            for k, arr in buckets.items():
                arr.sort(key=lambda x: (-sum(1 for v in replay(self.p, x[0]) if v not in self.endpoints), len(x[0])))
                pop.extend([(P, banned) for P, banned, d in arr[:4]])
            transitions.append({"rep": rep, "pop": len(pop), "best": len(best)})
        return best, short_candidates, transitions


# ====================== regressions and CLI ======================
def build_program(puzzle, recipes):
    """Build a real instruction program from a value->recipe graph."""
    prog = splice.schedule(puzzle, recipes, {}, ())
    if prog is None:
        raise RuntimeError("schedule failed")
    replay(puzzle, prog)
    return prog


def artificial_setup():
    p = {"id": "artificial", "start": [2, 3, 5, 6], "goal": {54, 98}, "limit": 100}
    gP = {25: ("*", 5, 5), 23: ("-", 25, 2), 46: ("*", 23, 2),
          49: ("+", 46, 3), 54: ("+", 49, 5), 98: ("*", 49, 2)}
    gQ = {10: ("+", 5, 5), 100: ("*", 10, 10), 98: ("-", 100, 2),
          8: ("+", 5, 3), 48: ("*", 8, 6), 54: ("+", 48, 6)}
    gT = {25: ("*", 5, 5), 23: ("-", 25, 2), 46: ("*", 23, 2),
          49: ("+", 46, 3), 98: ("*", 49, 2), 9: ("*", 3, 3), 54: ("*", 9, 6)}
    gN = {9: ("*", 3, 3), 54: ("*", 9, 6), 10: ("+", 5, 5),
          100: ("*", 10, 10), 98: ("-", 100, 2)}
    P = build_program(p, gP)
    Q = build_program(p, gQ)
    Tprog = build_program(p, gT)
    Nprog = build_program(p, gN)
    return p, P, Q, Tprog, Nprog


def cmd_selftest():
    p, P, Q, Tprog, Nprog = artificial_setup()
    checks = {}
    checks["lens"] = (len(P), len(Q), len(Tprog), len(Nprog))
    ok = (len(P) == 6 and len(Q) == 6 and len(Tprog) == 7 and len(Nprog) == 5)
    # forced path: ban 49; closure from S over V(P)\{49}
    Pvals = set(replay(p, P)) - set(p["start"])
    K, wit = closure(p, Pvals, {49})
    checks["K_after_ban49"] = sorted(K)
    ok &= (54 not in K and 98 not in K and 49 not in K)
    # F1 from K should contain 9 (not in endpoints P/Q)
    F1 = one_step_map(K, p["limit"])
    ok &= (9 in F1 and 9 not in Pvals and 9 not in set(replay(p, Q)))
    # add 9 -> 54 reachable
    K1, wit1 = closure(p, Pvals | {9}, {49})
    ok &= (54 in K1 and 98 not in K1)
    # Q advance from remaining target 98: add 10 then 100
    solver = Solver(p, P, Q, 100.0)
    nx = solver.q_next_ready(98, K1, {49})
    ok &= (nx is not None and nx[0] == 10)
    K2, wit2 = closure(p, Pvals | {9, 10}, {49})
    nx2 = solver.q_next_ready(98, K2, {49})
    ok &= (nx2 is not None and nx2[0] == 100)
    K3, wit3 = closure(p, Pvals | {9, 10, 100}, {49})
    ok &= (p["goal"] <= K3 and 49 not in K3)
    # reconstruct via prefer arith: should trace to 5-step new solution
    solver.deadline = time.process_time() + 30
    progs = solver.complete_and_schedule({"W": frozenset(Pvals | {9, 10, 100}),
                                          "K": K3, "banned": frozenset({49})})
    best = min((pr["len"] for pr in progs), default=None)
    checks["reconstructed_lens"] = sorted({pr["len"] for pr in progs})
    ok &= (best == 5)
    if progs:
        good5 = [pr for pr in progs if pr["len"] == 5 and 49 not in pr["graph"] and 9 in pr["graph"]]
        checks["good5_count"] = len(good5)
        ok &= bool(good5)
    # negative tests
    ok &= (ev("/", 7, 2, 100) is None)          # non-exact division
    ok &= (ev("-", 5, 5, 100) is None)          # subtraction must be strict
    ok &= (ev("+", 100, 1, 100) is None)        # out of range
    Kban, _ = closure(p, Pvals | {49}, {49})
    ok &= (49 not in Kban)
    cyc = {25: ("+", 26, 1), 26: ("+", 25, 1)}
    pcyc = {"start": [2], "goal": {25}, "limit": 100}
    ok &= (splice.schedule(pcyc, cyc, {}, ()) is None)
    ok &= (ev("*", 3, 3, 100) == 9)
    solver2 = Solver(p, P, Q, 0.0)
    solver2.deadline = time.process_time() - 1
    progs2, _ = solver2.run_h(P, set(), 49, len(P) + 16, max_y=2)
    ok &= (progs2 == [])
    checks["all_pass"] = bool(ok)
    print(json.dumps(checks, ensure_ascii=False, indent=2))
    return ok


def cmd_probe(args):
    puzzles = load_puzzles(Path(args.puzzles))
    bank = read_bank(Path(args.base), puzzles)
    pool = json.loads(Path(args.pool).read_text())
    p = puzzles[args.id]
    P = bank[args.id]
    cands, short_rows = donor_candidates(p, P, len(P), pool[args.id])
    q1, q2 = pick_donors(cands)
    Q = q1["prog"] if args.donor == "q1" else q2["prog"]
    solver = Solver(p, P, Q, args.budget, seed=args.seed)
    if args.step is not None:
        regs = list(p["start"]) + [None] * (48 - len(p["start"]))
        for opx, ix, jx, dx in P[:args.step]:
            regs[dx] = ev(opx, regs[ix], regs[jx], p["limit"])
        h = regs[P[args.step - 1][3]]
    else:
        hlist = solver.eligible_h(P, frozenset(), set())
        h = hlist[0][0]
    solver.t0_cpu = time.process_time()
    solver.t0_wall = time.time()
    solver.deadline = solver.t0_cpu + args.budget
    t = time.process_time()
    progs, banned = solver.run_h(P, set(), h, len(P) + args.slack, width=args.width,
                                 max_depth=args.max_depth, max_y=args.max_y)
    dt = time.process_time() - t
    wall = time.time() - solver.t0_wall
    summary = {
        "id": args.id, "L": len(P), "step": args.step, "h": h, "budget": args.budget,
        "width": args.width, "max_y": args.max_y, "cpu": round(dt, 3), "wall": round(wall, 3),
        "stats": solver.stats, "comp_log": getattr(solver, "comp_log", [])[-60:],
        "programs": [
            {"len": x["len"], "peak": peak_live(x["program"]), "pref": x["pref"],
             "variant": x["variant"], "sched": x["schedule"], "new_used": x["new_used"],
             "d": x["d_new"]}
            for x in sorted(progs, key=lambda z: len(z["program"]))[:20]
        ],
    }
    if progs:
        best = min(progs, key=lambda x: len(x["program"]))
        summary["best_len"] = len(best["program"])
        summary["best_program"] = best["program"]
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    if args.out:
        Path(args.out).write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


def cmd_inspect(args):
    puzzles = load_puzzles(Path(args.puzzles))
    bank = read_bank(Path(args.base), puzzles)
    pool = json.loads(Path(args.pool).read_text())
    for pid in args.ids:
        p = puzzles[pid]
        P = bank[pid]
        L = len(P)
        cands, short_rows = donor_candidates(p, P, L, pool[pid])
        q1, q2 = pick_donors(cands)
        _, producedP, _, gP, dupP = replay_graph(p, P)
        H, uses = shared_values(p, P)
        info = {
            "id": pid, "L": L, "V": len(set(producedP) - set(p["start"])),
            "H": len(H), "dupP": dupP, "pool": len(pool[pid]),
            "qualified": len(cands), "short_rows": short_rows[:5],
            "q1": None if q1 is None else {k: q1[k] for k in ("idx", "len", "d")},
            "q2": None if q2 is None else {k: q2[k] for k in ("idx", "len", "d")},
            "top_short": [{k: c[k] for k in ("idx", "len", "d")}
                          for c in sorted(cands, key=lambda c: (c["len"], -c["d"], c["idx"]))[:3]],
            "top_d": [{k: c[k] for k in ("idx", "len", "d")}
                      for c in sorted(cands, key=lambda c: (-c["d"], c["len"], c["idx"]))[:3]],
            "h_uses_2_3": sum(1 for c in uses.values() if c >= 2 and c in (2, 3)),
        }
        print(json.dumps(info, ensure_ascii=False))
    return 0


def compute_trace_sequence(p, P, Q, h, target_order=None, W_extra=None):
    """Unbounded closure regression: follow Q for first still-missing target."""
    solver = Solver(p, P, Q, 1e9)
    solver.deadline = time.process_time() + 1e9
    T = set(p["goal"])
    V0 = solver.V0
    banned = {h}
    W = set(V0) | set(W_extra or [])
    K, wit = closure(p, W, banned)
    steps = []
    targets = target_order or sorted(T)
    total_initial = len(K)
    while not (T <= K):
        t = next((x for x in targets if x not in K), None)
        if t is None:
            break
        nx = solver.q_next_ready(t, K, banned)
        if nx is None:
            return {"ok": False, "reason": "no_q_step", "target": t, "steps": steps,
                    "K": len(K), "initial": total_initial}
        v, op, a, b, pc = nx
        checks = (a in K and b in K and v not in K and v not in banned and
                  ev(op, a, b, p["limit"]) == v and h not in K)
        W = W | {v}
        K2, wit2 = closure(p, W, banned)
        steps.append({"target": t, "pc": pc, "value": v, "op": op, "a": a, "b": b,
                      "checks": checks, "K_after": len(K2)})
        K = K2
    return {"ok": True, "targets": targets, "h": h, "initial_K": total_initial,
            "final_K": len(K), "seq_pc": [s["pc"] for s in steps],
            "seq_values": [s["value"] for s in steps],
            "all_checks": all(s["checks"] for s in steps), "steps": steps,
            "W_added": sorted(W - set(V0) - set(p["start"]))}


def cmd_regress(args):
    puzzles = load_puzzles(Path(args.puzzles))
    bank = read_bank(Path(args.base), puzzles)
    pool = json.loads(Path(args.pool).read_text())
    out = {}
    for pid in ["scored_0992", "scored_0993"]:
        p = puzzles[pid]
        P = bank[pid]
        L = len(P)
        cands, short_rows = donor_candidates(p, P, L, pool[pid])
        q1, q2 = pick_donors(cands)
        want_idx = 2 if pid == "scored_0992" else 0
        qmatch = next((c for c in cands if c["idx"] == want_idx), None)
        rec = {"L": L, "V": len(set(replay_graph(p, P)[1]) - set(p["start"])),
               "H": len(shared_values(p, P)[0]),
               "qualified": len(cands), "short_rows": short_rows,
               "q1": None if q1 is None else [q1["idx"], q1["len"], q1["d"]],
               "q2": None if q2 is None else [q2["idx"], q2["len"], q2["d"]],
               "q_match": None if qmatch is None else [qmatch["idx"], qmatch["len"], qmatch["d"]]}
        q = qmatch["prog"] if qmatch else (q1["prog"] if q1 else None)
        solver = Solver(p, P, q, 1e9)
        solver.deadline = time.process_time() + 1e9
        H0 = solver.H0
        step_no = 28 if pid == "scored_0992" else 124
        regs = list(p["start"]) + [None] * (48 - len(p["start"]))
        for opx, ix, jx, dx in P[:step_no]:
            regs[dx] = ev(opx, regs[ix], regs[jx], p["limit"])
        h = regs[P[step_no - 1][3]]
        _, usesP = shared_values(p, P)
        K0, _ = closure(p, solver.V0, {h})
        rec["h_step"] = step_no
        rec["h_value"] = h
        rec["h_in_H0"] = h in H0
        rec["h_uses"] = usesP.get(h)
        rec["h_in_Q"] = h in solver.qvals
        rec["initial_K"] = len(K0)
        rec["missing_targets"] = sorted(p["goal"] - K0)
        gl = sorted(p["goal"])
        if pid == "scored_0992":
            order = [gl[10], gl[26]]
        else:
            order = [gl[18], gl[17], gl[19]]
        order += [t for t in gl if t not in order]
        tr = compute_trace_sequence(p, P, q, h, target_order=order)
        rec["seq"] = tr
        out[pid] = rec
        print(json.dumps({k: v for k, v in rec.items() if k != "seq"}, ensure_ascii=False))
        print("  seq_pc:", tr.get("seq_pc"), "final_K:", tr.get("final_K"),
              "checks:", tr.get("all_checks"), "ok:", tr.get("ok"))
    if args.out:
        Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    ap.add_argument("--puzzles", default=str(ROOT / "data" / "puzzles.csv"))
    sub.add_parser("selftest")
    pi = sub.add_parser("inspect")
    pi.add_argument("--base", default=str(ROOT / "submissions" / "local-verified-124160" / "candidate.csv"))
    pi.add_argument("--pool", default=str(POOL_PATH))
    pi.add_argument("--ids", nargs="+", default=["scored_0992", "scored_0993"])
    pr = sub.add_parser("regress")
    pr.add_argument("--base", default=str(ROOT / "submissions" / "local-verified-124160" / "candidate.csv"))
    pr.add_argument("--pool", default=str(POOL_PATH))
    pr.add_argument("--out", default=None)
    pb = sub.add_parser("probe")
    pb.add_argument("--id", default="scored_0992")
    pb.add_argument("--base", default=str(ROOT / "submissions" / "local-verified-124160" / "candidate.csv"))
    pb.add_argument("--pool", default=str(POOL_PATH))
    pb.add_argument("--step", type=int, default=None)
    pb.add_argument("--donor", choices=["q1", "q2"], default="q1")
    pb.add_argument("--budget", type=float, default=20.0)
    pb.add_argument("--width", type=int, default=12)
    pb.add_argument("--slack", type=int, default=16)
    pb.add_argument("--max-depth", type=int, default=64)
    pb.add_argument("--max-y", type=int, default=4)
    pb.add_argument("--seed", type=int, default=5701)
    pb.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.cmd == "probe":
        return cmd_probe(args)
    if args.cmd == "selftest":
        return 0 if cmd_selftest() else 1
    if args.cmd == "inspect":
        return cmd_inspect(args)
    if args.cmd == "regress":
        return cmd_regress(args)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
