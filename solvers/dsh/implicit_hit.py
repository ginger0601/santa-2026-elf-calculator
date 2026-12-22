"""Implicit-hit-set recombination solver (DSH implementation of Codex R80 PLAN).

Given a parent program P, a donor Q from a fixed pool and a fixed budget of
CPU seconds, build U = V(P) | V(Q), derive necessary hitting constraints from
single deletions and failed closures, and use CP-SAT to pick a subset X of
candidate intermediate values.  When closure covers all targets, backtrack
first derivations, remove dead values, schedule under 48 registers and replay.

CPU-only, single thread, local.  The core shared search is used by both A/B
groups; the A/B expansion switch is implemented only in later iterations (see
--mode).  This is a pilot implementation: no answer is claimed unless it passes
frontier.replay and is strictly shorter than the parent.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
import frontier  # noqa: E402
import rewrite  # noqa: E402
import splice  # noqa: E402
import tail_join  # noqa: E402


def closure(edges, start, allowed, witness=False):
    reach = set(start)
    parent = {}
    changed = True
    while changed:
        changed = False
        for v, op, a, b in edges:
            if v in reach or v not in allowed:
                continue
            if a in reach and b in reach:
                reach.add(v)
                if witness:
                    parent[v] = (op, a, b)
                changed = True
    return reach, parent


def backward_graph(start, goals, parent):
    need = set()
    stack = [t for t in goals if t not in start]
    while stack:
        v = stack.pop()
        if v in need or v in start:
            continue
        need.add(v)
        op, a, b = parent[v]
        stack.append(a)
        stack.append(b)
    return {v: parent[v] for v in need}


def order_from_program(puzzle, program):
    regs = list(puzzle["start"]) + [None] * (48 - len(puzzle["start"]))
    order = []
    seen = set(puzzle["start"])
    for op, i, j, dest in program:
        a, b = regs[i], regs[j]
        if op == "+":
            v = a + b
        elif op == "*":
            v = a * b
        elif op == "-":
            v = a - b
        else:
            v = a // b
        regs[dest] = v
        if v not in seen:
            seen.add(v)
            order.append(v)
    return order


def build_program(puzzle, graph, pref_order, seed=0):
    """Try a parent-order schedule, then bounded-width repacking."""
    for pref in (pref_order, ()):
        try:
            trial = splice.schedule(puzzle, graph, {}, (), preferred=pref)
        except Exception:
            trial = None
        if trial is not None:
            try:
                frontier.replay(puzzle, trial)
            except Exception:
                trial = None
        if trial is not None:
            return trial, "schedule"
    for width in (12, 64):
        try:
            trial = tail_join.repack(puzzle, graph, pref_order, width=width, seed=seed)
        except Exception:
            trial = None
        if trial is not None:
            try:
                frontier.replay(puzzle, trial)
            except Exception:
                trial = None
        if trial is not None:
            return trial, f"repack{width}"
    return None, "schedule_failed"


class Domain:
    def __init__(self, puzzle, program_p, program_q, extra=None):
        self.puzzle = puzzle
        self.S = set(puzzle["start"])
        self.T = set(puzzle["goal"])
        self.P = program_p
        self.Q = program_q
        self.L = len(program_p)
        self.VP = frontier.replay(puzzle, program_p)
        self.VQ = frontier.replay(puzzle, program_q)
        self.U = self.VP | self.VQ | (set(extra) if extra else set())
        self.cands = sorted(self.U - self.S - self.T)
        self.budget = self.L - 1 - len(self.T)
        edges = set()
        for v, op, a, b in rewrite.triples(self.U):
            edges.add((v, op, a, b))
        self.edges = sorted(edges)
        self.tris = [(v, a, b) for v, op, a, b in self.edges]
        self.uses = {}
        for v, op, a, b in self.edges:
            self.uses.setdefault(a, []).append((v, b))
            if b != a:
                self.uses.setdefault(b, []).append((v, a))
        self.pref = order_from_program(puzzle, program_p) + order_from_program(puzzle, program_q)

    def closure(self, allowed, witness=False):
        return closure(self.edges, self.S, allowed, witness=witness)


def greedy_cut(dom, a0, target, missing_only=True):
    """Return C (candidate values) such that closure(U-C) misses target."""
    A = set(a0)
    cands = dom.cands
    for u in cands:
        if u in A:
            continue
        A.add(u)
        r, _ = dom.closure(A)
        if target in r:
            A.remove(u)
    C = frozenset(u for u in cands if u not in A)
    return C


def single_candidates(V, S, T, limit):
    """M candidates u with |R({u})|>=1, using deletion-scenario bitsets.

    R(Z) is the set of old helpers h in V-S-T for which (V-{h})|Z still covers T.
    The base reach masks come from rewrite.deletion_masks; adding u only adds
    edges producing/using u, so each candidate is a small incremental propagation.
    """
    H = sorted(V - S - T)
    k = len(H)
    if not H:
        return []
    helper_mask = (1 << k) - 1
    full = (1 << (k + 1)) - 1
    reach, allowed, uses = rewrite.deletion_masks(S, V, H)
    _, M = rewrite.new_helpers(V, limit)
    out = []
    for u, pairs in M.items():
        reach2 = dict(reach)
        reach2[u] = 0
        allowed2 = dict(allowed)
        allowed2[u] = full
        extra = {}
        seeds = set()

        def add(a, v, b):
            extra.setdefault(a, []).append((v, b))
            seeds.add(a)
            seeds.add(b)

        for a, b in pairs:
            add(a, u, b)
            if b != a:
                add(b, u, a)
        uu = u * u if u * u <= limit else 0
        for a in V:
            if a == u:
                continue
            vals = (u + a, u - a if u > a else a - u, u * a if u * a <= limit else 0,
                    u // a if a and u % a == 0 else 0,
                    a // u if u and a % u == 0 else 0, u + u, uu)
            for v in vals:
                if v and v != u and v in V and v != a:
                    add(u, v, a)
                    if a != u:
                        add(a, v, u)
        q = list(seeds)
        qi = 0
        while qi < len(q):
            a = q[qi]
            qi += 1
            for v, b in uses.get(a, ()):
                nv = reach2[a] & reach2[b] & allowed2[v] & ~reach2[v]
                if nv:
                    reach2[v] |= nv
                    q.append(v)
            for v, b in extra.get(a, ()):
                nv = reach2[a] & reach2[b] & allowed2[v] & ~reach2[v]
                if nv:
                    reach2[v] |= nv
                    q.append(v)
        R = helper_mask
        for t in T:
            R &= reach2[t]
        if R:
            out.append(u)
    return out


def compute_initial_cuts(dom, log=None, max_cuts=20000, expand=True):
    fixed = set()
    cuts = set()
    U = dom.U
    S, T = dom.S, dom.T
    cands = dom.cands
    # single deletions over the full union domain
    for h in cands:
        r, _ = dom.closure(U - {h})
        if not T <= r:
            fixed.add(h)
    if log is not None:
        log("single-deletion fixed", len(fixed))
    if not expand:
        return fixed, cuts
    # parent/donor deletion expansion
    for label, V in (("P", dom.VP), ("Q", dom.VQ)):
        for h in sorted(V - S - T):
            r0, _ = dom.closure(V - {h})
            miss = [t for t in T if t not in r0]
            for t in miss:
                C = greedy_cut(dom, V - {h}, t)
                if not C:
                    continue
                if len(C) == 1:
                    fixed.update(C)
                elif not (C & fixed):
                    cuts.add(C)
                    if len(cuts) >= max_cuts:
                        break
            if len(cuts) >= max_cuts:
                break
        if len(cuts) >= max_cuts:
            break
    if log is not None:
        log("initial cuts", len(cuts), "fixed", len(fixed))
    return fixed, cuts


def valid_scenarios(dom, fixed, cuts):
    """Keep only constraints C for which closure(U - C) still misses a target."""
    out = []
    seen = set()
    for C in [frozenset([h]) for h in fixed] + list(cuts):
        if not C or C in seen:
            continue
        r, _ = dom.closure(dom.U - set(C))
        if not dom.T <= r:
            seen.add(C)
            out.append(C)
    return out


def score_expansion(dom, scenario_sets, mode, seed, round_idx, deadline, log=None,
                    max_candidates=None):
    """Score new helper candidates by how many failed constraints they rescue.

    Scenario j = closure(U - scenario_sets[j]).  A candidate z scores the number
    of scenarios whose targets become covered after adding z; every hit is
    re-verified by a direct from-S closure before scoring.  A samples hits
    uniformly by seed, B takes the highest hit counts (ties by integer value).
    Both receive the same unhit sample (8 slots).  Selection returns up to
    24 hit values plus up to 8 unhit values for this round.
    """
    from collections import deque

    S, T, U = dom.S, dom.T, dom.U
    k = len(scenario_sets)
    if k == 0:
        return set(), {"n_scenarios": 0, "hits": [], "unhit": [], "selected": []}
    full = (1 << k) - 1
    allowed = {v: full for v in U}
    for j, C in enumerate(scenario_sets):
        bit = 1 << j
        for h in C:
            if h in allowed:
                allowed[h] &= ~bit
    reach = {v: 0 for v in U}
    for v in S:
        reach[v] = full
    changed = True
    while changed:
        changed = False
        for v, op, a, b in dom.edges:
            nv = reach[a] & reach[b] & allowed[v] & ~reach[v]
            if nv:
                reach[v] |= nv
                changed = True
    base_cov = full
    for t in T:
        base_cov &= reach[t]
    limit = int(dom.puzzle["limit"])
    _, M = rewrite.new_helpers(U, limit)
    cands = sorted(M)
    if max_candidates is not None:
        cands = cands[:max_candidates]
    hits = []
    unhit = []
    checked = 0
    for z in cands:
        if time.process_time() >= deadline:
            break
        checked += 1
        reach2 = dict(reach)
        reach2[z] = 0
        extra = {}
        seeds = set()
        extra_tris = set()

        def add(a, v, b):
            extra.setdefault(a, []).append((v, b))
            seeds.add(a)
            seeds.add(b)
            extra_tris.add((v, a, b))

        for a, b in M[z]:
            add(a, z, b)
            if b != a:
                add(b, z, a)
        zz = z * z if z * z <= limit else 0
        for a in U:
            if a == z:
                continue
            vals = (z + a, z - a if z > a else a - z,
                    z * a if z * a <= limit else 0,
                    z // a if a and z % a == 0 else 0,
                    a // z if z and a % z == 0 else 0, z + z, zz)
            for v in vals:
                if v and v != z and v in U and v != a:
                    add(z, v, a)
                    if a != z:
                        add(a, v, z)
        for v in (z + z, zz):
            if v and v in U:
                add(z, v, z)
        q = list(seeds)
        qi = 0
        while qi < len(q):
            a = q[qi]
            qi += 1
            for v, b in dom.uses.get(a, ()):
                nv = reach2[a] & reach2[b] & allowed[v] & ~reach2[v]
                if nv:
                    reach2[v] |= nv
                    q.append(v)
            for v, b in extra.get(a, ()):
                av = allowed[v] if v in allowed else full
                nv = reach2[a] & reach2[b] & av & ~reach2[v]
                if nv:
                    reach2[v] |= nv
                    q.append(v)
        cov = full
        for t in T:
            cov &= reach2[t]
        cov &= ~base_cov
        if not cov:
            unhit.append(z)
            continue
        # direct from-S verification of every claimed hit scenario
        triple_set = {(v, "", a, b) for v, a, b in dom.tris}
        triple_set |= {(v, "", a, b) for v, a, b in extra_tris}
        triples_list = sorted(triple_set)
        kept = 0
        m = cov
        while m:
            bit = m & -m
            j = bit.bit_length() - 1
            m -= bit
            A = (U - set(scenario_sets[j])) | {z}
            r, _ = closure(triples_list, S, A)
            if T <= r:
                kept += 1
        if kept:
            hits.append((kept, z))
        else:
            unhit.append(z)
    hits.sort(key=lambda pair: (-pair[0], pair[1]))
    hit_values = [z for _, z in hits]
    rng_hit = random.Random(seed * 1000003 + 17 + round_idx)
    if mode == "B":
        chosen_hits = hit_values[:24]
    else:
        chosen_hits = rng_hit.sample(hit_values, min(24, len(hit_values))) if hit_values else []
    unhit_sorted = sorted(unhit)
    rng_unhit = random.Random(seed * 1000003 + 29 + round_idx)
    chosen_unhit = rng_unhit.sample(unhit_sorted, min(8, len(unhit_sorted))) if unhit_sorted else []
    # Fill shortfalls from the other class so both groups use the full slots.
    if len(chosen_hits) < 24:
        need = 24 - len(chosen_hits)
        rest = [z for z in unhit_sorted if z not in chosen_unhit]
        chosen_hits += rest[:need]
    if len(chosen_unhit) < 8:
        need = 8 - len(chosen_unhit)
        rest = [z for z in hit_values if z not in chosen_hits]
        chosen_unhit += rest[:need]
    selected = set(chosen_hits) | set(chosen_unhit)
    stats = {
        "n_scenarios": k, "n_candidates": len(cands), "checked": checked,
        "hit_candidates": len(hits), "max_hits": hits[0][0] if hits else 0,
        "top_hits": hits[:12],
        "chosen_hits": len(chosen_hits), "chosen_unhit": len(chosen_unhit),
        "selected": sorted(selected),
    }
    if log is not None:
        log("expansion", round_idx, "scen", k, "cands", len(cands), "checked", checked,
            "hits", len(hits), "max", stats["max_hits"], "selected", len(selected))
    return selected, stats


def solve_one_plain(puzzle_id, q_index, base_path, pool_path, puzzles_path, budget_s, seed,
                    mode="shared", out_dir=None, verbose=False, initial_expand=True,
                    add_singles=False):
    t0 = time.process_time()
    wall0 = time.time()
    puzzles = frontier.load_puzzles(Path(puzzles_path))
    puzzle = puzzles[puzzle_id]
    bank = frontier.read_bank(Path(base_path), puzzles)
    P = bank[puzzle_id]
    pool = json.loads(Path(pool_path).read_text(encoding="utf-8"))
    Q = pool[puzzle_id][q_index]
    frontier.replay(puzzle, P)
    frontier.replay(puzzle, Q)
    dom = Domain(puzzle, P, Q)
    L = dom.L
    lines = []

    def log(*args):
        if verbose:
            print(puzzle_id, *args, flush=True)

    if add_singles:
        extras = set(single_candidates(dom.VP, dom.S, dom.T, int(puzzle["limit"])))
        extras |= set(single_candidates(dom.VQ, dom.S, dom.T, int(puzzle["limit"])))
        extras -= dom.S | dom.T
        dom = Domain(puzzle, P, Q, extra=extras)
        if verbose:
            log("added single rescue candidates", len(extras), "U", len(dom.U),
                "prep_cpu", round(time.process_time() - t0, 2))

    fixed, cuts = compute_initial_cuts(dom, log=log, expand=initial_expand)
    if verbose:
        log("domain U", len(dom.U), "cands", len(dom.cands), "budget", dom.budget,
            "edges", len(dom.edges), "prep_cpu", round(time.process_time() - t0, 2))

    n = len(dom.cands)
    idx = {v: i for i, v in enumerate(dom.cands)}
    model = cp_model.CpModel()
    xs = [model.NewBoolVar(f"x{i}") for i in range(n)]
    model.Add(sum(xs) <= dom.budget)
    for h in sorted(fixed):
        if h in idx:
            model.Add(xs[idx[h]] == 1)
    for C in cuts:
        model.Add(sum(xs[idx[h]] for h in C if h in idx) >= 1)

    stats = dict(id=puzzle_id, q_index=q_index, L=L, mode=mode, budget_s=budget_s,
                 U=len(dom.U), cands=len(dom.cands), edges=len(dom.edges),
                 initial_fixed=len(fixed), initial_cuts=len(cuts),
                 iterations=0, cuts_added=0, schedule_fail=0, status="init")
    best = P
    found = None
    reason = ""
    rng = random.Random(seed * 1000003 + 7)
    while True:
        now = time.process_time()
        rem = budget_s - (now - t0)
        if rem < 0.7:
            stats["status"] = "timeout"
            break
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = max(0.2, min(rem - 0.2, 40.0))
        solver.parameters.num_search_workers = 1
        solver.parameters.random_seed = seed & 0x7FFFFFFF
        st = solver.Solve(model)
        stats["iterations"] += 1
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            sel = [i for i in range(n) if solver.Value(xs[i])]
            X = {dom.cands[i] for i in sel}
            allowed = dom.S | dom.T | X
            r, parent = dom.closure(allowed, witness=True)
            if dom.T <= r:
                graph = backward_graph(dom.S, dom.T, parent)
                trial, how = build_program(puzzle, graph, dom.pref, seed=seed)
                if trial is not None and len(trial) < L:
                    found = trial
                    stats["status"] = "win"
                    stats["how"] = how
                    stats["out_len"] = len(trial)
                    stats["peak"] = frontier.peak_live(trial)
                    break
                stats["schedule_fail"] += 1
                # Block this exact selected set and keep searching.
                model.Add(sum(xs[i] for i in sel) <= len(sel) - 1)
                reason = "schedule_or_not_shorter"
                if stats["schedule_fail"] > 20:
                    stats["status"] = "schedule_exhausted"
                    break
                continue
            missing = sorted(dom.T - r)
            added = 0
            for target in missing:
                C = greedy_cut(dom, allowed, target)
                if not C:
                    continue
                if len(C) == 1:
                    h = next(iter(C))
                    if h in idx and h not in fixed:
                        fixed.add(h)
                        model.Add(xs[idx[h]] == 1)
                        added += 1
                else:
                    key = frozenset(C)
                    if key not in cuts and not (C & fixed):
                        cuts.add(key)
                        model.Add(sum(xs[idx[h]] for h in C if h in idx) >= 1)
                        added += 1
            stats["cuts_added"] += added
            if added == 0:
                stats["status"] = "no_new_cut"
                reason = "no_new_cut"
                break
            continue
        if st == cp_model.INFEASIBLE:
            stats["status"] = "infeasible"
            break
        stats["status"] = "unknown"
        break
    stats["cpu_s"] = round(time.process_time() - t0, 3)
    stats["elapsed_s"] = round(time.time() - wall0, 3)
    stats["best_len"] = len(found) if found is not None else L
    stats["win"] = found is not None
    stats["reason"] = reason
    if found is not None:
        replay_ok = True
        try:
            frontier.replay(puzzle, found)
        except Exception:
            replay_ok = False
        stats["replay_ok"] = replay_ok
        stats["final_cpu_s"] = stats["cpu_s"]
    if out_dir is not None:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{puzzle_id}_{mode}.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
        if found is not None:
            (out / f"{puzzle_id}_{mode}.program.json").write_text(
                json.dumps(found, separators=(",", ":")), encoding="utf-8")
    return stats, found


def _make_model(dom, fixed, cuts):
    n = len(dom.cands)
    idx = {v: i for i, v in enumerate(dom.cands)}
    model = cp_model.CpModel()
    xs = [model.NewBoolVar(f"x{i}") for i in range(n)]
    model.Add(sum(xs) <= dom.budget)
    for h in sorted(fixed):
        if h in idx:
            model.Add(xs[idx[h]] == 1)
    for C in cuts:
        model.Add(sum(xs[idx[h]] for h in C if h in idx) >= 1)
    return model, xs, idx


def solve_one(puzzle_id, q_index, base_path, pool_path, puzzles_path, budget_s, seed,
              mode="shared", out_dir=None, verbose=False, initial_expand=True,
              add_singles=False, max_rounds=4):
    """Full A/B pilot entry: shared CEGAR per round, then conflict-hit expansion.

    mode 'shared' stops after the first domain; mode 'A'/'B' rebuild the domain
    after an infeasible round using score_expansion's A/B selection switch.
    """
    t0 = time.process_time()
    wall0 = time.time()
    puzzles = frontier.load_puzzles(Path(puzzles_path))
    puzzle = puzzles[puzzle_id]
    bank = frontier.read_bank(Path(base_path), puzzles)
    P = bank[puzzle_id]
    pool = json.loads(Path(pool_path).read_text(encoding="utf-8"))
    Q = pool[puzzle_id][q_index]
    frontier.replay(puzzle, P)
    frontier.replay(puzzle, Q)
    L = len(P)

    def log(*args):
        if verbose:
            print(puzzle_id, *args, flush=True)

    extra = set()
    if add_singles:
        base_dom = Domain(puzzle, P, Q)
        singles = set(single_candidates(base_dom.VP, base_dom.S, base_dom.T, int(puzzle["limit"])))
        singles |= set(single_candidates(base_dom.VQ, base_dom.S, base_dom.T, int(puzzle["limit"])))
        singles -= base_dom.S | base_dom.T
        extra |= singles
        stats0_singles = len(singles)
    else:
        stats0_singles = 0
    stats = dict(id=puzzle_id, q_index=q_index, L=L, mode=mode, budget_s=budget_s,
                 singles_added=stats0_singles, rounds=0, expansion=[],
                 iterations=0, cuts_added=0, fixed_added=0, schedule_fail=0,
                 status="init", win=False, reason="")
    found = None
    final_dom = None
    final_status = "init"
    for round_idx in range(max_rounds + 1):
        dom = Domain(puzzle, P, Q, extra=extra)
        final_dom = dom
        if round_idx == 0:
            stats.update(U=len(dom.U), cands=len(dom.cands), edges=len(dom.edges))
        fixed, cuts = compute_initial_cuts(dom, log=log, expand=initial_expand)
        if round_idx == 0:
            stats.update(initial_fixed=len(fixed), initial_cuts=len(cuts))
        model, xs, idx = _make_model(dom, fixed, cuts)
        n = len(xs)
        status = "init"
        while True:
            now = time.process_time()
            rem = budget_s - (now - t0)
            if rem < 0.7:
                status = "timeout"
                break
            solver = cp_model.CpSolver()
            solver.parameters.max_time_in_seconds = max(0.2, min(rem - 0.2, 40.0))
            solver.parameters.num_search_workers = 1
            solver.parameters.random_seed = seed & 0x7FFFFFFF
            st = solver.Solve(model)
            stats["iterations"] += 1
            if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                sel = [i for i in range(n) if solver.Value(xs[i])]
                X = {dom.cands[i] for i in sel}
                allowed = dom.S | dom.T | X
                r, parent = dom.closure(allowed, witness=True)
                if dom.T <= r:
                    graph = backward_graph(dom.S, dom.T, parent)
                    trial, how = build_program(puzzle, graph, dom.pref, seed=seed)
                    if trial is not None and len(trial) < L:
                        found = trial
                        status = "win"
                        stats.update(how=how, out_len=len(trial), peak=frontier.peak_live(trial))
                        break
                    stats["schedule_fail"] += 1
                    model.Add(sum(xs[i] for i in sel) <= len(sel) - 1)
                    if stats["schedule_fail"] > 20:
                        status = "schedule_exhausted"
                        break
                    continue
                missing = sorted(dom.T - r)
                added = 0
                for target in missing:
                    C = greedy_cut(dom, allowed, target)
                    if not C:
                        continue
                    if len(C) == 1:
                        h = next(iter(C))
                        if h in idx and h not in fixed:
                            fixed.add(h)
                            model.Add(xs[idx[h]] == 1)
                            stats["fixed_added"] += 1
                            added += 1
                    else:
                        key = frozenset(C)
                        if key not in cuts and not (C & fixed):
                            cuts.add(key)
                            model.Add(sum(xs[idx[h]] for h in C if h in idx) >= 1)
                            stats["cuts_added"] += 1
                            added += 1
                if added == 0:
                    status = "no_new_cut"
                    break
                continue
            if st == cp_model.INFEASIBLE:
                status = "infeasible"
                break
            status = "unknown"
            break
        final_status = status
        if found is not None or status == "win":
            break
        if mode in ("A", "B") and round_idx < max_rounds and status in ("infeasible", "no_new_cut"):
            scenarios = valid_scenarios(dom, fixed, cuts)
            if not scenarios:
                stats["reason"] = "no_valid_scenarios"
                break
            rem = budget_s - (time.process_time() - t0)
            if rem < 2.0:
                final_status = "timeout"
                break
            deadline = t0 + budget_s - 0.5
            newvals, ex = score_expansion(dom, scenarios, mode, seed, round_idx, deadline, log=log)
            ex["U_before"] = len(dom.U)
            stats["expansion"].append(ex)
            if not newvals:
                stats["reason"] = "no_expansion_candidates"
                break
            extra |= newvals
            stats["rounds"] = round_idx + 1
            if verbose:
                log("round", round_idx, "status", status, "added", len(newvals),
                    "U", len(dom.U) + len(newvals), "cpu", round(time.process_time() - t0, 2))
            continue
        break

    stats["status"] = final_status
    stats["cpu_s"] = round(time.process_time() - t0, 3)
    stats["elapsed_s"] = round(time.time() - wall0, 3)
    stats["best_len"] = len(found) if found is not None else L
    stats["win"] = found is not None
    if final_dom is not None:
        stats["final_U"] = len(final_dom.U)
    if found is not None:
        try:
            frontier.replay(puzzle, found)
            stats["replay_ok"] = True
        except Exception:
            stats["replay_ok"] = False
    if out_dir is not None:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{puzzle_id}_{mode}.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
        if found is not None:
            (out / f"{puzzle_id}_{mode}.program.json").write_text(
                json.dumps(found, separators=(",", ":")), encoding="utf-8")
    return stats, found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True)
    ap.add_argument("--q-index", type=int, required=True)
    ap.add_argument("--base", default=str(REPO / "submissions/local-verified-124118/candidate.csv"))
    ap.add_argument("--pool", default=r"D:\space\codex\data\wb_r78\pool.json")
    ap.add_argument("--puzzles", default=str(REPO / "data/puzzles.csv"))
    ap.add_argument("--budget", type=float, default=120.0)
    ap.add_argument("--seed", type=int, default=790100)
    ap.add_argument("--mode", default="shared", choices=["shared", "A", "B"])
    ap.add_argument("--out", default=None)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--no-initial-expand", action="store_true")
    ap.add_argument("--singles", action="store_true", help="add single rescue candidates from P and Q")
    args = ap.parse_args()
    stats, found = solve_one(args.id, args.q_index, args.base, args.pool, args.puzzles,
                             args.budget, args.seed, mode=args.mode, out_dir=args.out,
                             verbose=args.verbose, initial_expand=not args.no_initial_expand,
                             add_singles=args.singles)
    print(json.dumps(stats, ensure_ascii=False))


if __name__ == "__main__":
    main()
