"""Bidirectional arithmetic paths across a joint set of targets."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import isqrt
from pathlib import Path
import json
import argparse
import time

from frontier import digest, load_puzzles, read_bank, replay, write_bank, peak_live
from joint_search import ancestors, solve_window
from splice import recipes


def neighbors(x, a, limit):
    """Other values in valid undirected + and * identities with x and a."""
    if x + a <= limit:
        yield x + a
    if x != a:
        yield abs(x - a)
    if x * a <= limit:
        yield x * a
    if x % a == 0:
        yield x // a
    if a % x == 0:
        yield a // x


def backward(t, values, limit):
    for a in values:
        yield from neighbors(t, a, limit)
    if t % 2 == 0:
        yield t // 2
    if isqrt(t) ** 2 == t:
        yield isqrt(t)


def join_paths(puzzle, graph, keep, goals, cap, strict_sources=False):
    # Build the forward set once. New values need not have a second
    # derivation using only the existing graph.
    old = set(graph) | keep
    limit = puzzle["limit"]
    # For each first-hop value, track operands common to *every* recipe.
    # Disallow reverse matches that require the goal as a forward input.
    forward = {}
    sources = keep if strict_sources else old
    for a, b in combinations_with_replacement(sorted(sources), 2):
        for v in neighbors(a, b, limit):
            if v in old:
                continue
            if v in forward:
                forward[v].intersection_update((a, b))
            else:
                forward[v] = {a, b} & goals
    candidates = defaultdict(set)
    for t in sorted(goals):
        # Avoid using the same target to construct itself on the reverse side.
        available = sources - {t}
        for y in set(backward(t, available, limit)) - old:
            if y in forward and t not in forward[y]:
                candidates[(y,)].add(t)
            for x in backward(y, available, limit):
                if x != y and x in forward and t not in forward[x]:
                    candidates[tuple(sorted((x, y)))].add(t)
    touched = Counter(v for pair, users in candidates.items() for v in pair for _ in users)
    # Keep complete paths together. Prefer bridges that serve multiple targets.
    chosen = set()
    for pair in sorted(candidates, key=lambda p: (-len(candidates[p]), len(p),
                                                  -sum(touched[v] for v in p), p)):
        if len(chosen.union(pair)) <= cap:
            chosen.update(pair)
    return old | chosen, len(candidates), len(chosen)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("base", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--id", required=True)
    ap.add_argument("--pivot", type=int, required=True)
    ap.add_argument("--also", type=int, nargs="*", default=[],
                    help="Include these puzzle targets to charge related branches together")
    ap.add_argument("--strict-sources", action="store_true",
                    help="Only use operands from retained branches to generate fresh paths")
    ap.add_argument("--pool", type=Path)
    ap.add_argument("--expand", type=int, default=0)
    ap.add_argument("--parents", type=int, default=1)
    ap.add_argument("--seconds", type=float, default=5)
    ap.add_argument("--cap", type=int, default=180)
    args = ap.parse_args()
    if args.parents < 1 or args.seconds <= 0 or min(args.expand, args.cap) < 0:
        ap.error("Invalid budget")
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    key = args.id
    puzzle = puzzles[key]
    start, targets = set(puzzle["start"]), puzzle["goal"]
    if set(args.also) - targets:
        ap.error("Extra values must be targets of this puzzle")
    base = read_bank(args.base, puzzles)[key]
    pivot = args.pivot
    origins = [base]
    seen = {frozenset(replay(puzzle, base))}
    if args.pool:
        for r in json.loads(args.pool.read_bytes()).get(key, []):
            if len(r) != len(base):
                continue
            signature = frozenset(replay(puzzle, r))
            if signature not in seen:
                origins.append(r)
                seen.add(signature)
    if pivot not in recipes(puzzle, base):
        ap.error("Missing pivot in baseline")
    args.out.mkdir(parents=True, exist_ok=False)
    (args.out / "manifest.json").write_text(json.dumps(dict(
        base=digest(args.base), pool=digest(args.pool) if args.pool else None, args=vars(args)
    ), default=str, indent=2), encoding="utf8")
    with (args.out / "trace.jsonl").open("x", encoding="utf8") as log:
        for index, r in enumerate(origins[:args.parents]):
            graph = recipes(puzzle, r)
            cones = {t: ancestors(graph, [t], start) for t in targets}
            group = {t for t in targets if pivot in cones[t]}
            if not group:
                continue
            group.update(args.also)
            rest = targets - group
            boundary = set().union(*(cones[t] for t in group))
            extra = sorted(rest, key=lambda t: (-len(cones[t] & boundary), t))
            tested = set()
            for n, add in enumerate([None] + extra):
                then = time.monotonic()
                active = group | ({add} if add else set())
                keep = start.union(*(cones[t] for t in targets - active))
                roots = active - keep
                if frozenset(keep) in tested:
                    continue
                if len(tested) > args.expand:
                    break
                tested.add(frozenset(keep))
                pool, paths, fresh = join_paths(puzzle, graph, keep, roots, args.cap,
                                                args.strict_sources)
                seed = 870 + 100 * index + n
                status, trial = solve_window(puzzle, graph, keep, roots, pool, args.seconds, seed)
                row = dict(parent=index, pivot=pivot, extra=add, targets=len(roots),
                           old=len(set(graph) - keep), retained=len(set(graph) & keep),
                           paths=paths, fresh=fresh, seed=seed,
                           status=status, length=len(trial) if trial else None,
                           elapsed=round(time.monotonic()-then, 3))
                print(json.dumps(row), file=log, flush=True)
                if trial is not None and len(trial) < len(base):
                    replay(puzzle, trial)
                    write_bank(args.out / "patch.csv", {key: trial})
                    print(key, len(base), len(trial), peak_live(trial), flush=True)
                    return
    print("No improvement", key)


if __name__ == "__main__":
    main()
