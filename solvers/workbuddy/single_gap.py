"""Fixed-step single-gap search for the constructor board (R79).

Implements PLAN.md's third board: remove one intermediate value from a
parent program (budget fixed at L-1) and exchange old values for new ones
while allowing one temporarily supplied intermediate.  A keeps one fixed
temporary value across the path; B may change it.  Results are only counted
when the real closure from starting values covers every target, a 48-slot
schedule succeeds, and frontier.replay validates the program.
"""

import argparse
import json
import math
import multiprocessing as mp
import time
import sys
from collections import Counter, deque
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from frontier import digest, load_puzzles, peak_live, read_bank, replay, write_bank
from rewrite import triples
from splice import recipes, schedule
from tail_join import repack


# ---------------------------------------------------------------- core algebra

def closure_from_edges(edges, start):
    reach = set(start)
    witness = {}
    changed = True
    while changed:
        changed = False
        for v, op, a, b in edges:
            if v not in reach and a in reach and b in reach:
                reach.add(v)
                witness[v] = (op, a, b)
                changed = True
    return reach, witness


def edges_without(edges, y):
    return [e for e in edges if e[0] != y and e[2] != y and e[3] != y]


def closure(W, start):
    """First-derivation closure over W from start. Returns reach, witness, edges."""
    edges = list(triples(W))
    reach, witness = closure_from_edges(edges, start)
    return reach, witness, edges


def compute_D(W, K, edges, start, T):
    """All h in (W-K)-T such that closure from start U {h} covers W."""
    H = sorted((set(W) - set(K)) - set(T))
    m = len(H)
    if not m:
        return set()
    full = (1 << m) - 1
    reach = {v: 0 for v in W}
    for v in start:
        if v in reach:
            reach[v] = full
    for i, h in enumerate(H):
        reach[h] = 1 << i
    uses = {v: [] for v in W}
    for v, op, a, b in edges:
        if v in start:
            continue
        uses[a].append((v, b))
        if b != a:
            uses[b].append((v, a))
    q = deque(v for v, mask in reach.items() if mask)
    while q:
        a = q.popleft()
        ra = reach[a]
        for v, b in uses.get(a, ()):
            add = ra & reach[b] & ~reach[v]
            if add:
                reach[v] |= add
                q.append(v)
    total = full
    for v in W:
        total &= reach[v]
        if not total:
            return set()
    return {H[i] for i in range(m) if (total >> i) & 1}


def needed_graph(start, T, K, witness):
    """Values needed to derive targets using the first-derivation witness."""
    needed = set()
    stack = [t for t in T if t in witness]
    while stack:
        v = stack.pop()
        if v in needed:
            continue
        needed.add(v)
        op, a, b = witness[v]
        for x in (a, b):
            if x not in start and x not in needed:
                stack.append(x)
    graph = {v: witness[v] for v in needed}
    return needed, graph


def schedule_program(puzzle, graph, preferred):
    """Try deterministic parent order, then width-12 and width-64 repack."""
    for mode in ("pref", "repack12", "repack64"):
        if mode == "pref":
            program = schedule(puzzle, graph, {}, (), preferred=preferred)
        else:
            width = 12 if mode == "repack12" else 64
            program = repack(puzzle, graph, preferred, width=width, seed=0)
        if program is not None:
            try:
                replay(puzzle, program)
            except ValueError:
                continue
            return program, mode
    return None, None


# ---------------------------------------------------------------- transitions

OPS = ("+", "-", "*", "/")


def forward_value(op, a, b, limit):
    if op == "+":
        v = a + b
    elif op == "-":
        if a <= b:
            return None
        v = a - b
    elif op == "*":
        if a > limit // b:
            return None
        v = a * b
    else:
        if b == 0 or a % b:
            return None
        v = a // b
    return v if 1 <= v <= limit else None


def forward_values(K, limit, blocked, wanted=None):
    """New values reachable in one operation from two truly reachable values."""
    ordered = sorted(K)
    first = {}
    multiplicity = Counter()
    for i, a in enumerate(ordered):
        for b in ordered[:i + 1]:
            for op in OPS:
                v = forward_value(op, a, b, limit)
                if v is None or v in blocked:
                    continue
                if wanted is not None and v not in wanted:
                    continue
                if op == "/" and b == 0:
                    continue
                if v not in first:
                    first[v] = (op, a, b)
                    multiplicity[v] = 1
                else:
                    multiplicity[v] += 1
    return first, multiplicity


def required_values(K, missing, limit, blocked):
    """Values whose one-step join with K can land on a missing value."""
    ordered = sorted(K)
    req = set()
    for t in missing:
        req |= inverse_self(t, limit)
        for c in ordered:
            req |= inverse_operands(t, c, limit)
    return req - set(blocked)


def apply_binary(op, a, b, limit):
    if op == "+":
        if a > limit - b:
            return None
        return a + b
    if op == "-":
        return a - b if a > b else None
    if op == "*":
        if a > limit // b:
            return None
        return a * b
    if b == 0 or a % b:
        return None
    return a // b


def inverse_operands(t, c, limit):
    """All u>0 (u<=limit) with u op c == t or c op u == t for one op."""
    out = set()

    def add(u):
        if type(u) is int and 1 <= u <= limit:
            out.add(u)

    # +
    add(t - c)
    # -
    add(t + c)
    add(c - t)
    # *
    if c and t % c == 0:
        add(t // c)
    if t and c % t == 0:
        add(c // t)
    # /
    if c and t <= limit // c:
        add(t * c)
    if t and c % t == 0:
        add(c // t)
    # verify with forward operations in either orientation
    good = set()
    for u in out:
        ok = False
        for op in OPS:
            if apply_binary(op, u, c, limit) == t or apply_binary(op, c, u, limit) == t:
                ok = True
                break
        if ok:
            good.add(u)
    return good


def inverse_self(t, limit):
    out = set()
    if t % 2 == 0:
        out.add(t // 2)
    r = math.isqrt(t)
    if r * r == t:
        out.add(r)
    return {u for u in out if 1 <= u <= limit}


def direct_recoveries(v, K, missing, limit):
    """One-step uses of candidate v that land on a currently missing value."""
    recovered = {}
    for c in K:
        if c == v:
            continue
        for op in ("+", "*", "-", "/"):
            # v op c
            t = forward_value(op, v, c, limit)
            if t is not None and t in missing:
                recovered.setdefault(t, (op, v, c))
            # c op v
            if op in ("-", "/"):
                t2 = forward_value(op, c, v, limit)
                if t2 is not None and t2 in missing:
                    recovered.setdefault(t2, (op, c, v))
    for t in (v + v if v <= limit - v else None,
              v * v if v <= limit // v else None,
              v // v):
        if t is not None and t in missing:
            recovered.setdefault(t, ("self", v, v))
    return recovered


def conditional_users(h, cwit, K):
    """Missing values whose conditional first derivation uses h directly."""
    users = []
    for t, (op, a, b) in cwit.items():
        if t in K:
            continue
        if a == h or b == h:
            other = b if a == h else a
            users.append((t, op, a, b, other))
    return users


def temp_swap_candidates(W, K, h, puzzle, cwit, limit, cap_operands=260):
    """Step-2: replace temporary h by u, rewriting all direct users."""
    users = conditional_users(h, cwit, K)
    if not users:
        return []
    operands = sorted(K)
    if len(operands) > cap_operands:
        operands = operands[:cap_operands]
    common = None
    for t, op, a, b, other in users:
        cand = set(inverse_self(t, limit))
        # Prefer the original partner first; it is in W/conditionally reachable.
        cs = set(operands)
        if other != h:
            cs.add(other)
        for c in cs:
            if c == h:
                continue
            cand |= inverse_operands(t, c, limit)
        # Only conditionally available operands; old conditional nodes are in W.
        cand &= (W - {h}) | {x for x in cand if x not in W}
        cand = {u for u in cand if u not in W}
        if common is None:
            common = cand
        else:
            common &= cand
        if not common:
            return []
    good = []
    for u in sorted(common):
        # forward double-check of every user's rewritten relation
        ok = True
        for t, op, a, b, other in users:
            hit = False
            if apply_binary(op, u, other, limit) == t or apply_binary(op, other, u, limit) == t:
                hit = True
            if not hit:
                # allow a different reachable operand from K
                for c in operands:
                    if apply_binary(op, u, c, limit) == t or apply_binary(op, c, u, limit) == t:
                        hit = True
                        break
            if not hit:
                ok = False
                break
        if ok:
            # secondary relation to old values (PLAN prefers this)
            links = 0
            for c in operands:
                for op in OPS:
                    if apply_binary(op, u, c, limit) is not None:
                        links += 1
            good.append((u, len(users), links))
    good.sort(key=lambda x: (-x[1], -x[2], x[0]))
    return [g[0] for g in good]


# ---------------------------------------------------------------- state search

class Node:
    __slots__ = ("W", "K", "wit", "needed", "D", "I", "depth", "steps",
                 "first_empty", "missing_targets", "missing_total")

    def __init__(self, W, K, wit, needed, D, I, depth, steps, first_empty):
        self.W = W
        self.K = K
        self.wit = wit
        self.needed = needed
        self.D = D
        self.I = I
        self.depth = depth
        self.steps = steps
        self.first_empty = first_empty
        self.missing_targets = 0
        self.missing_total = 0


def make_node(puzzle, W, depth, steps, group, I_prev, first_empty_prev, parent_K=None):
    start = set(puzzle["start"])
    T = puzzle["goal"]
    K, wit, edges = closure(W, start)
    if T <= K:
        return "closed", (K, wit)
    D = compute_D(W, K, edges, start, T)
    if not D:
        return "emptyD", None
    Ip = (I_prev & D) if I_prev is not None else D
    if group == "A":
        if not Ip:
            return "rejected_I", None
        I = Ip
        first_empty = None
    else:
        I = Ip
        first_empty = first_empty_prev
        if first_empty is None and not Ip:
            first_empty = depth
    needed, _ = needed_graph(start, T, K, wit)
    node = Node(W, K, wit, needed, D, I, depth, steps, first_empty)
    node.missing_targets = len(T - K)
    node.missing_total = len(W - K)
    return "ok", node


def candidate_moves(node, puzzle, start, parent_pref, group, limits):
    """Generate (y, v, kind, detail) exchanges from a state."""
    W, K = node.W, node.K
    T = puzzle["goal"]
    limit = puzzle["limit"]
    dead = sorted((W - start - T) - node.needed)
    moves = []
    seen = set()

    # ---- step 3/4: drop a dead/unused old value, add a forward value that
    # recovers at least one missing value in one step.
    missing = W - K
    fwd, mult = forward_values(K, limit, W)
    ranked = []
    for v, recipe in fwd.items():
        rec = direct_recoveries(v, K, missing, limit)
        if rec:
            score = (len([t for t in rec if t in T]), len(rec), mult.get(v, 1))
            ranked.append((score, v, recipe, rec))
    ranked.sort(key=lambda x: (-x[0][0], -x[0][1], -x[0][2], x[1]))
    max_fwd = limits["max_fwd"]
    for score, v, recipe, rec in ranked[:max_fwd]:
        # choose a small deterministic set of dead y values to remove
        choices = []
        recovered_vals = set(rec)
        for y in dead:
            if y in recovered_vals:
                continue
            choices.append(y)
            if len(choices) >= limits["y_per_v"]:
                break
        if not choices:
            choices = dead[:limits["y_per_v"]]
        for y in choices:
            key = (y, v, "dead")
            if key in seen:
                continue
            seen.add(key)
            moves.append((y, v, "dead", {"recipe": recipe, "rec": sorted(rec), "score": score}))

    # Keep a few productive non-recovering forward values (two-end guidance).
    if limits.get("nonrec", 0):
        productive = []
        for v in fwd:
            if v in {m[1] for m in moves}:
                continue
            # count how many new values v can make with K that may help
            links = 0
            for c in K:
                for op in OPS:
                    if forward_value(op, v, c, limit) is not None:
                        links += 1
            if links:
                productive.append((links, mult.get(v, 1), v))
        productive.sort(key=lambda x: (-x[0], -x[1], x[2]))
        used = 0
        for links, mu, v in productive:
            if used >= limits["nonrec"]:
                break
            for y in dead[:1]:
                key = (y, v, "dead")
                if key in seen:
                    continue
                seen.add(key)
                moves.append((y, v, "dead", {"recipe": fwd[v], "rec": [], "score": (0, 0, mu), "productive": links}))
                used += 1

    # ---- step 2: replace a temporary value h by u using its direct users
    h_cap = limits["h_cap"]
    hs = sorted(node.D)
    truncated_h = max(0, len(hs) - h_cap)
    for h in hs[:h_cap]:
        cwit = None
        try:
            CK, cwit, _ = closure(W, start | {h})
        except Exception:
            continue
        if CK != W:
            continue
        for u in temp_swap_candidates(W, K, h, puzzle, cwit, limit)[:limits["u_per_h"]]:
            key = (h, u, "temp")
            if key in seen:
                continue
            seen.add(key)
            moves.append((h, u, "temp", {"h": h, "u": u, "kind": "temp_swap", "truncated_h": truncated_h}))
    return moves, truncated_h


def move_rank(move, node):
    y, v, kind, detail = move
    rec = detail.get("rec") or []
    t_rec = sum(1 for t in rec if t in node.W and t not in node.K)
    if kind == "temp":
        return (0, -t_rec, v)
    return (0 if rec else 1, -len(rec), -detail.get("score", (0, 0, 0))[0], v)


def target_impact(witness, T=()):
    """Descendant counts for each witness value (all, and non-target only)."""
    ordered = list(witness)
    index = {}
    ancestors = {}
    for i, v in enumerate(ordered):
        op, a, b = witness[v]
        ancestors[v] = ancestors.get(a, 0) | ancestors.get(b, 0) | (1 << i)
        index[v] = i
    counts = Counter()
    non_target = Counter()
    for v in ordered:
        mask = ancestors[v]
        is_nt = 0 if v in T else 1
        while mask:
            bit = mask & -mask
            y = ordered[bit.bit_length() - 1]
            counts[y] += 1
            non_target[y] += is_nt
            mask -= bit
    return counts, non_target


def evaluate_exchange(node, puzzle, y, v, kind, detail, group, parent_pref, L,
                      edges_override=None):
    """Evaluate W' = W - {y} + {v}; returns (status, payload, info)."""
    start = set(puzzle["start"])
    T = puzzle["goal"]
    Wp = frozenset((set(node.W) - {y}) | {v})
    if edges_override is not None:
        Kp, witp = closure_from_edges(edges_override, start)
        edgesp = edges_override
    else:
        Kp, witp, edgesp = closure(Wp, start)
    step_desc = (y, v, kind, dict(detail))
    if T <= Kp:
        needed, graph = needed_graph(start, T, Kp, witp)
        program, mode = schedule_program(puzzle, graph, parent_pref)
        win = program is not None and len(program) < L
        info = {"y": y, "v": v, "kind": kind, "detail": detail, "program": program,
                "schedule": mode, "steps": node.steps + [step_desc],
                "depth": node.depth + 1,
                "peak": peak_live(program) if program is not None else None,
                "length": len(program) if program is not None else None,
                "win": win, "closed": True, "Wp_size": len(Wp)}
        if program is not None:
            try:
                replay(puzzle, program)
            except ValueError as exc:
                info["replay_error"] = str(exc)
                info["win"] = False
        return ("closed", None, info)
    Dp = compute_D(Wp, Kp, edgesp, start, T)
    if not Dp:
        return ("pruned_D", None, {"y": y, "v": v, "kind": kind, "detail": detail})
    Ip = node.I & Dp
    if group == "A":
        if not Ip:
            return ("rejected_I", None, {"y": y, "v": v, "kind": kind, "detail": detail,
                                          "Dp": len(Dp)})
        I = Ip
        first_empty = None
    else:
        I = Ip
        first_empty = node.first_empty
        if first_empty is None and not Ip:
            first_empty = node.depth + 1
    needed, _ = needed_graph(start, T, Kp, witp)
    child = Node(Wp, Kp, witp, needed, Dp, I, node.depth + 1,
                 node.steps + [step_desc], first_empty)
    child.missing_targets = len(T - Kp)
    child.missing_total = len(Wp - Kp)
    return ("ok", child, {"y": y, "v": v, "kind": kind, "detail": detail})


def expand_node(node, puzzle, parent_pref, group, limits, deadline, seen_sets, L):
    start = set(puzzle["start"])
    T = puzzle["goal"]
    limit = puzzle["limit"]
    W, K = node.W, node.K
    children = []
    stats = Counter()
    seen_pairs = set()
    first_temp = None

    def handle(y, v, kind, detail, edges_override=None):
        nonlocal first_temp
        if time.process_time() >= deadline:
            stats["deadline_cut"] += 1
            return
        if (y, v) in seen_pairs or y not in W or v in W:
            return
        seen_pairs.add((y, v))
        stats["evaluated"] += 1
        status, payload, info = evaluate_exchange(node, puzzle, y, v, kind, detail,
                                                  group, parent_pref, L, edges_override)
        stats[status] += 1
        if kind == "temp":
            stats["temp_" + status] += 1
            if status in ("ok", "closed"):
                stats["temp_accepted"] += 1
                if first_temp is None:
                    root_x = node.steps[0][1] if node.steps and node.steps[0][0] == "root" else None
                    path = [list(s[:3]) if len(s) >= 3 else list(s) for s in node.steps[1:]]
                    path.append([y, v, "temp"])
                    rec = {"depth": node.depth + 1, "h": y, "u": v, "status": status,
                           "root_x": root_x, "path": path}
                    if status == "ok" and payload is not None:
                        rec.update({"missing_targets": payload.missing_targets,
                                    "missing_total": payload.missing_total,
                                    "Kp": len(payload.K), "Dp": len(payload.D),
                                    "Ip": len(payload.I),
                                    "first_empty": payload.first_empty,
                                    "missing_targets_list": sorted(T - payload.K)[:12],
                                    "missing_total_list": sorted(payload.W - payload.K)[:12],
                                    "Dp_list": sorted(payload.D)[:12],
                                    "Ip_list": sorted(payload.I)[:12]})
                    else:
                        rec.update({"length": info.get("length"),
                                    "schedule": info.get("schedule"),
                                    "win": info.get("win")})
                    first_temp = rec
        if status == "closed":
            children.append(("closed", None, info))
        elif status == "ok":
            if "min_mt" not in stats or payload.missing_targets < stats["min_mt"]:
                stats["min_mt"] = payload.missing_targets
            if "min_missing" not in stats or payload.missing_total < stats["min_missing"]:
                stats["min_missing"] = payload.missing_total
            children.append(("ok", payload, info))

    # ---- step 3/4: add one forward value; choose y by dependency impact.
    missing = W - K
    req = required_values(K, missing, limit, W)
    fwd, mult = forward_values(K, limit, W, wanted=req)
    stats["required_values"] = len(req)
    scored = []
    for v, recipe in fwd.items():
        rec = direct_recoveries(v, K, missing, limit)
        scored.append((len(rec), mult.get(v, 1), v, recipe, rec))
    scored.sort(key=lambda x: (-x[0], -x[1], x[2]))
    stats["forward_total"] = len(scored)
    v_cap = limits["v_cap"]
    stats["forward_truncated"] = max(0, len(scored) - v_cap)
    dead_all = sorted(W - start - T)
    for nrec, mu, v, recipe, rec in scored[:v_cap]:
        if time.process_time() >= deadline:
            break
        Wplus = set(W) | {v}
        Kplus, witplus, edgesplus = closure(Wplus, start)
        gains = len(Kplus - (K | {v}))
        if T <= Kplus:
            stats["strong_forward"] += 1
            counts, ntcounts = target_impact(witplus, T)
            # 1) leaf values unused by any target can be dropped to close now.
            leaf_ys = sorted(y for y in dead_all
                             if ntcounts.get(y, 1) <= 1 and counts.get(y, 0) <= 1)
            # 2) removing y must leave another non-target value unreachable
            #    so that it can serve as a temporary helper for D(W').
            temp_ys = sorted((y for y in dead_all if ntcounts.get(y, 0) >= 2),
                             key=lambda y: (ntcounts.get(y, 0), counts.get(y, 0), y))
            ys = []
            for y in leaf_ys[:limits["y_leaf"]] + temp_ys[:limits["y_strong"]]:
                if y not in ys:
                    ys.append(y)
            tried = 0
            for y in ys[:limits["y_strong"]]:
                if time.process_time() >= deadline:
                    break
                before = stats["evaluated"]
                handle(y, v, "strong", {"recipe": recipe, "Kplus": len(Kplus),
                                         "rec": sorted(rec)[:8],
                                         "impact": counts.get(y, 0),
                                         "ntimpact": ntcounts.get(y, 0)},
                       edges_without(edgesplus, y))
                if stats["evaluated"] > before:
                    tried += 1
            stats["strong_y_tried"] += tried
        else:
            # weaker progress: keep states that close new values or recover
            # missing intermediates; drop a value that is still unreachable.
            if gains > 0 or nrec > 0:
                stats["weak_forward"] += 1
                unreach = sorted(y for y in dead_all if y not in Kplus)
                if not unreach:
                    unreach = dead_all[:limits["y_weak"]]
                for y in unreach[:limits["y_weak"]]:
                    if time.process_time() >= deadline:
                        break
                    handle(y, v, "weak", {"recipe": recipe, "Kplus": len(Kplus),
                                           "gains": gains, "rec": sorted(rec)[:8]},
                           edges_without(edgesplus, y))

    # ---- step 2: replace temporary h by u rewriting all direct users.
    hs = sorted(node.D)
    stats["truncated_h"] = max(0, len(hs) - limits["h_cap"])
    for h in hs[:limits["h_cap"]]:
        if time.process_time() >= deadline:
            break
        CK, cwit, _ = closure(W, start | {h})
        if CK != W:
            continue
        us = temp_swap_candidates(W, K, h, puzzle, cwit, limit)[:limits["u_per_h"]]
        stats["temp_candidates"] += len(us)
        for u in us:
            if time.process_time() >= deadline:
                break
            handle(h, u, "temp", {"h": h, "u": u, "kind": "temp_swap"})
    stats["moves"] = len(seen_pairs) + stats["forward_truncated"]
    stats["temp_first"] = first_temp
    return children, dict(stats)


def search_puzzle(puzzle, program, group, budget, seed=0, max_depth=8, beam=64,
                  work_cap_node=120000, move_caps=None, only_root=None):
    """Run one group (A or B) on one parent program for budget CPU seconds."""
    t0 = time.process_time()
    deadline = t0 + budget
    start = set(puzzle["start"])
    T = puzzle["goal"]
    limit = puzzle["limit"]
    V = replay(puzzle, program)
    L = len(program)
    parent_pref = list(recipes(puzzle, program).keys())
    limits = {"v_cap": 40, "y_leaf": 3, "y_strong": 4, "y_weak": 2,
              "h_cap": 6, "u_per_h": 4}
    if move_caps:
        limits.update(move_caps)
    stats = Counter()
    roots = []
    xs = sorted((V - start) - T)
    if only_root is not None:
        xs = [x for x in xs if x == only_root]
    for x in xs:
        if time.process_time() >= deadline:
            stats["roots_skipped_time"] += 1
            continue
        W = frozenset(V - {x})
        K, wit, edges = closure(W, start)
        if T <= K:
            # deleting one value already closes targets (should be a strict win)
            needed, graph = needed_graph(start, T, K, wit)
            prog, mode = schedule_program(puzzle, graph, parent_pref)
            if prog is not None and len(prog) < L:
                return {"puzzle": puzzle["id"], "group": group, "L": L, "best": len(prog),
                        "program": prog, "schedule": mode, "root_x": x, "steps": [("root", x)],
                        "stats": dict(stats), "cpu": time.process_time() - t0,
                        "peak": peak_live(prog)}
            continue
        D = compute_D(W, K, edges, start, T)
        if not D:
            continue
        needed, _ = needed_graph(start, T, K, wit)
        node = Node(W, K, wit, needed, D, set(D), 0, [("root", x)], None)
        node.missing_targets = len(T - K)
        node.missing_total = len(W - K)
        roots.append({"x": x, "node": node, "beam": [node], "depth": 0, "exhausted": False,
                      "truncated_nodes": 0, "truncated_moves": 0})
    stats["roots_total"] = len(xs)
    stats["roots_with_D"] = len(roots)
    # interleave groups by uncovered target count, ascending, ties integer x
    by_count = {}
    for r in roots:
        by_count.setdefault(r["node"].missing_targets, []).append(r)
    ordered = []
    keys = sorted(by_count)
    pos = {k: 0 for k in keys}
    while len(ordered) < len(roots):
        for k in keys:
            if pos[k] < len(by_count[k]):
                ordered.append(by_count[k][pos[k]])
                pos[k] += 1
    best = None
    best_closed_ge = None
    seen_sets = set()
    active = ordered
    depth_hist = Counter()
    while active and time.process_time() < deadline:
        next_active = []
        for root in active:
            if time.process_time() >= deadline:
                break
            if root["depth"] >= max_depth:
                continue
            children = []
            tr_moves = tr_nodes = 0
            for node in root["beam"]:
                if time.process_time() >= deadline:
                    break
                out, st = expand_node(node, puzzle, parent_pref, group, limits, deadline, seen_sets, L)
                for key, val in st.items():
                    if isinstance(val, (int, float)):
                        if key in ("min_mt", "min_missing"):
                            stats[key] = min(stats[key], val) if key in stats else val
                        else:
                            stats[key] += val
                    elif key == "temp_first" and val is not None and stats.get(key) is None:
                        stats[key] = val
                stats["states_evaluated"] += st.get("evaluated", 0)
                tr = st.get("forward_truncated", 0)
                tr_moves += tr
                root["truncated_moves"] += tr
                for item in out:
                    children.append(item)
            if not children:
                root["exhausted"] = True
                continue
            wins = [c for c in children if c[0] == "closed"]
            for c in wins:
                info = c[2]
                if info["win"] and info["program"] is not None:
                    cand = {"length": len(info["program"]), "program": info["program"],
                            "steps": info["steps"], "schedule": info["schedule"],
                            "peak": info["peak"], "root_x": root["x"],
                            "detail": info["detail"], "depth": info["depth"]}
                    if best is None or cand["length"] < best["length"]:
                        best = cand
                        stats["wins"] += 1
                elif info["program"] is None:
                    stats["closed_no_schedule"] += 1
                else:
                    if "replay_error" in info:
                        stats["closed_replay_error"] += 1
                    else:
                        stats["closed_not_shorter"] += 1
                        ln = len(info["program"])
                        if best_closed_ge is None or ln < best_closed_ge["length"]:
                            best_closed_ge = {"length": ln, "schedule": info["schedule"],
                                              "steps": info["steps"], "peak": info["peak"],
                                              "kind": info["kind"]}
            ok_children = [c[1] for c in children if c[0] == "ok"]
            # deduplicate by W within the root beam (keep simpler path)
            dedup = {}
            for child in ok_children:
                key = child.W
                old = dedup.get(key)
                if old is None or (child.first_empty is None and old.first_empty is not None):
                    dedup[key] = child
            ok_children = list(dedup.values())
            # rank two ways and keep top beam
            way1 = sorted(ok_children, key=lambda n: (n.missing_targets, n.missing_total,
                                                      len(n.I) if group == "A" else -len(n.D),
                                                      n.depth))
            way2 = sorted(ok_children, key=lambda n: (-len(n.K & root["node"].W), n.missing_total,
                                                      -(len(n.I) if group == "A" else len(n.D))))
            kept = []
            seen = set()
            for arr in (way1, way2):
                for n in arr:
                    if len(kept) >= beam:
                        break
                    if id(n) not in seen:
                        seen.add(id(n))
                        kept.append(n)
            root["truncated_nodes"] += max(0, len(ok_children) - len(kept))
            root["beam"] = kept
            root["depth"] += 1
            depth_hist[root["depth"]] += 1
            if root["depth"] < max_depth and kept:
                next_active.append(root)
        active = next_active
        stats["roots_active_last_round"] = len(active)
    stats["max_depth_reached"] = max([r["depth"] for r in roots], default=0) if roots else 0
    stats["roots_depth_hist"] = dict(sorted(depth_hist.items()))
    stats["roots_exhausted"] = sum(1 for r in roots if r["exhausted"])
    stats["truncated_nodes"] = sum(r["truncated_nodes"] for r in roots)
    stats["truncated_moves"] = sum(r["truncated_moves"] for r in roots)
    stats["roots_not_started"] = sum(1 for r in ordered if r["depth"] == 0)
    cpu = time.process_time() - t0
    result = {"puzzle": puzzle["id"], "group": group, "L": L,
              "best": best["length"] if best else L, "win": bool(best),
              "cpu": cpu, "budget": budget, "stats": dict(stats),
              "limits": limits, "root_count": len(roots), "roots_planned": len(ordered),
              "best_closed": best_closed_ge}
    if best:
        result.update({"program": best["program"], "steps": best["steps"],
                       "schedule": best["schedule"], "peak": best["peak"],
                       "root_x": best["root_x"], "best_depth": best["depth"]})
        # verify final program
        replay(puzzle, best["program"])
    return result


# ---------------------------------------------------------------- regressions

def load_0494_snapshot():
    path = Path("data/wb_maped_r74/runs/g2/g2_scored_0494_1_0291fa8b/scored_0494_74049421.snap.jsonl")
    lines = path.read_text(encoding="utf-8").splitlines()
    rec = json.loads(lines[2])
    program = rec["program"]
    import hashlib
    sha = hashlib.sha256(json.dumps(program, separators=(",", ":")).encode()).hexdigest()
    return program, sha


def regress_0494(budget=20.0, verbose=True):
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    puzzle = puzzles["scored_0494"]
    program, sha = load_0494_snapshot()
    assert sha == "7fec38d2c733e4a416be29605eae7d465d6760229bd474dbf5eadd827ab96b95", sha
    V = replay(puzzle, program)
    start = set(puzzle["start"])
    T = puzzle["goal"]
    out = {}
    repro = exhaustive_repro_0494(budget=budget, max_v=100, verbose=verbose)
    out["repro"] = {k: v for k, v in repro.items() if k != "program"}
    if repro.get("length"):
        replay(puzzle, repro["program"])
        assert len(repro["program"]) == repro["length"] < 200
        out["repro"]["verified"] = True
    # explicit root x=1 narrow verification of the documented two exchanges
    W0 = frozenset(V - {1})
    K0, wit0, e0 = closure(W0, start)
    D0 = compute_D(W0, K0, e0, start, T)
    W1 = frozenset(W0 - {857298} | {2477})
    K1, wit1, e1 = closure(W1, start)
    D1 = compute_D(W1, K1, e1, start, T)
    W2 = frozenset(W1 - {4532205} | {230077})
    K2, wit2, e2 = closure(W2, start)
    out["narrow"] = {"D0": len(D0), "K0": len(K0), "missing0": len(W0 - K0),
                     "D1": len(D1), "K1": len(K1), "missing1": len(W1 - K1),
                     "K2": len(K2), "missing2": len(W2 - K2), "closed2": T <= K2}
    return out


def regress_0508(verbose=True):
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    puzzle = puzzles["scored_0508"]
    bank = read_bank(Path("submissions/local-verified-124122/candidate.csv"), puzzles, partial=True)
    program = bank["scored_0508"]
    L = len(program)
    V = replay(puzzle, program)
    start = set(puzzle["start"])
    T = puzzle["goal"]
    W = frozenset(V - {6097139111})
    K, wit, edges = closure(W, start)
    D = compute_D(W, K, edges, start, T)
    p = 212599496780482
    u = 701428628962043
    out = {"L": L, "W_minus_K": len(W - K), "D": sorted(D)[:10], "lenD": len(D),
           "p_in_D": p in D}
    # verify conditional graph from S+p covers W and direct users of p
    CK, cwit, _ = closure(W, start | {p})
    out["cond_p_closes"] = CK == W
    users = conditional_users(p, cwit, K)
    out["direct_users_p"] = users
    # candidate generator step2 should include u
    cands = temp_swap_candidates(W, K, p, puzzle, cwit, puzzle["limit"], cap_operands=400)
    out["temp_cands_has_u"] = u in cands
    out["temp_cands_len"] = len(cands)
    out["temp_cands_head"] = cands[:10]
    # A vs B evaluation of the p->u transition
    Wp = frozenset(W - {p} | {u})
    Kp, witp, ep = closure(Wp, start)
    Dp = compute_D(Wp, Kp, ep, start, T)
    out["Kp_missing"] = len(Wp - Kp)
    out["Dp_len"] = len(Dp)
    out["Dp_has_u"] = u in Dp
    out["I_intersect"] = sorted((D & Dp))
    # A: I' empty -> rejected; B: Dp nonempty -> valid conditional state
    out["A_rejects"] = not (D & Dp)
    out["B_accepts"] = bool(Dp)
    # no real closure -> must not produce a 177 program
    out["fake_177_real_closed"] = T <= Kp
    # verify forward identities quoted in PLAN
    out["id1"] = (u - 542965491164330 == 158463137797713)
    out["id2"] = (u + 54136358982769 == 755564987944812)
    if verbose:
        print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return out


def exhaustive_repro_0494(budget=60.0, max_v=4, verbose=True):
    """Systematic two-exchange search on the documented 0494 snapshot root.

    No numeric constants from the PLAN table are hard-coded: for each strong
    forward value all dependency-ranked deletion candidates are tried, then
    accepted states get one more strong exchange until a real schedule wins.
    """
    t0 = time.process_time()
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    puzzle = puzzles["scored_0494"]
    program, sha = load_0494_snapshot()
    assert sha == "7fec38d2c733e4a416be29605eae7d465d6760229bd474dbf5eadd827ab96b95"
    start = set(puzzle["start"]); T = puzzle["goal"]; limit = puzzle["limit"]
    V = replay(puzzle, program); L = len(program)
    pref = list(recipes(puzzle, program).keys())
    W0 = frozenset(V - {1})
    K0, wit0, e0 = closure(W0, start)
    D0 = compute_D(W0, K0, e0, start, T)
    need0, _ = needed_graph(start, T, K0, wit0)
    root = Node(W0, K0, wit0, need0, D0, set(D0), 0, [("root", 1)], None)
    root.missing_targets = len(T - K0); root.missing_total = len(W0 - K0)
    missing = W0 - K0
    req = required_values(K0, missing, limit, W0)
    fwd, mult = forward_values(K0, limit, W0, wanted=req)
    vlist = sorted(fwd, key=lambda v: (-len(direct_recoveries(v, K0, missing, limit)),
                                       -mult.get(v, 1), v))[:max_v]
    tried_states = 0; valid_children = 0
    for v1 in vlist:
        if time.process_time() - t0 > budget:
            break
        Wplus = set(W0) | {v1}
        Kp, wp, ep = closure(Wplus, start)
        if not (T <= Kp):
            continue
        counts, nt = target_impact(wp, T)
        leaf_ys = sorted(y for y in W0 - start - T
                         if nt.get(y, 1) <= 1 and counts.get(y, 0) <= 1)
        temp_ys = sorted((y for y in W0 - start - T if nt.get(y, 0) >= 2),
                         key=lambda y: (nt.get(y, 0), counts.get(y, 0), y))
        children = []
        for y1 in leaf_ys + temp_ys:
            if time.process_time() - t0 > budget:
                break
            tried_states += 1
            st, child, info = evaluate_exchange(root, puzzle, y1, v1, "strong",
                                                {"pair": v1}, "B", pref, L,
                                                edges_without(ep, y1))
            if st == "closed" and info.get("win"):
                if verbose:
                    print("0494 repro depth1", y1, v1, info["length"], flush=True)
                return {"length": info["length"], "program": info["program"],
                        "steps": info["steps"], "schedule": info["schedule"],
                        "peak": info["peak"], "cpu": time.process_time() - t0,
                        "tried": tried_states}
            if st == "ok":
                valid_children += 1
                children.append((child, y1, info))
        # second exchange from each accepted state
        for child, y1, info1 in children:
            if time.process_time() - t0 > budget:
                break
            missing2 = child.W - child.K
            req2 = required_values(child.K, missing2, limit, child.W)
            fwd2, mult2 = forward_values(child.K, limit, child.W, wanted=req2)
            for v2 in sorted(fwd2, key=lambda x: (-len(direct_recoveries(x, child.K, missing2, limit)),
                                                   -mult2.get(x, 1), x))[:8]:
                if time.process_time() - t0 > budget:
                    break
                Wplus2 = set(child.W) | {v2}
                Kp2, wp2, ep2 = closure(Wplus2, start)
                if not (T <= Kp2):
                    continue
                counts2, nt2 = target_impact(wp2, T)
                leaf2 = sorted(y for y in child.W - start - T
                               if nt2.get(y, 1) <= 1 and counts2.get(y, 0) <= 1)
                temp2 = sorted((y for y in child.W - start - T if nt2.get(y, 0) >= 2),
                               key=lambda y: (nt2.get(y, 0), counts2.get(y, 0), y))
                # closing leaves first; then a small number of temp candidates
                for y2 in leaf2 + temp2[:4]:
                    if time.process_time() - t0 > budget:
                        break
                    st2, child2, info2 = evaluate_exchange(child, puzzle, y2, v2, "strong",
                                                           {"pair": v2}, "B", pref, L,
                                                           edges_without(ep2, y2))
                    if st2 == "closed" and info2.get("win"):
                        if verbose:
                            print("0494 repro depth2", (y1, v1), (y2, v2),
                                  info2["length"], info2["schedule"], flush=True)
                        return {"length": info2["length"], "program": info2["program"],
                                "steps": info2["steps"], "schedule": info2["schedule"],
                                "peak": info2["peak"], "cpu": time.process_time() - t0,
                                "tried": tried_states, "valid_children": valid_children}
    return {"length": None, "cpu": time.process_time() - t0,
            "tried": tried_states, "valid_children": valid_children, "vlist": vlist}


# ---------------------------------------------------------------- CLI/pilot

def _worker(args):
    puzzle_id, program, group, budget, outpath, max_depth = args
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    puzzle = puzzles[puzzle_id]
    res = search_puzzle(puzzle, program, group, budget=budget, max_depth=max_depth)
    Path(outpath).write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    return outpath


def run_pilot(base, outdir, budget, puzzles_ids, max_depth, parallel):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=False)
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    if base.endswith(".json"):
        banks = json.loads(Path(base).read_text(encoding="utf-8"))
        programs = {k: banks[k] for k in puzzles_ids}
    else:
        bank = read_bank(Path(base), puzzles, partial=True)
        programs = {k: bank[k] for k in puzzles_ids}
    jobs = []
    for pid in puzzles_ids:
        for group in ("A", "B"):
            outpath = str(outdir / f"{pid}_{group}.json")
            jobs.append((pid, programs[pid], group, budget, outpath, max_depth))
    print("launching", len(jobs), "jobs; budget", budget, "CPU s each", flush=True)
    with mp.Pool(processes=parallel) as pool:
        for path in pool.imap_unordered(_worker, jobs):
            d = json.loads(Path(path).read_text(encoding="utf-8"))
            print("done", d["puzzle"], d["group"], "best", d["best"], "L", d["L"],
                  "win", d["win"], "cpu", round(d["cpu"], 1), flush=True)
    results = {}
    for path in sorted(outdir.glob("*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        results[f"{d['puzzle']}_{d['group']}"] = d
    print(json.dumps({k: {"L": v["L"], "best": v["best"], "win": v["win"],
                          "cpu": round(v["cpu"], 1), "stats": v["stats"]}
                      for k, v in results.items()}, ensure_ascii=False, indent=1))
    return results


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("regress0494")
    p.add_argument("--budget", type=float, default=20.0)
    p = sub.add_parser("regress0508")
    p = sub.add_parser("search")
    p.add_argument("--base", required=True)
    p.add_argument("--puzzle", required=True)
    p.add_argument("--group", choices=["A", "B"], required=True)
    p.add_argument("--budget", type=float, default=120.0)
    p.add_argument("--out", required=True)
    p.add_argument("--max-depth", type=int, default=8)
    p.add_argument("--from-json", action="store_true")
    p = sub.add_parser("pilot")
    p.add_argument("--base", required=True)
    p.add_argument("--outdir", required=True)
    p.add_argument("--budget", type=float, default=120.0)
    p.add_argument("--puzzles", nargs="+", required=True)
    p.add_argument("--max-depth", type=int, default=8)
    p.add_argument("--parallel", type=int, default=8)
    args = ap.parse_args()
    if args.cmd == "regress0494":
        print(json.dumps(regress_0494(args.budget), ensure_ascii=False, indent=1, default=str))
    elif args.cmd == "regress0508":
        regress_0508()
    elif args.cmd == "search":
        puzzles = load_puzzles(Path("data/puzzles.csv"))
        if args.base.endswith(".json"):
            program = json.loads(Path(args.base).read_text(encoding="utf-8"))[args.puzzle]
        else:
            program = read_bank(Path(args.base), puzzles, partial=True)[args.puzzle]
        res = search_puzzle(puzzles[args.puzzle], program, args.group, args.budget, max_depth=args.max_depth)
        Path(args.out).write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
        print(json.dumps({k: v for k, v in res.items() if k not in ("program",)}, ensure_ascii=False, default=str))
    elif args.cmd == "pilot":
        run_pilot(args.base, args.outdir, args.budget, args.puzzles, args.max_depth, args.parallel)


if __name__ == "__main__":
    main()
