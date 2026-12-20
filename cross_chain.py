"""Joint target-cone search, two-parent graph cuts and masked positive controls."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from frontier import digest, load_puzzles, peak_live, read_bank, replay, write_bank
from rewrite import deletion_masks, new_helpers, realize, survivors, triples
from splice import recipes, schedule


def shared_cones(puzzle, graph, max_targets):
    from joint_search import ancestors

    starts = set(puzzle["start"])
    targets = puzzle["goal"]
    cones = {t: ancestors(graph, [t], starts) for t in targets}
    users = Counter(a for _, x, y in graph.values() for a in {x, y})
    groups = {}
    for pivot in graph:
        affected = frozenset(t for t in targets if pivot in cones[t])
        if not 2 <= len(affected) <= max_targets:
            continue
        if affected not in groups or users[pivot] > users[groups[affected]]:
            groups[affected] = pivot
    for affected, pivot in groups.items():
        locked = starts.union(*(cones[t] for t in targets - affected))
        if pivot in locked:
            raise ValueError("Pivot is still needed by a locked branch")
        yield pivot, locked, affected - locked


def rebuild(puzzle, original, programs, args, log):
    from joint_search import make_pool, solve_window

    seed_graph = recipes(puzzle, original)
    donors = []
    known = {frozenset(seed_graph)}
    for candidate in programs:
        replay(puzzle, candidate)
        donor = recipes(puzzle, candidate)
        if frozenset(donor) not in known:
            donors.append(donor)
            known.add(frozenset(donor))
    best = original
    parents = [seed_graph] + [d for d in donors if len(d) == len(seed_graph)]
    for j, base in enumerate(parents[:args.parents]):
        other = [d for d in [seed_graph, *donors] if d is not base]
        cones = shared_cones(puzzle, base, args.max_targets)
        for i, (pivot, locked, roots) in enumerate(cones):
            if len(base.keys() - locked) <= len(roots):
                continue
            pool, fresh = make_pool(puzzle, base, other, locked, roots, args.extra, args.factors)
            seed = args.seed + 1000 * j + i
            status, trial = solve_window(puzzle, base, locked, roots, pool, args.seconds, seed)
            if trial is not None and len(trial) < len(best):
                replay(puzzle, trial)
                best = trial
            log.writerow([puzzle["id"], j, pivot, len(roots), len(base.keys() - locked),
                          len(pool - locked), len(fresh), seed, status, len(original), len(best)])
            if len(best) < len(original):
                return best
    return best


def split_chains(left, right):
    """Minimize exclusive nodes while keeping shared values in both DAGs.

    A shared node on the source side uses its left recipe. For each operand
    exclusive to the left, an infinite arc forces it onto that side as well.
    Right dependencies reverse the arcs. Shared nodes are charged once.
    The cut relaxes acyclicity and register pressure, so replay is mandatory.
    """
    from ortools.graph.python import max_flow

    common = left.keys() & right.keys()
    ids = {v: i for i, v in enumerate(sorted(left.keys() | right.keys()), 2)}
    flow = max_flow.SimpleMaxFlow()
    source, sink = 0, 1
    infinity = len(ids) + 1
    flow.add_arc_with_capacity(source, sink, 0)
    for parent, reverse in ((left, False), (right, True)):
        for v, (_, x, y) in parent.items():
            if v not in common:
                edge = (source, ids[v]) if reverse else (ids[v], sink)
                flow.add_arc_with_capacity(*edge, 1)
            for a in {x, y}:
                if a in parent and a not in common:
                    edge = (ids[a], ids[v]) if reverse else (ids[v], ids[a])
                    flow.add_arc_with_capacity(*edge, infinity)
    if flow.solve(source, sink) != flow.OPTIMAL:
        raise RuntimeError("Failed to solve graph cut")
    side = set(flow.get_source_side_min_cut())
    graph = {v: r for v, r in left.items() if ids[v] in side}
    graph.update({v: r for v, r in right.items() if ids[v] not in side})
    if len(graph) != len(common) + flow.optimal_flow():
        raise RuntimeError("Graph cut accounting mismatch")
    return graph


def run_cut(args, puzzles, bank, archive):
    """Only use donors at least as long as the original program."""
    patch = {}
    with (args.out / "cuts.csv").open("x", newline="", encoding="utf-8") as stream:
        log = csv.writer(stream)
        log.writerow(["id", "donor", "original", "pairs", "smaller_cuts",
                      "unreachable", "unscheduled", "equal_cut_failed", "best"])
        for key in args.ids:
            puzzle, current = puzzles[key], bank[key]
            left = recipes(puzzle, current)
            seen = {frozenset(left.items())}
            winner, smaller, unreachable, failed, equal_failed = None, 0, 0, 0, 0
            for i, program in enumerate(archive.get(key, [])):
                if len(program) < len(bank[key]):
                    continue
                replay(puzzle, program)
                right = recipes(puzzle, program)
                signature = frozenset(right.items())
                if signature in seen:
                    continue
                seen.add(signature)
                graph = split_chains(left, right)
                smaller += len(graph) < len(bank[key])
                # A shared node can become dead even on an equal-cost cut.
                for order in (left, right, ()):
                    trial = schedule(puzzle, graph, {}, (), preferred=order)
                    if trial is not None:
                        break
                if trial is None and len(graph) < len(bank[key]):
                    # Cross-parent cycles can make apparent savings spurious.
                    nodes = set(graph).union(puzzle["start"])
                    reachable, trial = realize(puzzle, nodes, left)
                    if not reachable:
                        unreachable += 1
                        continue
                    if trial is None:
                        trial = ordered_retry(puzzle, nodes, right)
                if trial is None:
                    if len(graph) < len(bank[key]):
                        failed += 1
                    else:
                        equal_failed += 1
                elif len(trial) < len(current):
                    replay(puzzle, trial)
                    current, winner = trial, i
                    patch[key] = trial
            log.writerow([key, winner, len(bank[key]), len(seen) - 1, smaller,
                          unreachable, failed, equal_failed, len(current)])
            stream.flush()
    if patch:
        write_bank(args.out / "patch.csv", patch)
    print("cut search:", len(args.ids), "puzzles,", len(patch), "wins, saved",
          sum(len(bank[k]) - len(v) for k, v in patch.items()))


def hide_junction(puzzle, base, donor):
    """Prepare a positive control. The search only receives the remaining values."""
    starts = set(puzzle["start"])
    old = replay(puzzle, base)
    reference = recipes(puzzle, donor)
    eligible = reference.keys() - old - puzzle["goal"]
    if not eligible:
        return None, []
    users = Counter(a for _, x, y in reference.values() for a in {x, y})
    hits = Counter(a for v, (_, x, y) in reference.items()
                   if v in puzzle["goal"] for a in {x, y})
    pivot = max(eligible, key=lambda v: (hits[v], users[v], v))
    # Keep the relative order, but disclose neither operands nor instructions.
    return pivot, [v for v in reference if v != pivot and v not in starts]


def ordered_retry(puzzle, nodes, order):
    """Infer expressions anew while preserving the order of visible results."""
    options = {}
    for v, op, a, b in triples(nodes):
        options.setdefault(v, []).append((op, a, b))
    rank = {v: i for i, v in enumerate(order)}
    pending = nodes - set(puzzle["start"])
    for direction in (1, -1):
        ready = dict.fromkeys(puzzle["start"], -1)
        graph = {}
        remaining = sorted(pending, key=lambda v: (rank.get(v, len(rank)), v))
        while remaining:
            for v in remaining:
                valid = [r for r in options.get(v, []) if r[1] in ready and r[2] in ready]
                if valid:
                    graph[v] = max(valid, key=lambda r: direction * (ready[r[1]] + ready[r[2]]))
                    ready[v] = len(graph)
                    remaining.remove(v)
                    break
            else:
                return None
        trial = schedule(puzzle, graph, {}, (), preferred=graph)
        if trial is not None:
            return trial
    return None


def reconnect(puzzle, program, order):
    """Infer a missing junction, then exchange another helper with the old solution."""
    starts, goals = set(puzzle["start"]), puzzle["goal"]
    visible = starts | set(order)
    old = recipes(puzzle, program)
    _, pairs = new_helpers(visible, puzzle["limit"])
    bridges = []
    for value, sources in pairs.items():
        touched = {v for pair in sources for v in pair} & goals
        if len(sources) >= 3 and len(touched) >= 2 and any(not goals.intersection(pair) for pair in sources):
            bridges.append(value)
    best, info = program, {}
    for bridge in sorted(bridges, reverse=True):
        nodes = visible | {bridge}
        # Discard guesses that cannot even reproduce all visible values.
        ready = starts.copy()
        edges = list(triples(nodes))
        while True:
            more = {v for v, _, a, b in edges if a in ready and b in ready} - ready
            if not more:
                break
            ready.update(more)
        if ready != nodes:
            continue
        removable = sorted(nodes - starts - goals - {bridge})
        _, swaps = new_helpers(nodes, puzzle["limit"])
        for add in sorted(old.keys() & swaps.keys()):
            reach, _, _ = deletion_masks(starts, nodes | {add}, removable)
            possible = survivors(goals, reach, (1 << len(removable)) - 1)
            for i, drop in enumerate(removable):
                if not possible & (1 << i):
                    continue
                mixed = (nodes | {add}) - {drop}
                _, trial = realize(puzzle, mixed, old)
                if trial is None:
                    trial = ordered_retry(puzzle, mixed, order)
                if trial is None or len(trial) >= len(best):
                    continue
                values = replay(puzzle, trial)
                if add not in values or bridge not in values:
                    continue
                best = trial
                info = {"bridge": bridge, "added_from_base": add, "removed": drop}
        if not info:
            _, trial = realize(puzzle, nodes, old)
            if trial is None:
                trial = ordered_retry(puzzle, nodes, order)
            if trial is not None and len(trial) < len(best):
                replay(puzzle, trial)
                best = trial
                info = {"bridge": bridge}
    return best, {"candidates": len(bridges), **info}


def run_control(args, puzzles, bank):
    donor = read_bank(args.pool, puzzles)
    report, patch = [], {}
    for key in args.ids:
        puzzle = puzzles[key]
        hidden, visible = hide_junction(puzzle, bank[key], donor[key])
        if hidden is None:
            report.append({"id": key, "before": len(bank[key]), "after": len(bank[key]),
                           "donor": len(donor[key]), "recovered": False, "status": "no_new_helper"})
            continue
        trial, info = reconnect(puzzle, bank[key], visible)
        values = replay(puzzle, trial)
        report.append({"id": key, "before": len(bank[key]), "after": len(trial),
                       "donor": len(donor[key]), "peak": peak_live(trial), "hidden": hidden,
                       "recovered": info.get("bridge") == hidden,
                       "outside_donor": len(values - replay(puzzle, donor[key])), **info})
        if len(trial) < len(bank[key]):
            patch[key] = trial
    (args.out / "control.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report))
    if patch:
        write_bank(args.out / "patch.csv", patch)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("pool", type=Path, help="Program pool JSON or full donor CSV for --mask")
    parser.add_argument("out", type=Path)
    parser.add_argument("--ids", nargs="+", required=True)
    parser.add_argument("--seconds", type=float, default=1.0)
    parser.add_argument("--parents", type=int, default=1)
    parser.add_argument("--max-targets", type=int, default=8)
    parser.add_argument("--extra", type=int, default=30)
    parser.add_argument("--factors", type=int, default=12)
    parser.add_argument("--seed", type=int, default=438)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--mask", action="store_true", help="Test reconstruction with a masked donor junction")
    modes.add_argument("--cut", action="store_true", help="Combine whole DAGs using non-shorter parents only")
    args = parser.parse_args()
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    bank = read_bank(args.base, puzzles)
    if len(set(args.ids)) != len(args.ids) or not set(args.ids) <= bank.keys():
        parser.error("Unknown or duplicate IDs")
    if min(args.seconds, args.parents) <= 0 or args.max_targets < 2 or min(args.extra, args.factors) < 0:
        parser.error("Invalid search budget")
    args.out.mkdir(parents=True, exist_ok=False)
    manifest = {"base": digest(args.base), "pool": digest(args.pool), "args": vars(args)}
    (args.out / "manifest.json").write_text(json.dumps(manifest, default=str, indent=2), encoding="utf-8")
    if args.mask:
        run_control(args, puzzles, bank)
        return
    archive = json.loads(args.pool.read_bytes())
    if args.cut:
        run_cut(args, puzzles, bank, archive)
        return
    with (args.out / "search.csv").open("x", newline="", encoding="utf-8") as stream:
        log = csv.writer(stream)
        log.writerow(["id", "parent", "pivot", "targets", "old_cost", "pool", "new_helpers",
                      "seed", "status", "before", "best"])
        for key in args.ids:
            trial = rebuild(puzzles[key], bank[key], archive.get(key, []), args, log)
            stream.flush()
            if len(trial) < len(bank[key]):
                write_bank(args.out / f"{key}.csv", {key: trial})
            print(key, len(bank[key]), "->", len(trial), flush=True)


if __name__ == "__main__":
    main()
