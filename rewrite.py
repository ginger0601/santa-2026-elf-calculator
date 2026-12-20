"""Test one-value deletions, then one-for-two rewrites on irreducible sets.

Each bit models one forbidden intermediate. We first compute which old
values remain reachable in each scenario, ignoring the register limit.
With one new value h, any old pair that can produce h can also use h to
recover either member. The only extra useful outputs are h+h and h*h
(h/h = 1 is already available from any start). A successful two-deletion
rewrite must pass both single-deletion tests with the same h.
"""

import argparse
import csv
from collections import deque
from itertools import combinations
from math import isqrt
from pathlib import Path

from frontier import digest, load_puzzles, read_bank, replay, write_bank
from splice import recipes, schedule


def triples(values):
    """All directed, nontrivial derivations whose values stay in the set."""
    ordered = sorted(values)
    for i, a in enumerate(ordered):
        for b in ordered[:i + 1]:
            for c, op, inverse in ((a + b, "+", "-"), (a * b, "*", "/")):
                if c not in values:
                    continue
                if c != a and c != b:
                    yield c, op, a, b
                if b != c and b != a:
                    yield b, inverse, c, a
                if a != c and a != b:
                    yield a, inverse, c, b


def new_helpers(values, limit):
    # Record the first pair cheaply. Only a second pair or a self-operation
    # can make h useful after both of its original operands are known.
    first = {}
    multiple = {}
    ordered = sorted(values)
    for i, a in enumerate(ordered):
        for b in ordered[:i + 1]:
            pair = (a, b)
            for h in (a + b, a - b, a * b, a // b if a % b == 0 else 0):
                if not 0 < h <= limit or h in values:
                    continue
                prev = first.setdefault(h, pair)
                if prev != pair:
                    multiple.setdefault(h, {prev}).add(pair)
    for v in ordered:
        root = isqrt(v)
        for h in (v // 2 if v % 2 == 0 else 0, root if root * root == v else 0):
            if h in first:
                multiple.setdefault(h, {first[h]})
    return first, multiple


def propagate(reach, allowed, uses, queue):
    while queue:
        a = queue.popleft()
        for v, b in uses[a]:
            added = reach[a] & reach[b] & allowed[v] & ~reach[v]
            if added:
                reach[v] |= added
                queue.append(v)


def deletion_masks(start, values, helpers):
    control = 1 << len(helpers)
    full = 2 * control - 1
    allowed = dict.fromkeys(values, full)
    for i, h in enumerate(helpers):
        allowed[h] ^= 1 << i
    uses = {v: [] for v in values}
    for v, _, a, b in triples(values):
        if v not in start:
            uses[a].append((v, b))
            if b != a:
                uses[b].append((v, a))
    reach = dict.fromkeys(values, 0)
    for v in start:
        reach[v] = full
    propagate(reach, allowed, uses, deque(start))
    if any(not mask & control for mask in reach.values()):
        raise ValueError("Unmodified computation failed")
    return reach, allowed, uses


def survivors(goals, reach, mask):
    for t in goals:
        mask &= reach[t]
        if not mask:
            break
    return mask


def rescued(h, pairs, goals, reach, allowed, uses, minimum=2):
    """Return viable single deletions. Use minimum=1 for equal-cost swaps."""
    # h must first be built without using itself. Compute all possible
    # new outputs, including recovery of one pair using another pair.
    made = 0
    for a, b in pairs:
        made |= reach[a] & reach[b]
    if made.bit_count() < minimum:
        return 0
    links = list(pairs) + [(b, a) for a, b in pairs if a != b]
    for v in (h + h, h * h):
        if v in reach:
            links.append((v, h))
    changed = {}
    for v, other in links:
        extra = made & allowed[v] & ~reach[v]
        if other != h:
            extra &= reach[other]
        if extra:
            changed[v] = changed.get(v, 0) | extra
    affected = 0
    for mask in changed.values():
        affected |= mask
    if affected.bit_count() < minimum:
        return 0
    trial = reach.copy()
    trial[h] = made
    for v, extra in changed.items():
        trial[v] |= extra
    # Only old nodes change after h is first produced.
    for v, other in links:
        if other != h:
            uses[other].append((v, h))
    propagate(trial, allowed, uses, deque(changed))
    for _, other in links:
        if other != h:
            uses[other].pop()
    return survivors(goals, trial, affected)


def realize(puzzle, values, preferred=None):
    # Recompute closure for the actual combination, then try a 48-slot schedule.
    edges = list(triples(values))
    ready = set(puzzle["start"])
    graph = {}
    if preferred:
        for v, (op, a, b) in preferred.items():
            if v in values and a in ready and b in ready:
                graph[v] = op, a, b
                ready.add(v)
    while not puzzle["goal"] <= ready:
        before = len(ready)
        for v, op, a, b in edges:
            if v not in ready and a in ready and b in ready:
                graph[v] = op, a, b
                ready.add(v)
        if len(ready) == before:
            return False, None
    trial = schedule(puzzle, graph, {}, (), preferred=preferred)
    if trial is None and preferred:
        trial = schedule(puzzle, graph, {}, ())
    return True, trial


def audit(puzzle, program):
    values = replay(puzzle, program)
    start = set(puzzle["start"])
    goals = puzzle["goal"]
    helpers = sorted(values - start - goals)
    reach, allowed, uses = deletion_masks(start, values, helpers)
    direct = survivors(goals, reach, (1 << len(helpers)) - 1)
    stats = dict(steps=len(program), repeats=len(program) - len(values - start),
                 helpers=len(helpers), direct=direct.bit_count(), new_values=0,
                 useful_pairs=0, simultaneous_tests=0, feasible=0)
    best = program

    def check(pool):
        nonlocal best
        possible, trial = realize(puzzle, pool, recipes(puzzle, program))
        stats["feasible"] += possible
        if trial is not None and len(trial) < len(best):
            replay(puzzle, trial)
            best = trial

    if stats["repeats"]:
        check(values)
    if direct:
        for i, v in enumerate(helpers):
            if direct & (1 << i):
                check(values - {v})
    elif len(helpers) >= 2:
        first, candidates = new_helpers(values, puzzle["limit"])
        stats["new_values"] = len(first)
        stats["useful_pairs"] = len(candidates)
        for h, pairs in candidates.items():
            mask = rescued(h, pairs, goals, reach, allowed, uses)
            if mask.bit_count() < 2:
                continue
            remove = [v for i, v in enumerate(helpers) if mask & (1 << i)]
            for a, b in combinations(remove, 2):
                stats["simultaneous_tests"] += 1
                check((values - {a, b}) | {h})
    stats["saved"] = len(program) - len(best)
    return stats, best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    bank = read_bank(args.base, puzzles)
    args.out.mkdir(parents=True, exist_ok=False)
    rows, patch = [], {}
    for key, program in bank.items():
        stats, best = audit(puzzles[key], program)
        rows.append(dict(id=key, **stats))
        if stats["saved"]:
            patch[key] = best
            print(key, stats, flush=True)
        if len(rows) % 100 == 0:
            print(len(rows), "puzzles checked", flush=True)
    with (args.out / "audit.csv").open("x", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    if patch:
        write_bank(args.out / "patch.csv", patch)
    print(digest(args.base), {name: sum(row[name] for row in rows) for name in stats})


if __name__ == "__main__":
    main()
