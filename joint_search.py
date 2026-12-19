"""Rebuild groups of targets together in a bounded CP-SAT model."""

import argparse
import csv
import json
import random
from collections import defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path

from ortools.sat.python import cp_model

from frontier import digest, load_puzzles, read_bank, replay, write_bank
from rewrite import deletion_masks, new_helpers, triples
from splice import recipes, schedule


def ancestors(graph, outputs, stop):
    needed = set()
    stack = list(outputs)
    while stack:
        v = stack.pop()
        if v not in stop and v not in needed:
            needed.add(v)
            stack.extend(graph[v][1:])
    return needed


def windows(puzzle, base, count, rng):
    starts = set(puzzle["start"])
    targets = puzzle["goal"]
    cones = {v: ancestors(base, [v], starts) for v in targets}
    # Prioritize adjacent branches of an expensive subexpression. Randomized
    # ties allow the same target to occur in different windows across batches.
    seeds = sorted(targets, key=lambda t: len(cones[t]) * rng.uniform(0.7, 1.3), reverse=True)
    seen = set()
    for i, seed in enumerate(seeds):
        size = min(len(targets), 3 + i % 4)
        others = sorted(targets - {seed}, key=lambda t: (
            len(cones[seed] & cones[t]) / len(cones[seed] | cones[t]) + 0.12 * rng.random()))
        group = {seed, *others[len(others) + 1 - size:]}
        locked = starts | ancestors(base, targets - group, starts)
        roots = frozenset(group - locked)
        if roots and roots not in seen:
            seen.add(roots)
            yield locked, roots
        if len(seen) >= count:
            return


def factor_helpers(roots, locked, core, first, limit, budget):
    """Share a base between two targets using t = q*b ± r."""
    # Try inexpensive remainders first. Both targets must have a concrete
    # path to their adjusted value within the candidate pool.
    remainders = sorted(locked)[:24]
    adjusted = {}
    for t in sorted(roots):
        nearby = {t}
        for r in remainders:
            if t > r:
                nearby.add(t - r)
            if t + r <= limit:
                nearby.add(t + r)
        adjusted[t] = sorted(nearby)
    candidates = {}
    for t, u in combinations(sorted(roots), 2):
        for x in adjusted[t]:
            for y in adjusted[u]:
                b = gcd(x, y)
                if b <= 1 or b == x or b == y:
                    continue
                factors = {b, x // b, y // b}
                if any(v not in core and v not in first for v in factors):
                    continue
                needed = (factors | {x, y}) - core
                if not needed:
                    continue
                score = (len(needed), -len(factors & locked), -b)
                if b not in candidates or score < candidates[b][0]:
                    candidates[b] = score, needed
    extra = set()
    for _, values in sorted(candidates.values(), key=lambda pair: pair[0])[:budget]:
        extra.update(values)
    return extra


def make_pool(puzzle, base, donors, locked, roots, cap, factors=0):
    old = set(base) - locked
    core = set(base) | locked
    # An alternative parent can supply an entirely different target cone.
    for donor in donors:
        extra = ancestors(donor, roots, locked)
        if len(extra) <= len(old) + 4 and len(core | extra) <= len(base) + 100:
            core.update(extra)
    # Add values absent from the parents. Prefer helpers that can reconstruct
    # multiple movable values using operands that are already retained.
    first, pairs = new_helpers(core, puzzle["limit"])
    ratings = []
    for h, sources in pairs.items():
        assisted = {v for pair in sources for v in pair if v in old}
        if not assisted:
            continue
        free = any(a in locked and b in locked for a, b in sources)
        score = (len(assisted & roots), len(assisted), free, len(sources), h)
        ratings.append(score)
    fresh = {r[-1] for r in sorted(ratings, reverse=True)[:cap]}
    if factors:
        fresh.update(factor_helpers(roots, locked, core, first, puzzle["limit"], factors))
    return core | fresh, fresh


def solve_window(puzzle, base, locked, roots, pool, seconds, seed):
    movable = pool - locked
    bound = len(set(base) - locked) - 1
    if bound < len(roots):
        return "BOUND", None
    # A set bit in required[v] means that forbidding this node makes v
    # unreachable even with all the other candidates available.
    nodes = sorted(movable)
    bits = {v: 1 << i for i, v in enumerate(nodes)}
    reach, _, _ = deletion_masks(locked, pool, nodes)
    full = (1 << len(nodes)) - 1
    required = {v: full & ~mask for v, mask in reach.items()}
    forced = 0
    for root in roots:
        forced |= required[root]
    if forced.bit_count() > bound:
        return "INFEASIBLE", None
    model = cp_model.CpModel()
    select = {v: model.new_bool_var("") for v in nodes}
    levels = {v: model.new_int_var(1, bound, "") for v in nodes}
    options = defaultdict(list)
    users = defaultdict(list)
    for v, op, a, b in triples(pool):
        if v not in movable:
            continue
        parents = required[a] | required[b]
        if parents & bits[v] or (forced | parents | required[v]).bit_count() > bound:
            continue
        choose = model.new_bool_var("")
        options[v].append((choose, op, a, b))
        for src in {a, b} - locked:
            model.add_implication(choose, select[src])
            model.add(levels[src] < levels[v]).only_enforce_if(choose)
            users[src].append(choose)
    for v, chosen in select.items():
        model.add(sum(c for c, *_ in options[v]) == chosen)
        if bits[v] & forced:
            model.add(chosen == 1)
        if v not in roots:
            model.add_bool_or([chosen.Not(), *users[v]])
    model.add(sum(select.values()) <= bound)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.cp_model_probing_level = 0
    solver.parameters.symmetry_level = 0
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.random_seed = seed
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return solver.status_name(status), None
    graph = {v: recipe for v, recipe in base.items() if v in locked}
    for v, recipes_for_value in options.items():
        for choice, op, a, b in recipes_for_value:
            if solver.value(choice):
                graph[v] = op, a, b
                break
    if len(graph) >= len(base):
        raise ValueError("The selected graph exceeds its budget")
    # Try to preserve the input order before using target-first scheduling.
    for preferred in (base, ()):
        trial = schedule(puzzle, graph, {}, (), preferred=preferred)
        if trial is not None:
            replay(puzzle, trial)
            return "SHORTER", trial
    return "UNSCHEDULED", None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("pool", type=Path, help="Santa program pool JSON")
    parser.add_argument("out", type=Path)
    parser.add_argument("--puzzles", type=Path, default=Path("data/puzzles.csv"))
    parser.add_argument("--ids", nargs="+", required=True)
    parser.add_argument("--windows", type=int, default=4)
    parser.add_argument("--seconds", type=float, default=1.0)
    parser.add_argument("--extra", type=int, default=80)
    parser.add_argument("--factors", type=int, default=0, help="Extra shared bases per window")
    parser.add_argument("--seed", type=int, default=719)
    args = parser.parse_args()
    puzzles = load_puzzles(args.puzzles)
    bank = read_bank(args.base, puzzles)
    if not set(args.ids) <= bank.keys() or len(set(args.ids)) != len(args.ids):
        parser.error("IDs must be unique and present in the bank")
    if min(args.windows, args.seconds, args.seed) <= 0 or min(args.extra, args.factors) < 0:
        parser.error("Invalid search budget")
    args.out.mkdir(parents=True, exist_ok=False)
    wanted = set(args.ids)
    archive = {k: v for k, v in json.loads(args.pool.read_bytes()).items() if k in wanted}
    patch = {}
    print("base", digest(args.base), "pool", digest(args.pool), flush=True)
    with (args.out / "windows.csv").open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["id", "window", "n_targets", "old_cost", "choices", "new_helpers",
                         "status", "before", "after", "seed"])
        for key in args.ids:
            puzzle = puzzles[key]
            original = bank[key]
            base = recipes(puzzle, original)
            donors = []
            for program in archive.get(key, []):
                if program != original:
                    replay(puzzle, program)
                    donors.append(recipes(puzzle, program))
            seed = args.seed + int(key.split("_")[-1])
            groups = windows(puzzle, base, args.windows, random.Random(seed))
            for i, (locked, roots) in enumerate(groups):
                pool, fresh = make_pool(puzzle, base, donors, locked, roots, args.extra, args.factors)
                status, trial = solve_window(puzzle, base, locked, roots, pool, args.seconds, seed + i)
                after = len(original) if trial is None else len(trial)
                writer.writerow([key, i, len(roots), len(set(base) - locked), len(pool - locked),
                                 len(fresh), status, len(original), after, seed + i])
                if trial is not None and after < len(patch.get(key, original)):
                    patch[key] = trial
                    print(key, len(original), "->", after, flush=True)
            stream.flush()
    if patch:
        write_bank(args.out / "patch.csv", patch)
    print("Searched", len(args.ids), "puzzles. Improved", len(patch))


if __name__ == "__main__":
    main()
