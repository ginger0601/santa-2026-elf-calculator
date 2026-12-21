"""Rotate a temporarily missing target to rewrite shared chains (R54 plan).

Implements the R54 experiments requested by Codex in issue #1:
  * static target-pair dependency audit (0992 / 0993 acceptance table);
  * subproblem construction (drop one target, prune dead instructions);
  * optimization of the reduced-target program with the fleongg engine
    (Apache-2.0, local copy under data/engines/fleongg, version 2);
  * true restoration cost: original recipe closure and bounded inverse search;
  * goal rotation (cut another target, rebuild the missing target, re-optimise);
  * A/B/C controlled comparison on the fixed 24-puzzle panel.

Only local files are read/written.  Nothing here talks to Kaggle.
"""

import argparse
import csv
import json
import os
import random
import shutil
import subprocess
import sys
import time
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from frontier import load_puzzles, read_bank, replay as full_replay  # noqa: E402

OPS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b,
       "/": lambda a, b: a // b}


def replay(puzzle, program):
    return full_replay(puzzle, program)


def sub_puzzle(puzzle, goals):
    p = dict(puzzle)
    p["goal"] = set(goals)
    return p


def node_analysis(puzzle, program):
    """Per-instruction target-use bitmasks.  Returns (nodes, masks, targets).
    nodes[k] = (value, (a_node, b_node)); start nodes come first.
    """
    targets = sorted(puzzle["goal"])
    tidx = {t: i for i, t in enumerate(targets)}
    reg = [None] * 48
    nodes = []
    for r, v in enumerate(puzzle["start"]):
        reg[r] = len(nodes)
        nodes.append((v, ()))
    prod = defaultdict(list)
    for op, i, j, d in program:
        a = nodes[reg[i]][0]
        b = nodes[reg[j]][0]
        val = OPS[op](a, b)
        n = len(nodes)
        nodes.append((val, (reg[i], reg[j])))
        reg[d] = n
        prod[val].append(n)
    masks = [0] * len(nodes)
    for t in targets:
        if t in puzzle["start"]:
            continue
        seeds = prod.get(t, [])
        bit = 1 << tidx[t]
        stack = list(seeds)
        seen = set()
        while stack:
            n = stack.pop()
            if n in seen:
                continue
            seen.add(n)
            masks[n] |= bit
            stack.extend(nodes[n][1])
    return nodes, masks, targets


def pair_stats(puzzle, program):
    """All unordered target pairs with a>=b (exclusive steps for A/B and shared)."""
    nodes, masks, targets = node_analysis(puzzle, program)
    nstart = len(puzzle["start"])
    # map mask -> instruction count (ignore start nodes)
    cnt = Counter(masks[n] for n in range(nstart, len(nodes)))
    bits = {t: 1 << i for i, t in enumerate(targets)}
    out = []
    for A, B in combinations(targets, 2):
        ba, bb = bits[A], bits[B]
        one_a, one_b = cnt.get(ba, 0), cnt.get(bb, 0)
        shared = cnt.get(ba | bb, 0)
        if one_a >= one_b:
            ta, tb, a, b = A, B, one_a, one_b
        else:
            ta, tb, a, b = B, A, one_b, one_a
        if a == b and ta > tb:  # a==b: make A the numerically smaller target
            ta, tb = tb, ta
        out.append(dict(A=ta, B=tb, a=a, b=b, s=shared, a_val=A, b_val=B))
    return out


def eligible_pairs(puzzle, program):
    pairs = [p for p in pair_stats(puzzle, program)
             if p["s"] >= 1 and p["b"] >= 2 and p["a"] + p["s"] >= 8]
    pairs.sort(key=lambda p: (-(p["a"] + p["b"] + p["s"]), -(p["a"] + p["s"]),
                              -p["s"], -p["a"], -p["b"], -p["A"], -p["B"]))
    return pairs


def graph_of(puzzle, program):
    reg = list(puzzle["start"]) + [None] * (48 - len(puzzle["start"]))
    graph = {}
    order = []
    for op, i, j, d in program:
        a, b = reg[i], reg[j]
        val = OPS[op](a, b)
        reg[d] = val
        if val not in puzzle["start"] and val not in graph:
            graph[val] = (op, a, b)
            order.append(val)
    return graph, order


def values_of(puzzle, program):
    vals = set(puzzle["start"])
    replay(puzzle, program)
    reg = list(puzzle["start"]) + [None] * (48 - len(puzzle["start"]))
    for op, i, j, d in program:
        val = OPS[op](reg[i], reg[j])
        reg[d] = val
        vals.add(val)
    return vals


def schedule_graph(puzzle, graph, preferred=(), limit_regs=48):
    """Topological order guided by preferred value order, then liveness allocation."""
    start = set(puzzle["start"])
    goals = puzzle["goal"]
    needed = set()

    def collect(v):
        if v in start or v in needed:
            return True
        if v not in graph:
            return False
        needed.add(v)
        _, a, b = graph[v]
        return collect(a) and collect(b)

    for g in goals:
        if not collect(g):
            return None
    order = []
    done = set(start)

    visiting = set()

    def visit(v):
        if v in done or v in visiting:
            return
        if v not in needed:
            return
        visiting.add(v)
        _, a, b = graph[v]
        visit(a)
        visit(b)
        visiting.discard(v)
        if v not in done:
            done.add(v)
            order.append(v)

    for v in preferred:
        visit(v)
    for g in sorted(goals):
        visit(g)
    for v in sorted(needed):
        visit(v)

    users = Counter()
    for v in order:
        _, a, b = graph[v]
        users[a] += 1
        users[b] += 1
    slots = {}
    used_start = set()
    for idx, sv in enumerate(puzzle["start"]):
        if users[sv] > 0:
            slots[sv] = idx
            used_start.add(idx)
    free = set(range(limit_regs)) - used_start
    program = []
    for v in order:
        op, a, b = graph[v]
        i, j = slots[a], slots[b]
        for x in (a, b):
            users[x] -= 1
            if users[x] == 0 and x not in start:
                free.add(slots.pop(x))
            elif users[x] == 0 and x in start and x not in graph:
                # a start value that is no longer needed after its last use
                if x in slots:
                    free.add(slots.pop(x))
        if not free:
            return None
        dest = min(free)
        free.remove(dest)
        program.append([op, i, j, dest])
        if users[v] > 0:
            slots[v] = dest
        else:
            free.add(dest)
    return program


def triples_edges(values, limit):
    vals = sorted(values)
    out = []
    n = len(vals)
    for i in range(n):
        a = vals[i]
        for j in range(i, n):
            b = vals[j]
            cands = ((a + b, "+", a, b), (a * b, "*", a, b))
            for c, op, x, y in cands:
                if 0 < c <= limit:
                    out.append((c, op, x, y))
            if a > b:
                out.append((a - b, "-", a, b))
            elif b > a:
                out.append((b - a, "-", b, a))
            if b and a % b == 0 and a != b:
                out.append((a // b, "/", a, b))
            if a and b % a == 0 and a != b:
                out.append((b // a, "/", b, a))
    return out


def reconstruct_from_values(puzzle, allowed, preferred=()):
    """Build a legal program from an allowed value set (engine V output)."""
    start = set(puzzle["start"])
    allowed = set(allowed) | start
    limit = puzzle["limit"]
    edges = triples_edges(allowed, limit)
    pref_idx = {v: i for i, v in enumerate(preferred)}
    edges.sort(key=lambda e: pref_idx.get(e[0], 10 ** 9))
    ready = set(start)
    graph = {}
    remaining = [e for e in edges if e[0] not in start]
    changed = True
    while changed and not (puzzle["goal"] <= ready):
        changed = False
        rest = []
        for c, op, a, b in remaining:
            if c in graph or c in ready:
                continue
            if a in ready and b in ready:
                graph[c] = (op, a, b)
                ready.add(c)
                changed = True
            else:
                rest.append((c, op, a, b))
        remaining = rest
    if not puzzle["goal"] <= ready:
        return None
    # prune to goal ancestors
    needed = set()
    stack = list(puzzle["goal"])
    while stack:
        v = stack.pop()
        if v in start or v in needed:
            continue
        if v not in graph:
            return None
        needed.add(v)
        stack.extend(graph[v][1:])
    graph = {v: graph[v] for v in needed}
    for pref in (preferred, sorted(needed), sorted(needed, reverse=True)):
        prog = schedule_graph(puzzle, graph, pref)
        if prog is not None:
            try:
                replay(puzzle, prog)
                return prog
            except ValueError:
                pass
    return None


def prune_for_missing(puzzle, program, removed):
    """Delete instructions that serve only the removed target."""
    nodes, masks, targets = node_analysis(puzzle, program)
    bit = 1 << targets.index(removed)
    kept = [list(ins) for k, ins in enumerate(program)
            if masks[len(puzzle["start"]) + k] != bit]
    sub = sub_puzzle(puzzle, set(targets) - {removed})
    replay(sub, kept)
    return kept, sub


# ---------------------------------------------------------------- engine
def run_engine(puzzle_id, full_puzzles_csv, sub, start_program, seconds, seed,
               workdir, best_csv, engine=None):
    workdir = Path(workdir)
    workdir.mkdir(parents=True, exist_ok=False)
    engine = Path(engine or ROOT / "data/engines/gc.exe")
    cfg = ROOT / "data/engines/fleongg/engine/anneal.cfg"
    # write a puzzles csv containing all rows with the modified targets row
    subpz = workdir / "puzzles.csv"
    with open(full_puzzles_csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(subpz, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "starting_values", "targets",
                                          "value_limit", "registers"])
        w.writeheader()
        for r in rows:
            if r["id"] == puzzle_id:
                r = dict(r)
                r["targets"] = json.dumps(sorted(sub["goal"]))
            w.writerow(r)
    jobs = workdir / "jobs.txt"
    with open(jobs, "w", encoding="utf-8") as f:
        f.write(f"J {puzzle_id} {seconds} {seed} {len(start_program)}\n")
        for op, i, j, d in start_program:
            f.write(f"{op} {i} {j} {d}\n")
    raw = workdir / "results.txt"
    cmd = [str(engine), "--puzzles", str(subpz), "--best", str(best_csv),
           "--jobs", str(jobs), "--threads", "1", "--secs", str(seconds),
           "--cyc", str(seconds), "--rb", "0.5", "--cfg", str(cfg),
           "--repair", "0", "--out", str(raw)]
    t0 = time.time()
    timed_out = False
    with open(workdir / "engine.log", "w", encoding="utf-8") as log:
        proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
        try:
            proc.wait(timeout=max(seconds * 3.0, seconds + 45.0))
        except subprocess.TimeoutExpired:
            timed_out = True
            proc.kill()
            proc.wait(timeout=10)
    wall = time.time() - t0
    (workdir / "timed_out.txt").write_text(str(timed_out), encoding="utf-8")
    results = parse_engine_results(raw, sub)
    return results, wall


def parse_engine_results(raw, sub):
    results = []
    raw = Path(raw)
    lines = raw.read_text(encoding="utf-8", errors="replace").splitlines() if raw.exists() else []
    i = 0
    while i < len(lines):
        parts = lines[i].split()
        if not parts:
            i += 1
            continue
        if parts[0] == "R":
            key, sl, n = parts[1], int(parts[2]), int(parts[3])
            prog = []
            for k in range(1, n + 1):
                xs = lines[i + k].split()
                prog.append([xs[0], int(xs[1]), int(xs[2]), int(xs[3])])
            i += n + 1
            try:
                replay(sub, prog)
                results.append(("R", prog))
            except ValueError:
                results.append(("R_INVALID", prog))
        elif parts[0] == "V":
            key, n = parts[1], int(parts[2])
            vals = [int(x) for x in parts[3:3 + n]]
            i += 1
            prog = reconstruct_from_values(sub, vals)
            if prog is not None:
                results.append(("V", prog))
        else:
            i += 1
    return results




def kahn_order(base_order, graph, extra_values):
    """Topological order: base_order first, extra values as early as deps allow."""
    import heapq
    base_set = set(base_order)
    extra = set(extra_values)
    nodes = [v for v in base_order if v in graph or v in extra]
    for v in sorted(extra):
        if v not in nodes:
            nodes.append(v)
    nodeset = set(nodes)
    base_pos = {v: i for i, v in enumerate(base_order)}
    deps = {v: [d for d in graph[v][1:] if d in nodeset] for v in nodes}
    users = defaultdict(list)
    indeg = {}
    for v, ds in deps.items():
        indeg[v] = len(ds)
        for d in ds:
            users[d].append(v)
    heap = []
    key = {}
    tie = 0
    for v in nodes:
        if indeg[v] == 0:
            key[v] = float(base_pos.get(v, -1)) if v in base_set else -0.5
            heapq.heappush(heap, (key[v], v not in base_set, tie, v))
            tie += 1
    out = []
    while heap:
        k, is_extra, _, v = heapq.heappop(heap)
        out.append(v)
        for u in users[v]:
            indeg[u] -= 1
            if indeg[u] == 0:
                if u in base_set:
                    key[u] = float(base_pos[u])
                else:
                    key[u] = max(key[d] for d in deps[u]) + 0.01
                heapq.heappush(heap, (key[u], u not in base_set, tie, u))
                tie += 1
    return out if len(out) == len(nodes) else list(base_order) + sorted(extra)


# ------------------------------------------------------- restoration
def old_recipe_restore(full, parent_graph, parent_order, Q, x, Q_order=None):
    """Rebuild missing target x following the parent recipe until Q values."""
    sub = sub_puzzle(full, full["goal"] - {x})
    vals_q = values_of(sub, Q)
    missing = set()
    stack = [x]
    while stack:
        v = stack.pop()
        if v in vals_q or v in missing:
            continue
        rec = parent_graph.get(v)
        if rec is None:
            return dict(program=None, length=None, status="no_recipe", missing=None)
        missing.add(v)
        stack.extend(rec[1:])
    qgraph, qorder = graph_of(sub, Q)
    for v in missing:
        if v in qgraph and qgraph[v] != parent_graph[v]:
            pass
        qgraph[v] = parent_graph[v]
    orders = []
    orders.append(kahn_order(qorder, qgraph, missing))
    orders.append([v for v in parent_order if v in qgraph] + list(qorder))
    orders.append(list(qorder) + [v for v in parent_order if v in missing])
    orders.append(sorted(qgraph))
    seen_orders = set()
    for order in orders:
        t = tuple(order)
        if t in seen_orders:
            continue
        seen_orders.add(t)
        prog = schedule_graph(full, qgraph, order)
        if prog is not None:
            try:
                replay(full, prog)
                return dict(program=prog, status="ok", missing=len(missing),
                            missing_values=sorted(missing), length=len(prog))
            except ValueError:
                pass
    return dict(program=None, length=None, status="schedule_failed",
                missing=len(missing))


def _reverse_candidates(x, a, limit):
    out = set()
    b = x - a
    if 0 < b <= limit:
        out.add(("+", a, b))
    if 0 < a - x <= limit:
        out.add(("-", a, a - x))
    b = x + a
    if 0 < b <= limit:
        out.add(("-", b, a))
    if a and x % a == 0:
        b = x // a
        if 0 < b <= limit:
            out.add(("*", a, b))
    if a % x == 0:
        b = a // x
        if 0 < b <= limit:
            out.add(("/", a, b))
    b = x * a
    if 0 < b <= limit:
        out.add(("/", b, a))
    return out


def new_recipe_restore(full, Q, x, budget_steps, limit_h1=True):
    """Find new recipes for x from Q values; one intermediate value allowed."""
    sub = sub_puzzle(full, full["goal"] - {x})
    vals = values_of(sub, Q)
    limit = full["limit"]
    qgraph, qorder = graph_of(sub, Q)
    # one-step table over Q values
    h1 = {}
    vals_sorted = sorted(vals)
    for i, a in enumerate(vals_sorted):
        for b in vals_sorted[i:]:
            for c, op, aa, bb in ((a + b, "+", a, b), (a * b, "*", a, b)):
                if 0 < c <= limit and c not in vals and c not in h1:
                    h1[c] = (op, aa, bb)
            if a != b:
                hi, lo = max(a, b), min(a, b)
                c = hi - lo
                if 0 < c <= limit and c not in vals and c not in h1:
                    h1[c] = ("-", hi, lo)
                if lo and hi % lo == 0:
                    c = hi // lo
                    if 0 < c <= limit and c not in vals and c not in h1:
                        h1[c] = ("/", hi, lo)
    best = None
    if x in vals:
        for order in (qorder, sorted(qgraph)):
            prog = schedule_graph(full, qgraph, order)
            if prog is not None:
                try:
                    replay(full, prog)
                    return dict(program=prog, added=0, length=len(prog), helper=None)
                except ValueError:
                    pass
    if x in h1:
        hop, ha, hb = h1[x]
        graph = dict(qgraph)
        graph[x] = (hop, ha, hb)
        order = kahn_order(qorder, graph, [x])
        prog = schedule_graph(full, graph, order)
        if prog is not None:
            try:
                replay(full, prog)
                best = dict(program=prog, added=1, length=len(prog), helper=None)
            except ValueError:
                best = None
    # direct one-step or via one helper
    for a in vals_sorted:
        if a == x:
            continue
        for op, u, v in _reverse_candidates(x, a, limit):
            # verify result
            try:
                if OPS[op](u, v) != x:
                    continue
            except ZeroDivisionError:
                continue
            # operand b
            b = v if u == a else u
            if b == x:
                continue
            if b in vals:
                graph = dict(qgraph)
                graph[x] = (op, u, v)
                added = 1
            elif b in h1:
                if not limit_h1:
                    continue
                graph = dict(qgraph)
                hop, ha, hb = h1[b]
                graph[b] = (hop, ha, hb)
                graph[x] = (op, u, v)
                added = 2
            else:
                continue
            if added > budget_steps:
                continue
            if best is not None and added >= best["added"]:
                continue
            extra = [x] if added == 1 else [b, x]
            prog = None
            for order in (kahn_order(qorder, graph, extra),
                          list(qorder) + extra, sorted(graph)):
                prog = schedule_graph(full, graph, order)
                if prog is not None:
                    break
            if prog is None:
                continue
            try:
                replay(full, prog)
            except ValueError:
                continue
            if len(prog) <= len(Q) + added + 2:
                if best is None or (added, len(prog)) < (best["added"], best["length"]):
                    best = dict(program=prog, added=added, length=len(prog),
                                helper=b if added == 2 else None)
    return best


def try_restore(full, parent_graph, parent_order, Q, x):
    """Both restoration families, with explicit failure statuses."""
    res = []
    old = old_recipe_restore(full, parent_graph, parent_order, Q, x)
    res.append(("old_recipe", old))
    new = new_recipe_restore(full, Q, x, budget_steps=8)
    if new is None:
        res.append(("new_recipe", dict(program=None, length=None,
                                       status="no_formula_le2")))
    else:
        res.append(("new_recipe", new))
    return res


# ------------------------------------------------------- rotation helpers
def cut_target(sub, Q, keep_goal, removed):
    """Remove instructions serving only `removed` from Q (which covers keep_goal+{removed})."""
    nodes, masks, targets = node_analysis(sub, Q)
    idx = targets.index(removed)
    bit = 1 << idx
    kept = [list(ins) for k, ins in enumerate(Q)
            if masks[len(sub["start"]) + k] != bit]
    ns = sub_puzzle(sub, keep_goal)
    replay(ns, kept)
    return kept, ns


def rebuild_missing(parent_graph, parent_order, R, sub_keep, x, out_goals, out_sub):
    """Rebuild x on top of R (covers sub_keep) using parent chain; return program
    covering out_goals = sub_keep | {x} under out_sub."""
    vals_r = values_of(sub_keep, R)
    missing = set()
    stack = [x]
    while stack:
        v = stack.pop()
        if v in vals_r or v in missing:
            continue
        rec = parent_graph.get(v)
        if rec is None:
            return None
        missing.add(v)
        stack.extend(rec[1:])
    rgraph, rorder = graph_of(sub_keep, R)
    for v in missing:
        rgraph[v] = parent_graph[v]
    pref = list(rorder) + [v for v in parent_order if v in missing]
    # out_sub has goals out_goals but same start/limit
    for order in (pref, sorted(missing)):
        prog = schedule_graph(out_sub, rgraph, order)
        if prog is not None:
            try:
                replay(out_sub, prog)
                return dict(program=prog, missing=len(missing), length=len(prog))
            except ValueError:
                pass
    return None


def choose_transfer_targets(sub, Q, missing_target, parent_graph, top=2):
    """Rank y != missing_target by exclusive Q steps and kinship with x ancestors."""
    nodes, masks, targets = node_analysis(sub, Q)
    nstart = len(sub["start"])
    cnt = Counter(masks[n] for n in range(nstart, len(nodes)))
    xval = missing_target
    xanc = set()
    stack = [xval]
    while stack:
        v = stack.pop()
        if v in xanc or v not in parent_graph:
            continue
        xanc.add(v)
        stack.extend(parent_graph[v][1:])
    scored = []
    for i, y in enumerate(targets):
        if y == missing_target:
            continue
        exc = cnt.get(1 << i, 0)
        shared = sum(c for m, c in cnt.items() if (m >> i) & 1 and m != (1 << i))
        scored.append((exc, shared, y))
    scored.sort(reverse=True)
    picks = [y for _, _, y in scored[:top]]
    # one structurally different target: least shared steps
    if scored:
        diff = min(scored, key=lambda t: (t[1], -t[0]))
        if diff[2] not in picks:
            picks.append(diff[2])
    for _, _, y in scored:
        if y not in picks:
            picks.append(y)
    return picks


# ------------------------------------------------------- experiment drivers
def trace_two(puzzles, bank, args):
    """Pilot trajectory on 0992 / 0993: both directions, up to 4 rotations each."""
    from frontier import peak_live
    out = {"puzzles": {}, "budget_seconds_per_slice": args.seconds}
    parent_csv = args.base
    for key in ["scored_0992", "scored_0993"]:
        p = puzzles[key]
        prog = bank[key]
        pg, po = graph_of(p, prog)
        target = {"scored_0992": (10, 9), "scored_0993": (18, 20)}[key]
        tbl = [pp for pp in pair_stats(p, prog)
               if {pp["A"], pp["B"]} == {sorted(p["goal"])[target[0] - 1],
                                        sorted(p["goal"])[target[1] - 1]}]
        entry = dict(length=len(prog), peak=peak_live(prog),
                     table_row=tbl[0] if tbl else None, directions={})
        for label, rem in (("remove_B", sorted(p["goal"])[target[1] - 1]),
                           ("remove_A", sorted(p["goal"])[target[0] - 1])):
            Q, sub = prune_for_missing(p, prog, rem)
            cur_rem, cur_Q, cur_sub = rem, Q, sub
            seq = [rem]
            steps = []
            best_full = prog
            t0 = time.time()
            for depth in range(5):  # initial + at most 4 transfers
                wd = Path(args.out) / key / label / f"d{depth}"
                res, wall = run_engine(key, args.puzzles, cur_sub, cur_Q,
                                       args.seconds, args.seed + depth * 1009,
                                       wd, parent_csv)
                timed_out = (wd / "timed_out.txt").read_text() == "True"
                best_sub = cur_Q
                eres = []
                for tag, cand in res:
                    try:
                        replay(cur_sub, cand)
                    except ValueError:
                        continue
                    eres.append([tag, len(cand)])
                    if len(cand) < len(best_sub):
                        best_sub = cand
                rest_all = try_restore(p, pg, po, best_sub, cur_rem)
                rest_rec = [dict(method=m, status=r.get("status", "ok"),
                                 length=r.get("length"),
                                 missing=r.get("missing"), added=r.get("added"),
                                 missing_values=r.get("missing_values") if m == "old_recipe" else None,
                                 helper=r.get("helper"))
                            for m, r in rest_all]
                for m, r in rest_all:
                    if r.get("program") is not None and len(r["program"]) < len(best_full):
                        best_full = r["program"]
                step = dict(depth=depth, missing_target=cur_rem,
                            sub_before=len(cur_Q), engine_results=eres,
                            sub_best=len(best_sub), engine_wall=round(wall, 2),
                            timed_out=timed_out, restores=rest_rec,
                            sub_peak=peak_live(best_sub))
                # rotation to next missing target
                if depth < 4:
                    nxt = None
                    for y in choose_transfer_targets(cur_sub, best_sub, cur_rem, pg, top=2):
                        if y in seq:
                            continue
                        keep_goal = p["goal"] - {cur_rem, y}
                        R, sub_xy = cut_target(cur_sub, best_sub, keep_goal, y)
                        out_sub_y = sub_puzzle(p, p["goal"] - {y})
                        reb = rebuild_missing(pg, po, R, sub_xy, cur_rem,
                                              p["goal"] - {y}, out_sub_y)
                        if reb is None:
                            step.setdefault("failed_transfers", []).append(dict(to=y, reason="rebuild_failed"))
                            continue
                        seq.append(y)
                        step["rotation"] = dict(to_missing=y, cut_len=len(R),
                                                rebuilt_len=reb["length"],
                                                rebuilt_missing_anc=reb["missing"])
                        nxt = (y, reb["program"], out_sub_y)
                        break
                    if nxt is None:
                        steps.append(step)
                        break
                    cur_rem, cur_Q, cur_sub = nxt
                steps.append(step)
            rec = dict(initial_removed=rem, initial_pruned=len(Q),
                       missing_sequence=seq, steps=steps,
                       wall=round(time.time() - t0, 2),
                       full_best=len(best_full))
            if len(best_full) < len(prog):
                cand_path = Path(args.out) / key / label / "full_candidate.json"
                cand_path.parent.mkdir(parents=True, exist_ok=True)
                cand_path.write_text(json.dumps(best_full), encoding="utf-8")
                rec["full_path"] = str(cand_path)
                replay(p, best_full)
            entry["directions"][label] = rec
        out["puzzles"][key] = entry
        print(key, "len", len(prog), "full_best", {k: v["full_best"] for k, v in entry["directions"].items()}, flush=True)
    (Path(args.out) / "trace.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    return out


PANEL = [
    # hint shorter, peak 48
    "scored_0992", "scored_0508", "scored_0117", "scored_0257", "scored_0494", "scored_0204",
    # hint shorter, peak <48
    "scored_0993", "scored_0251", "scored_0876", "scored_0438", "scored_0698", "scored_0373",
    # no hint, peak 48
    "scored_0120", "scored_0476", "scored_0264", "scored_0235", "scored_0405", "scored_0075",
    # no hint, peak <48
    "scored_0069", "scored_0254", "scored_0864", "scored_0899", "scored_0369", "scored_0088",
]


def pick_pair(p, prog):
    pairs = eligible_pairs(p, prog)
    if not pairs:
        return None
    return pairs[0]


def opt_full_control(key, p, prog, args, seed, outdir):
    """Group A: optimise full target set for the whole time budget."""
    wd = outdir / f"{key}_s{seed}_A"
    secs = max(0.5, args.engine_secs - 4.0)
    res, wall = run_engine(key, args.puzzles, p, prog, secs, seed, wd, args.base)
    best = prog
    cands = []
    for tag, cand in res:
        try:
            replay(p, cand)
        except ValueError:
            continue
        cands.append((tag, len(cand)))
        if len(cand) < len(best):
            best = cand
    return dict(best=len(best), wall=round(wall, 2), results=cands, program=best)


def group_b_or_c(key, p, prog, args, seed, outdir, rotate=False):
    pair = pick_pair(p, prog)
    if pair is None:
        return dict(best=len(prog), pair=None, skipped=True, wall=0.0)
    pg, po = graph_of(p, prog)
    # two directions: remove B, remove A; split budget equally
    dirs = [(pair["B"], "remove_B"), (pair["A"], "remove_A")]
    per_dir = args.engine_secs / 2.0
    result = dict(pair=pair, dirs={}, best=len(prog), wall=0.0)
    best_full = prog

    for rem, label in dirs:
        if rotate:
            steps = 4
            slice_secs = max(0.5, (per_dir - 2.0) / (steps + 1) - 2.0)
        else:
            steps = 0
            slice_secs = max(0.5, per_dir - 2.0)
        Q, sub = prune_for_missing(p, prog, rem)
        cur_rem, cur_Q, cur_sub = rem, Q, sub
        seq = [rem]
        t0 = time.time()
        rec = dict(initial_pruned=len(Q), rotations=[], restores=[],
                   restore_failures=[])
        for depth in range(steps + 1):
            wd = outdir / f"{key}_s{seed}_{'C' if rotate else 'B'}_{label}_d{depth}"
            res, wall = run_engine(key, args.puzzles, cur_sub, cur_Q, slice_secs,
                                   seed + depth * 1009, wd, args.base)
            best_sub = cur_Q
            for tag, cand in res:
                try:
                    replay(cur_sub, cand)
                except ValueError:
                    continue
                if len(cand) < len(best_sub):
                    best_sub = cand
            rest = try_restore(p, pg, po, best_sub, cur_rem)
            for m, r in rest:
                if r.get("program") is None:
                    rec["restore_failures"].append(dict(depth=depth, missing_target=cur_rem,
                                                        method=m, status=r.get("status")))
                    continue
                rec["restores"].append(dict(depth=depth, missing_target=cur_rem, method=m,
                                            length=r["length"], added=r.get("added"),
                                            missing_anc=r.get("missing")))
                if r["length"] < len(best_full):
                    best_full = r["program"]
            if not rotate:
                break
            # rotate: pick y, cut best_sub to T-{cur_rem,y}, rebuild cur_rem, reopt missing y
            nxt = None
            for y in choose_transfer_targets(cur_sub, best_sub, cur_rem, pg, top=2):
                if y in seq:
                    continue
                keep_goal = p["goal"] - {cur_rem, y}
                R, sub_xy = cut_target(cur_sub, best_sub, keep_goal, y)
                out_sub_y = sub_puzzle(p, p["goal"] - {y})
                reb = rebuild_missing(pg, po, R, sub_xy, cur_rem, p["goal"] - {y}, out_sub_y)
                if reb is None:
                    continue
                seq.append(y)
                rec["rotations"].append(dict(depth=depth + 1, from_missing=cur_rem,
                                             to_missing=y, cut_len=len(R),
                                             rebuilt_len=reb["length"],
                                             rebuilt_missing_anc=reb["missing"]))
                nxt = (y, reb["program"], out_sub_y)
                break
            if nxt is None:
                break
            cur_rem, cur_Q, cur_sub = nxt
        rec["missing_sequence"] = seq
        rec["wall"] = round(time.time() - t0, 2)
        result["dirs"][label] = rec
        result["wall"] = round(result["wall"] + rec["wall"], 2)
    result["best"] = len(best_full)
    result["program"] = best_full
    return result


_BENCH_CACHE = {}


def _bench_worker(job):
    key, seed, cfg = job
    cache = _BENCH_CACHE
    if not cache:
        cache["puzzles"] = load_puzzles(Path(cfg["puzzles"]))
        cache["bank"] = read_bank(Path(cfg["base"]), cache["puzzles"])
    puzzles, bank = cache["puzzles"], cache["bank"]
    p, prog = puzzles[key], bank[key]
    outdir = Path(cfg["out"])

    class A:
        pass
    args = A()
    args.puzzles = Path(cfg["puzzles"])
    args.base = Path(cfg["base"])
    args.engine_secs = cfg["engine_secs"]
    args.out = outdir
    entry = dict(id=key, seed=seed, parent=len(prog), groups={})
    for g in ("A", "B", "C"):
        t0 = time.time()
        if g == "A":
            r = opt_full_control(key, p, prog, args, seed, outdir)
        else:
            r = group_b_or_c(key, p, prog, args, seed, outdir, rotate=(g == "C"))
        prog_out = r.pop("program")
        entry["groups"][g] = r
        if len(prog_out) < len(prog):
            replay(p, prog_out)
            path = outdir / f"{key}_s{seed}_{g}_best.json"
            path.write_text(json.dumps(prog_out), encoding="utf-8")
            entry["groups"][g]["saved_path"] = str(path)
        entry["groups"][g]["elapsed"] = round(time.time() - t0, 2)
    return entry


def bench_panel(puzzles, bank, args):
    from concurrent.futures import ProcessPoolExecutor, as_completed
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=False)
    todo = args.ids or PANEL
    rows = []
    print("panel sizes", len(todo), "engine_secs", args.engine_secs,
          "workers", args.workers, flush=True)
    for key in todo:
        p, prog = puzzles[key], bank[key]
        pair = pick_pair(p, prog)
        rows.append(dict(id=key, parent=len(prog), pair=pair))
    (outdir / "panel.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    cfg = dict(puzzles=str(args.puzzles), base=str(args.base),
               out=str(outdir), engine_secs=args.engine_secs)
    jobs = [(key, seed, cfg) for key in todo for seed in (54101, 54102)]
    results = []
    t_all = time.time()
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(_bench_worker, j) for j in jobs]
        for fut in as_completed(futs):
            try:
                entry = fut.result()
            except Exception as exc:
                print("TASK ERROR", type(exc).__name__, exc, flush=True)
                raise
            results.append(entry)
            print("DONE", entry["id"], entry["seed"],
                  {g: entry["groups"][g]["best"] for g in ("A", "B", "C")},
                  "elapsed", {g: entry["groups"][g]["elapsed"] for g in ("A", "B", "C")},
                  flush=True)
            (outdir / "results_partial.json").write_text(
                json.dumps(sorted(results, key=lambda e: (e["id"], e["seed"])), indent=1),
                encoding="utf-8")
    results.sort(key=lambda e: (e["id"], e["seed"]))
    (outdir / "results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    total_elapsed = sum(g["elapsed"] for e in results for g in e["groups"].values())
    summary = dict(tasks=len(results), wall_seconds=round(time.time() - t_all, 2),
                   sum_elapsed_seconds=round(total_elapsed, 2),
                   core_hours=round(total_elapsed / 3600.0, 4))
    (outdir / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print("SUMMARY", summary, flush=True)
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode", choices=["check", "trace2", "bench"])
    ap.add_argument("--base", type=Path,
                    default=ROOT / "submissions/local-124160/candidate.csv")
    ap.add_argument("--puzzles", type=Path, default=ROOT / "data/puzzles.csv")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--ids", nargs="+")
    ap.add_argument("--seconds", type=float, default=1.0, help="trace engine seconds")
    ap.add_argument("--engine-secs", type=float, default=58.0, help="bench per-task CPU budget")
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--seed", type=int, default=54101)
    args = ap.parse_args()
    if not args.base.exists():
        alt = ROOT / "submissions/local-verified-124160/candidate.csv"
        if alt.exists():
            args.base = alt
    puzzles = load_puzzles(args.puzzles)
    bank = read_bank(args.base, puzzles)
    if args.mode == "check":
        for key in ("scored_0992", "scored_0993"):
            p, prog = puzzles[key], bank[key]
            ps = pair_stats(p, prog)
            print(key, "len", len(prog), "eligible", len(eligible_pairs(p, prog)))
            tops = eligible_pairs(p, prog)[:3]
            for t in tops:
                print("  pair", t)
            if key == "scored_0992":
                rem = sorted(p["goal"])[8]
                Q, sub = prune_for_missing(p, prog, rem)
                print("  remove 9 ->", len(Q))
                rem2 = sorted(p["goal"])[9]
                Q2, _ = prune_for_missing(p, prog, rem2)
                print("  remove 10 ->", len(Q2))
            else:
                rem = sorted(p["goal"])[19]
                Q, sub = prune_for_missing(p, prog, rem)
                print("  remove 20 ->", len(Q))
                rem2 = sorted(p["goal"])[17]
                Q2, _ = prune_for_missing(p, prog, rem2)
                print("  remove 18 ->", len(Q2))
    elif args.mode == "trace2":
        args.out.mkdir(parents=True, exist_ok=False)
        trace_two(puzzles, bank, args)
    elif args.mode == "bench":
        bench_panel(puzzles, bank, args)


if __name__ == "__main__":
    main()
