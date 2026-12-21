"""Multi-branch shared-cost rewriting (R56 plan, Codex 7900812514).

Implements the plan in PLAN.md "多分支共享计算":
  * program DAG, output/segment decomposition and independence stats;
  * fixed-input S, inverse arithmetic to a shared intermediate h;
  * bounded recipes for h from S (cost 1..3), suffix costs for outputs;
  * min-cut (Dinic) selection of jointly rewritten segments with subset check;
  * schedule / repack / replay of whole-puzzle candidates;
  * artificial positive/negative tests, hidden-junction regression and the
    16-puzzle A/B pilot.

Only local files are read.  Nothing here talks to Kaggle.
"""

import argparse
import csv
import json
import operator
import os
import sys
import time
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from frontier import load_puzzles, peak_live, replay as full_replay  # noqa: E402
from splice import schedule as splice_schedule  # noqa: E402

OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.floordiv}


def now():
    return time.perf_counter()


def cpu_times():
    """Return (own_cpu_user_sys, children_cpu) on this platform."""
    own = time.process_time()
    child = 0.0
    try:
        import resource  # POSIX only
        ch = resource.getrusage(resource.RUSAGE_CHILDREN)
        child = ch.ru_utime + ch.ru_stime
    except Exception:
        pass
    return own, child


class ProgramGraph:
    """DAG of actual instructions; duplicate values keep separate nodes."""

    def __init__(self, puzzle, program):
        start = puzzle["start"]
        self.goal = set(puzzle["goal"])
        self.limit = puzzle["limit"]
        self.nstart = len(start)
        self.val = list(start)
        self.op = [None] * self.nstart
        self.par = [()] * self.nstart          # distinct parent nodes
        self.par_order = [(None, None)] * self.nstart
        self.instr = [-1] * self.nstart
        self.regs = []
        self.program = program
        reg_node = list(range(self.nstart)) + [None] * (48 - self.nstart)
        self.created = defaultdict(list)
        for idx, (op, i, j, d) in enumerate(program):
            pa, pb = reg_node[i], reg_node[j]
            a, b = self.val[pa], self.val[pb]
            v = OPS[op](a, b)
            nid = len(self.val)
            self.val.append(v)
            self.op.append(op)
            self.par.append((pa,) if pa == pb else (pa, pb))
            self.par_order.append((pa, pb))
            self.instr.append(idx)
            reg_node[d] = nid
            self.created[v].append(nid)
            self.regs.append((i, j, d))
        self.n = len(self.val)
        self.users = [set() for _ in range(self.n)]
        for nid in range(self.nstart, self.n):
            for p in self.par[nid]:
                self.users[p].add(nid)
        self.orig_values = set(self.val)

    def output_nodes(self):
        out = set()
        for t in self.goal:
            nodes = self.created.get(t)
            if nodes:
                out.add(nodes[-1])
        for nid in range(self.nstart, self.n):
            if len(self.users[nid]) >= 2:
                out.add(nid)
        return out

    def segments(self):
        """Partition live nodes into segments ending at output nodes."""
        out = self.output_nodes()
        owner = {}
        dead = []

        def find(nid):
            path = []
            cur = nid
            while True:
                if cur in owner:
                    res = owner[cur]
                    break
                if cur in out:
                    res = cur
                    break
                path.append(cur)
                if len(self.users[cur]) != 1:
                    res = None
                    break
                cur = next(iter(self.users[cur]))
            for x in path:
                owner[x] = res
            return res

        segs = defaultdict(list)
        for nid in range(self.nstart, self.n):
            o = find(nid)
            if o is None:
                dead.append(nid)
            else:
                segs[o].append(nid)
        for o in segs:
            segs[o].sort()
        return dict(segs), dead

    def segment_deps(self, segs):
        """Direct segment dependencies: A depends on B if an A node reads B output."""
        node_owner = {}
        for o, nodes in segs.items():
            for x in nodes:
                node_owner[x] = o
        deps = {}
        for o, nodes in segs.items():
            s = set()
            for x in nodes:
                for p in self.par[x]:
                    op = node_owner.get(p)
                    if op is not None and op != o:
                        s.add(op)
            deps[o] = s
        return deps

    def tied_pairs(self, segs, deps, node_owner):
        """Returns transitive dependency relation among segment outputs."""
        order = list(segs)
        # closure via DFS memo
        memo = {}

        def cl(o):
            if o in memo:
                return memo[o]
            memo[o] = set()
            r = set()
            for x in deps[o]:
                r.add(x)
                r |= cl(x)
            memo[o] = r
            return r

        for o in order:
            cl(o)
        return memo


def stats_for(puzzles, programs, verbose=False):
    total = Counter()
    per = {}
    for key in sorted(programs):
        pz = puzzles[key]
        g = ProgramGraph(pz, programs[key])
        g.goal = pz["goal"]
        segs, dead = g.segments()
        lens = Counter(len(v) for v in segs.values())
        total["segs"] += len(segs)
        total["inner"] += sum(len(v) - 1 for v in segs.values())
        for L, c in lens.items():
            total[f"len{L}"] += c
        total["dead"] += len(dead)
        # duplicate creations of a non-start generated value
        dup = 0
        for v, ns in g.created.items():
            if len(ns) > 1:
                dup += len(ns) - 1
        total["dup_extra"] += dup
        big = [o for o, v in segs.items() if len(v) >= 3]
        if len(big) >= 2:
            total["puz_ge2_len3"] += 1
        deps = g.segment_deps(segs)
        node_owner = {}
        for o, nodes in segs.items():
            for x in nodes:
                node_owner[x] = o
        memo = {}
        def cl(o):
            if o in memo: return memo[o]
            memo[o] = set()
            r = set()
            for x in deps[o]:
                r.add(x); r |= cl(x)
            memo[o] = r
            return r
        for o in segs: cl(o)
        pairs = 0
        for a, b in combinations(big, 2):
            if b in memo[a] or a in memo[b]:
                continue
            pairs += 1
        total["pairs_len3"] += pairs
        if pairs:
            total["puz_indep_pairs"] += 1
        per[key] = dict(len=len(programs[key]), segs=len(segs), big=len(big),
                        pairs=pairs, dead=len(dead), dup=dup)
        if verbose:
            print(key, per[key])
    return total, per


# ----------------------------- inverse arithmetic ---------------------------

def inverse_forms(z, a, limit):
    """All (m, op, side) with 1<=m<=limit and z = m op a (side 0) or a op m (side 1)."""
    out = []
    # z = m + a  /  a + m
    m = z - a
    if 1 <= m <= limit:
        out.append((m, "+", 0))
    if a != 0 and z % a == 0:
        pass
    # z = m - a  => m = z + a
    m = z + a
    if m <= limit:
        out.append((m, "-", 0))
    # z = a - m => m = a - z
    if a > z:
        out.append((a - z, "-", 1))
    # z = m * a => m = z // a
    if z % a == 0:
        m = z // a
        if 1 <= m <= limit:
            out.append((m, "*", 0))
    # z = m / a => m = z * a
    m = z * a
    if m <= limit:
        out.append((m, "/", 0))
    # z = a / m => m = a // z
    if z != 0 and a % z == 0:
        m = a // z
        if 1 <= m <= limit and m != 0:
            out.append((m, "/", 1))
    return out


def gen1_map(S, limit, forbidden):
    """All one-step results from S as value -> (op, a, b), excluding forbidden/S."""
    vals = sorted(set(S))
    sset = set(vals)
    m1 = {}
    n = len(vals)
    for x in range(n):
        a = vals[x]
        for y in range(x, n):
            b = vals[y]
            cand = []
            s = a + b
            if s <= limit:
                cand.append(("+", a, b))
            p = a * b
            if p <= limit:
                cand.append(("*", a, b))
            if a > b:
                cand.append(("-", a, b))
            elif b > a:
                cand.append(("-", b, a))
            if b and a % b == 0 and a // b >= 1:
                cand.append(("/", a, b))
            if a and b % a == 0 and b // a >= 1:
                cand.append(("/", b, a))
            for op, u, v in cand:
                val = OPS[op](u, v)
                if (1 <= val <= limit and val not in forbidden
                        and val not in sset and val not in m1):
                    m1[val] = (op, u, v)
    return m1


def find_h_recipes(h, S, m1, limit, max_cost, deadline=None):
    """Return (cost, steps) recipe for h; steps list of (op, a, b) with leaves in S.
    cost 1/2/3; returns None if not found or budget expired."""
    if h in S:
        return 0, []
    # cost 1
    if h in m1:
        op, a, b = m1[h]
        return 1, [(op, a, b)]
    if max_cost < 2:
        return None
    vals = sorted(set(S))
    # cost 2: square of a one-step result (same operand used twice)
    for m, rec in m1.items():
        if m * m == h:
            return 2, [rec, ("*", m, m)]
    # cost 2: h = m op a or a op m with m in m1
    for a in vals:
        for m, op, side in inverse_forms(h, a, limit):
            if m in m1:
                sop, x, y = m1[m]
                step = (op, m, a) if side == 0 else (op, a, m)
                return 2, [(sop, x, y), step]
        if deadline is not None and now() > deadline:
            return None
    if max_cost < 3:
        return None
    # cost 3 (a): combine two one-step results
    for m1val, rec1 in m1.items():
        for m2, op, side in inverse_forms(h, m1val, limit):
            if m2 in m1:
                r2 = m1[m2]
                step = (op, m1val, m2) if side == 0 else (op, m2, m1val)
                return 3, [rec1, r2, step]
        if deadline is not None and now() > deadline:
            return None
    # cost 3 (b): one two-step result with S
    for a in vals:
        for m2, op2, side2 in inverse_forms(h, a, limit):
            for b in vals:
                for p, op1, side1 in inverse_forms(m2, b, limit):
                    if p in m1:
                        r1 = m1[p]
                        st2 = (op1, p, b) if side1 == 0 else (op1, b, p)
                        st3 = (op2, m2, a) if side2 == 0 else (op2, a, m2)
                        return 3, [r1, st2, st3]
            if deadline is not None and now() > deadline:
                return None
    return None


def output_suffixes(t, S, limit, forbidden, with_two=True):
    """All (h, d, suffix_expr) with d<=2; suffix_expr is nested tuple of ops.
    Expressions use ('h',) leaf and S value leaves; internal ops are tuples
    (op, left, right) where leaves are ints from S or the string 'H'.
    """
    vals = sorted(set(S))
    res = {}  # h -> (d, expr)
    # d=1: t = h op a or a op h
    for a in vals:
        for h, op, side in inverse_forms(t, a, limit):
            if h not in forbidden or h in S:
                pass
            expr = (op, "H", a) if side == 0 else (op, a, "H")
            if h not in res or 1 < res[h][0]:
                res[h] = (1, expr)
    if not with_two:
        return res
    # d=2 form A: t = (h op1 a) op2 b  (reverse outer, then inner)
    for b in vals:
        for z, op2, side2 in inverse_forms(t, b, limit):
            outer_left_H = side2 == 0  # z is computed, b the other
            for a in vals:
                for h, op1, side1 in inverse_forms(z, a, limit):
                    if h in res and res[h][0] <= 2:
                        continue
                    inner = (op1, "H", a) if side1 == 0 else (op1, a, "H")
                    expr = (op2, inner, b) if side2 == 0 else (op2, b, inner)
                    res[h] = (2, expr)
    # d=2 form B: t = h op1 (a op2 b) or (a op2 b) op1 h
    for a in vals:
        for b in vals:
            for op2, u, v in (("+", a, b), ("*", a, b), ("-", a, b), ("-", b, a), ("/", a, b), ("/", b, a)):
                if op2 == "-" and u <= v:
                    continue
                if op2 == "/" and (v == 0 or u % v != 0 or u < v):
                    continue
                c = OPS[op2](u, v)
                if not (1 <= c <= limit):
                    continue
                for h, op1, side1 in inverse_forms(t, c, limit):
                    if h in res and res[h][0] <= 2:
                        continue
                    inner = (op2, u, v)
                    expr = (op1, "H", inner) if side1 == 0 else (op1, inner, "H")
                    res[h] = (2, expr)
    return res


# ------------------------------ expression keys ----------------------------

class PlanBuilder:
    """Builds new-op keys and evaluates a plan for a fixed h."""

    def __init__(self, S, limit, forbidden):
        self.S = set(S)
        self.limit = limit
        self.forbidden = set(forbidden)
        self.nodes = {}  # key -> dict(op, left_key, right_key, value, final)
        self.counter = 0

    def skey(self, v):
        return ("S", v)

    def value(self, key):
        if key[0] == "S":
            return key[1]
        return self.nodes[key]["v"]

    def add_op(self, op, lk, rk, final=False):
        a, b = self.value(lk), self.value(rk)
        if op == "+":
            v = a + b
        elif op == "*":
            v = a * b
        elif op == "-":
            if a <= b:
                raise ValueError("subtraction must stay strictly positive")
            v = a - b
        else:
            if b == 0 or a % b != 0:
                raise ValueError("division must be exact")
            v = a // b
        if not (1 <= v <= self.limit):
            raise ValueError("range")
        if not final and v in self.forbidden:
            raise ValueError("forbidden intermediate")
        if not final and v in self.S:
            # value already available as fixed input; reuse S key
            return self.skey(v)
        if op in ("+", "*") and self.value(rk) < self.value(lk):
            lk, rk = rk, lk
        if final:
            key = ("F", op, lk, rk)
        else:
            key = ("N", op, lk, rk)
        if key not in self.nodes:
            self.nodes[key] = dict(op=op, l=lk, r=rk, v=v, final=final)
        return key


def build_h_steps(h, recipe_steps, pb):
    """Add recipe steps to PlanBuilder; return key of h."""
    if not recipe_steps:
        if h not in pb.S:
            raise ValueError("empty recipe for non-S h")
        return pb.skey(h)
    prev = {}
    key = None
    for op, a, b in recipe_steps:
        la = pb.skey(a) if a in pb.S else prev.get(a)
        lb = pb.skey(b) if b in pb.S else prev.get(b)
        if la is None or lb is None:
            raise ValueError("recipe input missing")
        k = pb.add_op(op, la, lb, final=False)
        v = pb.value(k)
        prev[v] = k
        prev[a] = la
        prev[b] = lb
        key = k
    if key is None or pb.value(key) != h:
        raise ValueError("recipe mismatch")
    return key


def realize_plan(expr, hkey, pb, top=True):
    """Build expression with leaves S values or hkey; only the outer op is final."""
    if isinstance(expr, int):
        return pb.skey(expr)
    if expr == "H":
        return hkey
    op, left, right = expr
    lk = realize_plan(left, hkey, pb, top=False)
    rk = realize_plan(right, hkey, pb, top=False)
    return pb.add_op(op, lk, rk, final=top)


def keys_of(key, pb):
    """All non-S keys in the dependency tree of key."""
    out = set()
    stack = [key]
    while stack:
        k = stack.pop()
        if k in out or k[0] == "S":
            continue
        out.add(k)
        n = pb.nodes[k]
        stack.append(n["l"])
        stack.append(n["r"])
    return out


# -------------------------------- max flow ---------------------------------

class Dinic:
    def __init__(self, n):
        self.n = n
        self.g = [[] for _ in range(n)]

    def add(self, u, v, c):
        self.g[u].append([v, c, len(self.g[v])])
        self.g[v].append([u, 0, len(self.g[u]) - 1])

    def maxflow(self, s, t):
        flow = 0
        n = self.n
        while True:
            level = [-1] * n
            level[s] = 0
            q = [s]
            for u in q:
                for v, c, r in self.g[u]:
                    if c > 0 and level[v] < 0:
                        level[v] = level[u] + 1
                        q.append(v)
            if level[t] < 0:
                return flow
            it = [0] * n

            def dfs(u, f):
                if u == t:
                    return f
                while it[u] < len(self.g[u]):
                    e = self.g[u][it[u]]
                    v, c, r = e
                    if c > 0 and level[v] == level[u] + 1:
                        got = dfs(v, min(f, c))
                        if got:
                            e[1] -= got
                            self.g[v][r][1] += got
                            return got
                    it[u] += 1
                return 0

            while True:
                f = dfs(s, 1 << 60)
                if not f:
                    break
                flow += f
        return flow

    def source_side(self, s):
        seen = {s}
        stack = [s]
        while stack:
            u = stack.pop()
            for v, c, r in self.g[u]:
                if c > 0 and v not in seen:
                    seen.add(v)
                    stack.append(v)
        return seen


def select_min_cut(seg_m, seg_ops):
    """seg_m: list of old lengths; seg_ops: list of sets of new op keys per segment.
    Returns (selected_indices, net_gain)."""
    k = len(seg_m)
    if k == 0:
        return [], 0
    total_m = sum(m - 1 for m in seg_m)
    inf = 1 + total_m
    ops = sorted({o for s in seg_ops for o in s}, key=repr)
    op_id = {o: i for i, o in enumerate(ops)}
    S = 0
    seg_base = 1
    op_base = seg_base + k
    T = op_base + len(ops)
    din = Dinic(T + 1)
    for i, m in enumerate(seg_m):
        din.add(S, seg_base + i, m - 1)
        for o in seg_ops[i]:
            din.add(seg_base + i, op_base + op_id[o], inf)
    for j in range(len(ops)):
        din.add(op_base + j, T, 1)
    cut = din.maxflow(S, T)
    side = din.source_side(S)
    sel = [i for i in range(k) if seg_base + i in side]
    union = set()
    for i in sel:
        union |= seg_ops[i]
    gain = sum(seg_m[i] - 1 for i in sel) - len(union)
    assert cut == len(union) + (total_m - sum(seg_m[i] - 1 for i in sel))
    return sel, gain


def brute_select(seg_m, seg_ops):
    k = len(seg_m)
    best = (0, ())
    for mask in range(1 << k):
        sel = [i for i in range(k) if mask >> i & 1]
        union = set()
        for i in sel:
            union |= seg_ops[i]
        gain = sum(seg_m[i] - 1 for i in sel) - len(union)
        key = (gain, -len(sel), tuple(sel))
        if key > (best[0], -len(best[1]), tuple(best[1])):
            best = (gain, tuple(sel))
    return list(best[1]), best[0]


def load_bank(path, puzzles):
    programs = {}
    csv.field_size_limit(1 << 20)
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        r = csv.reader(f, strict=True)
        if next(r, None) != ["id", "program"]:
            raise ValueError("bad bank header")
        for key, cell in r:
            programs[key] = json.loads(cell)
    return programs


def cmd_stats(args):
    puzzles = load_puzzles(Path(args.puzzles))
    bank = load_bank(args.parent, puzzles)
    total, per = stats_for(puzzles, bank, verbose=True)
    print(json.dumps(dict(total), sort_keys=True))
    if args.out:
        Path(args.out).write_text(json.dumps({"total": dict(total), "per": per}, indent=1, sort_keys=True))


# ------------------------------- solver core -------------------------------

def build_segments(g):
    segs, dead = g.segments()
    infos = [dict(o=o, t=g.val[o], m=len(segs[o]), nodes=segs[o])
             for o in sorted(segs)]
    return segs, infos, dead


def independence_closure(segs, deps):
    memo = {}

    def cl(o):
        if o in memo:
            return memo[o]
        memo[o] = set()
        r = set()
        for x in deps[o]:
            r.add(x)
            r |= cl(x)
        memo[o] = r
        return r

    for o in segs:
        cl(o)
    return memo


def build_groups(segs, closure, max_groups=32):
    big = [o for o in segs if len(segs[o]) >= 3]
    pairs = []
    for a, b in combinations(big, 2):
        if b in closure[a] or a in closure[b]:
            continue
        pairs.append((a, b))
    pairs.sort(key=lambda ab: (-(len(segs[ab[0]]) + len(segs[ab[1]])),
                               -min(len(segs[ab[0]]), len(segs[ab[1]])), ab[0], ab[1]))
    covered = set()
    groups = []
    seg_order = sorted(big, key=lambda o: (-len(segs[o]), o))
    for a, b in pairs:
        if (a, b) in covered:
            continue
        G = [a, b]
        for c in seg_order:
            if len(G) >= 8:
                break
            if c in G:
                continue
            if all(not (c in closure[x] or x in closure[c]) for x in G):
                G.append(c)
        groups.append(tuple(sorted(G)))
        for x, y in combinations(G, 2):
            covered.add((min(x, y), max(x, y)))
        if len(groups) >= max_groups:
            break
    cov = sum(1 for a, b in pairs if (min(a, b), max(a, b)) in covered)
    return groups, len(pairs), cov


def group_S(g, segmap, group):
    active = set()
    for o in group:
        active.update(segmap[o])
    marked = set(active)
    stack = list(active)
    while stack:
        x = stack.pop()
        for u in g.users[x]:
            if u not in marked:
                marked.add(u)
                stack.append(u)
    S = set(g.val[:g.nstart])
    for nid in range(g.nstart, g.n):
        if nid not in marked:
            S.add(g.val[nid])
    return S, marked


def group_analyze(g, segmap, group, limit, orig_values, deadline,
                  max_h=256, first_h3=16, counters=None):
    """Return (plans, group_stats).  plans is list dict with pb etc."""
    t0 = now()
    S, marked = group_S(g, segmap, group)
    seg_info = [dict(o=o, t=g.val[o], m=len(segmap[o])) for o in group]
    hmap = defaultdict(dict)
    for i, info in enumerate(seg_info):
        if time.process_time() - counters["cpu0"] > deadline:
            counters["truncated_suffix"] += 1
            break
        res = output_suffixes(info["t"], S, limit, set(), with_two=True)
        for h, (d, expr) in res.items():
            if h in orig_values and h not in S:
                continue
            old = hmap[h].get(i)
            if old is None or d < old[0]:
                hmap[h][i] = (d, expr)
    cand = []
    for h, served in hmap.items():
        if len(served) < 2:
            continue
        score = sum(max(0, seg_info[i]["m"] - d) for i, (d, _) in served.items())
        if h not in S:
            score -= 1
        cand.append((score, h, served))
    cand.sort(key=lambda x: (-x[0], x[1]))
    counters["h_requests_ge2"] += len(cand)
    m1 = None
    plans = []
    tried_recipe = 0
    for rank, (score, h, served) in enumerate(cand):
        if time.process_time() - counters["cpu0"] > deadline:
            counters["truncated_recipe"] += 1
            break
        if rank >= max_h:
            break
        if h in S:
            cost, steps = 0, []
        else:
            if m1 is None:
                m1 = gen1_map(S, limit, orig_values)
                counters["m1_size"] += len(m1)
            maxc = 3 if rank < first_h3 else 2
            got = find_h_recipes(h, S, m1, limit, maxc, deadline=deadline)
            tried_recipe += 1
            if got is None:
                counters["h_not_built"] = counters.get("h_not_built", 0) + 1
                continue
            cost, steps = got
        counters[f"h_built_cost{cost}"] += 1
        pb = PlanBuilder(S, limit, orig_values)
        try:
            hkey = build_h_steps(h, steps, pb)
            final_keys = {}
            N = {}
            ds = {}
            ok = True
            for i, (d, expr) in served.items():
                fk = realize_plan(expr, hkey, pb, top=True)
                if pb.value(fk) != seg_info[i]["t"]:
                    ok = False
                    break
                final_keys[i] = fk
                ks = keys_of(fk, pb)
                N[i] = {k for k in ks if k[0] == "N"}
                ds[i] = d
            if not ok:
                counters["plan_invalid"] += 1
                continue
        except (ValueError, KeyError):
            counters["plan_invalid"] += 1
            continue
        idxs = sorted(served)
        seg_m = [seg_info[i]["m"] for i in idxs]
        seg_ops = [N[i] for i in idxs]
        sel_pos, gain_b = select_min_cut(seg_m, seg_ops)
        sel_br, gain_br = brute_select(seg_m, seg_ops)
        if gain_b != gain_br:
            counters["cut_mismatch"] += 1
        counters["plans"] += 1
        counters["cut_gain_total"] += gain_b
        single = {idxs[j]: seg_m[j] - 1 - len(seg_ops[j]) for j in range(len(idxs))}
        pos_ids = [j for j in range(len(idxs)) if single[idxs[j]] > 0]
        if pos_ids:
            sel_a_rel, gain_a = select_min_cut([seg_m[j] for j in pos_ids],
                                               [seg_ops[j] for j in pos_ids])
            sel_a = [idxs[pos_ids[j]] for j in sel_a_rel]
        else:
            sel_a, gain_a = [], 0
        sel_b = [idxs[j] for j in sel_pos]
        pure_joint = bool(sel_b) and all(single[i] <= 0 for i in sel_b)
        plan = dict(h=h, cost=cost, steps=steps, pb=pb, seg_info=seg_info,
                    final_keys=final_keys, N=N, d=ds, single=single,
                    sel_a=sel_a, gain_a=gain_a, sel_b=sel_b, gain_b=gain_b,
                    pure_joint=pure_joint, score=score)
        plans.append(plan)
    plans.sort(key=lambda p: (-p["gain_b"], -p["gain_a"], p["cost"], p["h"]))
    gs = dict(group=list(group), S_size=len(S), marked=len(marked),
              seg_m=[x["m"] for x in seg_info],
              candidates=len(cand), tried=tried_recipe, plans=len(plans),
              best_gain_b=plans[0]["gain_b"] if plans else 0,
              best_gain_a=plans[0]["gain_a"] if plans else 0,
              pure_joint=sum(1 for p in plans if p["pure_joint"]),
              secs=round(now() - t0, 3))
    return plans, gs


def compile_plan(puzzle, current_program, g, segmap, plan, sel, counters, deadline):
    idxs = sorted(sel)
    if not idxs:
        return None, None
    from splice import recipes as old_recipes
    graph = old_recipes(puzzle, current_program)
    pb = plan["pb"]

    def add_key(k):
        if k[0] == "S":
            return k[1]
        n = pb.nodes[k]
        a = add_key(n["l"])
        b = add_key(n["r"])
        v = n["v"]
        if k[0] == "F":
            graph[v] = (n["op"], a, b)
        elif v not in graph and v not in puzzle["start"]:
            graph[v] = (n["op"], a, b)
        return v

    for i in idxs:
        add_key(plan["final_keys"][i])
    preferred = list(dict.fromkeys(g.val[nid] for nid in range(g.nstart, g.n)))
    trials = []
    try:
        p = splice_schedule(puzzle, graph, {}, (), preferred=preferred)
        if p:
            trials.append(("schedule", p))
    except Exception:
        pass
    import tail_join
    if not any(len(p) < len(current_program) for _, p in trials):
        for w in (12, 64):
            for seed in (0, 1):
                try:
                    p = tail_join.repack(puzzle, graph, preferred, w, seed)
                except Exception:
                    p = None
                if p:
                    trials.append((f"repack{w}s{seed}", p))
    best = None
    for how, p in trials:
        try:
            full_replay(puzzle, p)
        except Exception:
            counters["compile_replay_fail"] += 1
            continue
        if best is None or len(p) < len(best[1]):
            best = (how, p)
    if best is None:
        counters["compile_fail"] += 1
        return None, None
    return best[1], best[0]


def artificial_puzzle():
    return dict(id="artificial", start=[2, 3, 5, 7], goal={76, 88}, limit=100,
                registers=48)


def artificial_program():
    # start regs: 0=2,1=3,2=5,3=7
    return [["*", 3, 2, 4], ["+", 4, 1, 5], ["*", 5, 0, 6],
            ["*", 3, 3, 7], ["-", 7, 2, 8], ["*", 8, 0, 9]]


def selftest():
    pz = artificial_puzzle()
    prog = artificial_program()
    full_replay(pz, prog)
    g = ProgramGraph(pz, prog)
    segs, infos, dead = build_segments(g)
    assert len(segs) == 2 and sorted(len(v) for v in segs.values()) == [3, 3], segs
    deps = g.segment_deps(segs)
    closure = independence_closure(segs, deps)
    groups, npairs, cov = build_groups(segs, closure, max_groups=4)
    assert npairs == 1 and groups and len(groups[0]) == 2
    counters = dict(cpu0=time.process_time(), truncated_suffix=0, truncated_recipe=0,
                    h_requests_ge2=0, m1_size=0, plan_invalid=0, plans=0,
                    cut_gain_total=0, cut_mismatch=0)
    for k in ("h_built_cost0", "h_built_cost1", "h_built_cost2", "h_built_cost3"):
        counters[k] = 0
    plans, gs = group_analyze(g, segs, groups[0], pz["limit"], g.orig_values,
                              deadline=30, counters=counters)
    print("selftest group stats", gs,
          "counters", {k: v for k, v in counters.items() if k != "cpu0"})
    hits = [p for p in plans if p["gain_b"] >= 1]
    assert hits, "no joint plan found for 6->5 example"
    plan = max(hits, key=lambda p: (p["gain_b"], p["pure_joint"]))
    assert plan["gain_b"] >= 1 and plan["pure_joint"], plan
    assert len(plan["sel_b"]) == 2
    assert plan["gain_a"] == 0 and not plan["sel_a"]
    assert 81 in [p["h"] for p in plans], "shared h=81 missing"
    # one-candidate-only accounting: a single segment cannot yield net gain
    sidx = plan["sel_b"][0]
    sel_only, gain_only = select_min_cut([plan["seg_info"][sidx]["m"]],
                                         [plan["N"][sidx]])
    assert gain_only <= 0, (sel_only, gain_only)
    # same shared op set counted once across two segments
    sm, so = [3, 3], [{"a", "b", "c"}, {"a", "b", "c"}]
    sel, gain = select_min_cut(sm, so)
    assert gain == 1 and len(sel) == 2, (sel, gain)
    # arithmetic legality
    pb = PlanBuilder({2, 3}, 30, set())
    bad = []
    for op, a, b in (("-", 2, 3), ("/", 5, 2), ("+", 30, 1), ("*", 15, 3)):
        try:
            pb.add_op(op, pb.skey(a), pb.skey(b), final=False)
            bad.append((op, a, b))
        except ValueError:
            pass
    assert not bad, bad
    # cyclic graph must not schedule
    cyc = {5: ("+", 6, 2), 6: ("+", 5, 3)}
    assert splice_schedule({"start": [2, 3], "goal": {5}, "limit": 99}, cyc, {}, ()) is None
    # Manual positive example from PLAN: only the two given candidates
    # (h=81 via 5*5, 25+2, 27*3; suffixes 81-5 and 81+7) -> select both, net 1.
    pb = PlanBuilder({2, 3, 5, 7}, 100, g.orig_values)
    hk = build_h_steps(81, [("*", 5, 5), ("+", 25, 2), ("*", 27, 3)], pb)
    fk = {}
    Nmm = {}
    for i, (o, expr) in enumerate([(plan["seg_info"][0]["o"], ("-", "H", 5)),
                                   (plan["seg_info"][1]["o"], ("+", "H", 7))]):
        # map seg_info order to manual order by target value
        info_i = [j for j, x in enumerate(plan["seg_info"]) if x["t"] == (76 if i == 0 else 88)][0]
        if i == 0:
            f_expr = ("-", "H", 5)
        else:
            f_expr = ("+", "H", 7)
        key = realize_plan(f_expr, hk, pb, top=True)
        fk[info_i] = key
        Nmm[info_i] = {k for k in keys_of(key, pb) if k[0] == "N"}
    m_manual = [plan["seg_info"][0]["m"], plan["seg_info"][1]["m"]]
    ops_manual = [Nmm[0], Nmm[1]]
    sel_m, gain_m = select_min_cut(m_manual, ops_manual)
    assert gain_m == 1 and len(sel_m) == 2, (sel_m, gain_m)
    plan_m = dict(h=81, cost=3, steps=[("*", 5, 5), ("+", 25, 2), ("*", 27, 3)],
                  pb=pb, seg_info=plan["seg_info"], final_keys=fk, N=Nmm,
                  d={0: 1, 1: 1})
    c = dict(compile_replay_fail=0, compile_fail=0)
    p5, how = compile_plan(pz, prog, g, segs, plan_m, [0, 1], c, 30)
    assert p5 is not None and len(p5) == 5, (how, p5 and len(p5))
    full_replay(pz, p5)
    # Auto search finds h=81 and at least ties the hand-built candidate table
    plan = hits[0]
    assert plan["gain_b"] >= 1
    c = dict(compile_replay_fail=0, compile_fail=0)
    p_auto, how_auto = compile_plan(pz, prog, g, segs, plan, plan["sel_b"], c, 30)
    assert p_auto is not None and len(p_auto) <= 5, (how_auto, p_auto and len(p_auto))
    full_replay(pz, p_auto)
    print("selftest PASS manual 6->5", p5, "auto", len(p_auto), how_auto)
    return dict(passed=True, manual_len=len(p5), auto_len=len(p_auto))


# --------------------------- structural regression -------------------------

def one_step_inverse_values(t, S, limit):
    out = set()
    for a in S:
        for m, op, side in inverse_forms(t, a, limit):
            out.add(m)
    return out


def regression(puzzles, bank):
    cases = [("scored_0992", (3, 18, 21)), ("scored_0993", (39, 41, 51))]
    results = {}
    for key, steps in cases:
        pz = puzzles[key]
        pz["goal"] = set(pz["goal"])
        g = ProgramGraph(pz, bank[key])
        n0 = g.nstart
        hn = n0 + steps[0] - 1
        hval = g.val[hn]
        users = sorted(g.users[hn])
        user_steps = [g.instr[u] + 1 for u in users]
        desc = set()
        stack = [hn]
        while stack:
            x = stack.pop()
            for u in g.users[x]:
                if u not in desc:
                    desc.add(u)
                    stack.append(u)
        marked = desc | {hn}
        S = {g.val[i] for i in range(n0)}
        for nid in range(n0, g.n):
            if nid not in marked:
                S.add(g.val[nid])
        S.discard(hval)
        rev_sets = {}
        for u in users:
            t = g.val[u]
            rev_sets[g.instr[u] + 1] = one_step_inverse_values(t, S, g.limit)
        m1 = gen1_map(S, g.limit, set())
        one_step_constructible = hval in m1
        h_recipe = m1.get(hval)
        finals = []
        for u in users:
            op = g.op[u]
            pa, pb = g.par_order[u]
            va, vb = g.val[pa], g.val[pb]
            ok = False
            if pa == hn or pb == hn:
                other = vb if pa == hn else va
                try:
                    v = OPS[op](hval, other) if pa == hn else OPS[op](other, hval)
                    ok = (v == g.val[u] and 1 <= v <= g.limit and
                          (op not in ("-",) or (hval > other if pa == hn else other > hval)) and
                          (op != "/" or (other != 0 and (hval % other == 0 if pa == hn else other % hval == 0))))
                except Exception:
                    ok = False
            found = hval in rev_sets[g.instr[u] + 1]
            finals.append(dict(user_step=g.instr[u] + 1, op=op, other=other,
                               target=g.val[u], reverse_found=found, final_valid=ok))
        results[key] = dict(
            hidden_step=steps[0], hidden_value=hval, hidden_op=g.op[hn],
            users=user_steps, descendants=len(desc), S_size=len(S),
            reverse_found={str(k): hval in v for k, v in rev_sets.items()},
            one_step_constructible=one_step_constructible,
            hidden_recipe=h_recipe,
            finals=finals,
            passed=bool(one_step_constructible and all(len(v) and hval in v for v in rev_sets.values())
                        and all(f["final_valid"] for f in finals)))
    return results


def cmd_regress(args):
    puzzles = load_puzzles(Path(args.puzzles))
    bank = load_bank(args.parent, puzzles)
    res = regression(puzzles, bank)
    print(json.dumps(res, indent=1, sort_keys=True))
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(res, indent=1, sort_keys=True))
    assert all(r["passed"] for r in res.values())
    return res


# ------------------------------- pilot solve -------------------------------

def blank_counters(cpu0):
    c = dict(cpu0=cpu0, truncated_suffix=0, truncated_recipe=0, h_requests_ge2=0,
             m1_size=0, plan_invalid=0, plans=0, cut_gain_total=0, cut_mismatch=0,
             h_not_built=0, h_built_cost0=0, h_built_cost1=0, h_built_cost2=0,
             h_built_cost3=0)
    return c


def solve_one(key, puzzles, bank, cpu_cap=120.0, max_groups=64, analyze_frac=0.60,
             compile_frac=0.20, max_h=256, first_h3=16):
    pz = puzzles[key]
    pz["goal"] = set(pz["goal"])
    parent = bank[key]
    parent_len = len(parent)
    cpu_start = time.process_time()
    wall_start = time.time()
    ana_limit = cpu_cap * analyze_frac
    comp_limit = cpu_cap * compile_frac
    counters = blank_counters(cpu_start)
    compile_counters = dict(compile_replay_fail=0, compile_fail=0)
    g = ProgramGraph(pz, parent)
    segs, infos, dead = build_segments(g)
    deps = g.segment_deps(segs)
    closure = independence_closure(segs, deps)
    groups, npairs, covered = build_groups(segs, closure, max_groups=max_groups)
    group_rows = []
    cand_A, cand_B = [], []
    truncated_groups = 0
    done_pairs = set()
    from itertools import combinations as _comb
    for gi, grp in enumerate(groups):
        if time.process_time() - cpu_start >= ana_limit:
            truncated_groups = len(groups) - gi
            break
        plans, gs = group_analyze(g, segs, grp, pz["limit"], g.orig_values,
                                  deadline=ana_limit, max_h=max_h, first_h3=first_h3,
                                  counters=counters)
        gs["index"] = gi
        group_rows.append(gs)
        done_pairs.update(_comb(sorted(grp), 2))
        for plan in plans:
            if plan["gain_a"] > 0 and plan["sel_a"]:
                cand_A.append((plan["gain_a"], gi, plan, plan["sel_a"]))
            if plan["gain_b"] > 0 and plan["sel_b"]:
                cand_B.append((plan["gain_b"], gi, plan, plan["sel_b"]))
    analyze_cpu = time.process_time() - cpu_start

    def run_candidates(cands, label):
        padded = []
        for pred, gi, plan, sel in sorted(cands, key=lambda x: (-x[0], x[1], tuple(x[3]))):
            padded.append(dict(pred=pred, gi=gi, plan=plan, sel=sel))
        best_prog, best_len, best_info = parent, parent_len, None
        tried = 0
        comp_cpu_start = time.process_time()
        truncated = 0
        for j, c in enumerate(padded):
            if time.process_time() - comp_cpu_start >= comp_limit:
                truncated = len(padded) - j
                break
            prog, how = compile_plan(pz, parent, g, segs, c["plan"], c["sel"],
                                     compile_counters, comp_limit)
            tried += 1
            if prog is not None and len(prog) < best_len:
                best_len = len(prog)
                best_prog = prog
                best_info = dict(pred=c["pred"], how=how, group_index=c["gi"],
                                 h=c["plan"]["h"], sel=sorted(c["sel"]),
                                 pure_joint=c["plan"]["pure_joint"],
                                 gain_b=c["plan"]["gain_b"], gain_a=c["plan"]["gain_a"])
        return dict(len=best_len, saved=parent_len - best_len, changed=best_len < parent_len,
                    tried=tried, truncated=truncated, best=best_info,
                    program=best_prog if best_len < parent_len else None), best_prog

    resA, progA = run_candidates(cand_A, "A")
    resB, progB = run_candidates(cand_B, "B")
    # B keeps A's best result if it is shorter
    if resA["changed"] and resA["len"] < resB["len"]:
        resB["len"] = resA["len"]
        resB["saved"] = parent_len - resA["len"]
        resB["changed"] = True
        resB["best"] = dict(resA["best"], inherited_from="A")
        progB = progA
    pure_joint_hit = bool(resB["changed"] and resB["best"] and resB["best"].get("pure_joint")
                          and resB["len"] < (resA["len"] if resA["changed"] else parent_len))
    compile_cpu = time.process_time() - cpu_start - analyze_cpu
    cpu_total = time.process_time() - cpu_start
    wall_total = time.time() - wall_start
    termination = "completed"
    if truncated_groups:
        termination = "analyze_budget"
    elif resA["truncated"] or resB["truncated"]:
        termination = "compile_budget"
    res = dict(
        id=key, parent_len=parent_len, segs=len(segs), dead_nodes=len(dead),
        len_ge3=sum(1 for v in segs.values() if len(v) >= 3),
        pairs_independent=npairs, pairs_covered_built=covered,
        pairs_covered_done=len(done_pairs),
        groups_total=len(groups),
        groups_done=len(group_rows), groups_truncated=truncated_groups,
        group_rows=group_rows, counters={k: v for k, v in counters.items() if k != "cpu0"},
        compile_counters=compile_counters,
        candidates_A=len(cand_A), candidates_B=len(cand_B),
        A={k: v for k, v in resA.items() if k != "program"},
        B={k: v for k, v in resB.items() if k != "program"},
        pure_joint_hit=pure_joint_hit,
        pure_arithmetic=True, r55_increment=0,
        peak_parent=peak_live(parent),
        peak_A=peak_live(progA) if resA["changed"] else peak_live(parent),
        peak_B=peak_live(progB) if resB["changed"] else peak_live(parent),
        cpu_analyze_s=round(analyze_cpu, 3), cpu_compile_s=round(compile_cpu, 3),
        cpu_total_s=round(cpu_total, 3), wall_s=round(wall_total, 3),
        cpu_user_sys="process_time (user+sys)",
        termination=termination,
    )
    if resB["changed"]:
        res["B_program"] = progB
        res["B_program_sha"] = __import__("hashlib").sha256(
            json.dumps(progB, separators=(",", ":")).encode()).hexdigest()
    if resA["changed"]:
        res["A_program"] = progA
    return res


def cmd_solve_one(args):
    puzzles = load_puzzles(Path(args.puzzles))
    bank = load_bank(args.parent, puzzles)
    key = args.id
    if key not in bank:
        raise SystemExit(f"missing {key}")
    res = solve_one(key, puzzles, bank, cpu_cap=args.cpu_cap,
                    max_groups=args.max_groups, max_h=args.max_h, first_h3=args.first_h3)
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / f"{key}.json").write_text(json.dumps(res, indent=1))
    print(key, "A", res["A"]["len"], "B", res["B"]["len"], "groups",
          res["groups_done"], "/", res["groups_total"], "cpu", res["cpu_total_s"],
          "term", res["termination"])


def cmd_pilot(args):
    ids = args.ids.split(",") if args.ids else [
        "scored_0992", "scored_0058", "scored_0774", "scored_0255",
        "scored_0993", "scored_0865", "scored_0952", "scored_0876",
        "scored_0610", "scored_0312", "scored_0445", "scored_0450",
        "scored_0982", "scored_0069", "scored_0331", "scored_0015",
    ]
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    import concurrent.futures
    import subprocess
    script = str(Path(__file__).resolve())
    base = [sys.executable, script, "solve-one", "--parent", str(Path(args.parent).resolve()),
            "--puzzles", str(Path(args.puzzles).resolve()), "--out", str(outdir.resolve()),
            "--cpu-cap", str(args.cpu_cap), "--max-groups", str(args.max_groups)]
    results = {}

    def launch(key):
        p = subprocess.run(base + ["--id", key], cwd=str(ROOT), capture_output=True,
                           text=True, timeout=args.wall_timeout)
        return key, p.returncode, p.stdout[-500:], p.stderr[-800:]

    wall0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as ex:
        futs = {ex.submit(launch, k): k for k in ids}
        for fut in concurrent.futures.as_completed(futs):
            key = futs[fut]
            try:
                k, rc, out, err = fut.result()
                print(out.strip() or f"{k} rc={rc} stderr={err}", flush=True)
                if rc != 0:
                    print("ERR", k, rc, err, flush=True)
            except Exception as exc:
                print("EXC", key, exc, flush=True)
    for key in ids:
        fp = outdir / f"{key}.json"
        if fp.exists():
            results[key] = json.loads(fp.read_text())
    summary = dict(ids=ids, parent=str(args.parent), puzzles=str(args.puzzles),
                   cpu_cap=args.cpu_cap, jobs=args.jobs,
                   wall_s=round(time.time() - wall0, 3),
                   sum_cpu_s=round(sum(r["cpu_total_s"] for r in results.values()), 3),
                   A_changed=sum(1 for r in results.values() if r["A"]["changed"]),
                   B_changed=sum(1 for r in results.values() if r["B"]["changed"]),
                   pure_joint_hits=sum(1 for r in results.values() if r.get("pure_joint_hit")),
                   total_saved=max(0, sum(r["parent_len"] - r["B"]["len"] for r in results.values())),
                   per={k: dict(parent=r["parent_len"], A=r["A"]["len"], B=r["B"]["len"],
                                total_plans=r["counters"]["plans"],
                                h_requests=r["counters"]["h_requests_ge2"],
                                groups=f"{r['groups_done']}/{r['groups_total']}",
                                cpu=r["cpu_total_s"], term=r["termination"],
                                pure_joint=r["pure_joint_hit"])
                        for k, r in results.items()})
    (outdir / "summary.json").write_text(json.dumps(summary, indent=1))
    print("SUMMARY", json.dumps({k: v for k, v in summary.items() if k != "per"}))
    return summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    ps = sub.add_parser("stats")
    ps.add_argument("--parent", default="submissions/local-verified-124160/candidate.csv")
    ps.add_argument("--puzzles", default="data/puzzles.csv")
    ps.add_argument("--out")
    sub.add_parser("selftest")
    pr = sub.add_parser("regress")
    pr.add_argument("--parent", default="submissions/local-verified-124160/candidate.csv")
    pr.add_argument("--puzzles", default="data/puzzles.csv")
    pr.add_argument("--out")
    so = sub.add_parser("solve-one")
    so.add_argument("--id", required=True)
    so.add_argument("--parent", default="submissions/local-verified-124160/candidate.csv")
    so.add_argument("--puzzles", default="data/puzzles.csv")
    so.add_argument("--out", default="data/wb_shared_r56")
    so.add_argument("--cpu-cap", type=float, default=120.0)
    so.add_argument("--max-groups", type=int, default=64)
    so.add_argument("--max-h", type=int, default=256)
    so.add_argument("--first-h3", type=int, default=16)
    pp = sub.add_parser("pilot")
    pp.add_argument("--ids")
    pp.add_argument("--parent", default="submissions/local-verified-124160/candidate.csv")
    pp.add_argument("--puzzles", default="data/puzzles.csv")
    pp.add_argument("--out", default="data/wb_shared_r56")
    pp.add_argument("--cpu-cap", type=float, default=120.0)
    pp.add_argument("--jobs", type=int, default=8)
    pp.add_argument("--max-groups", type=int, default=64)
    pp.add_argument("--wall-timeout", type=float, default=300.0)
    args = ap.parse_args()
    if args.cmd == "stats":
        cmd_stats(args)
    elif args.cmd == "selftest":
        selftest()
    elif args.cmd == "regress":
        cmd_regress(args)
    elif args.cmd == "solve-one":
        cmd_solve_one(args)
    elif args.cmd == "pilot":
        cmd_pilot(args)
