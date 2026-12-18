"""Test one- and two-target substitutions from other Santa program graphs."""

import argparse
import json
import operator
from collections import Counter
from itertools import combinations
from pathlib import Path

from frontier import load_puzzles, read_bank, replay, write_bank

OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.floordiv}


def recipes(puzzle, program):
    registers = puzzle["start"] + [None] * (48 - len(puzzle["start"]))
    graph = {}
    for op, i, j, dest in program:
        a, b = registers[i], registers[j]
        value = OPS[op](a, b)
        registers[dest] = value
        if value not in puzzle["start"]:
            graph.setdefault(value, (op, a, b))
    return graph


def dependencies(graph):
    # Integer bitsets include each non-initial value and all its ancestors.
    bits = {v: 1 << i for i, v in enumerate(graph)}
    ancestors = {}
    for v, (_, a, b) in graph.items():
        ancestors[v] = bits[v] | ancestors.get(a, 0) | ancestors.get(b, 0)
    return bits, ancestors


def cuts(targets, ancestors):
    # Only the removed targets' exclusive ancestors can be saved.
    for size in (1, 2):
        for group in combinations(targets, size):
            retained = 0
            for t in targets:
                if t not in group:
                    retained |= ancestors[t]
            yield group, retained


def improvements(base, choices, donor):
    # Stop each donor branch at the first shared value, then charge for
    # its entire original derivation. Dependencies within a cut are shared.
    bits, ancestors, groups = choices
    imported = {}
    for i, (v, (_, a, b)) in enumerate(donor.items(), start=len(bits)):
        mask = bits.get(v, 1 << i)
        for x in (a, b):
            mask |= ancestors.get(x, imported.get(x, 0))
        imported[v] = mask
    for group, retained in groups:
        if any(donor[t] == base[t] or retained & bits[t] for t in group):
            continue
        required = retained
        for t in group:
            required |= imported[t]
        if required.bit_count() < len(base):
            yield group


def schedule(puzzle, base, donor, group, *, preferred=()):
    # Retain the base derivation of shared interior nodes. Reject cycles.
    graph = {**donor, **base}
    for v in group:
        graph[v] = donor[v]
    order = []
    done = set(puzzle["start"])
    visiting = set()

    def visit(v):
        if v in done:
            return True
        if v in visiting:
            return False
        visiting.add(v)
        _, a, b = graph[v]
        if not visit(a) or not visit(b):
            return False
        visiting.remove(v)
        done.add(v)
        order.append(v)
        return True

    if not all(visit(v) for v in sorted(puzzle["goal"])):
        return None
    if preferred:
        # Keep only the useful nodes, but restore the original register-friendly
        # order. Insert any new dependencies immediately before their first use.
        needed = set(order)
        done = set(puzzle["start"])
        order.clear()
        for v in preferred:
            if v in needed:
                visit(v)
        for v in sorted(puzzle["goal"]):
            visit(v)
    users = Counter(x for v in order for x in graph[v][1:])
    slots = {v: i for i, v in enumerate(puzzle["start"]) if users[v]}
    free = set(range(48)) - set(slots.values())
    program = []
    for v in order:
        op, a, b = graph[v]
        i, j = slots[a], slots[b]
        for x in (a, b):
            users[x] -= 1
            if not users[x]:
                free.add(slots.pop(x))
        if not free:
            return None
        dest = free.pop()
        program.append([op, i, j, dest])
        if users[v]:
            slots[v] = dest
        else:
            free.add(dest)
    return program


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("pool", type=Path, help="Program Pool JSON mapping ID to list of programs")
    parser.add_argument("patch", type=Path)
    args = parser.parse_args()
    puzzles = load_puzzles(Path("data/puzzles.csv"))
    bank = read_bank(args.base, puzzles)
    pool = json.loads(args.pool.read_bytes())
    patch = {}
    stats = Counter()
    for key, program in bank.items():
        puzzle = puzzles[key]
        if puzzle["limit"] <= 16:
            continue
        base = recipes(puzzle, program)
        bits, ancestors = dependencies(base)
        targets = puzzle["goal"]
        choices = bits, ancestors, list(cuts(targets, ancestors))
        for other in pool.get(key, []):
            if other == program:
                continue
            replay(puzzle, other)
            donor = recipes(puzzle, other)
            stats["donors"] += 1
            stats["groups"] += len(choices[2])
            for group in improvements(base, choices, donor):
                stats["shorter_masks"] += 1
                trial = schedule(puzzle, base, donor, group)
                if trial is None or len(trial) >= len(patch.get(key, program)):
                    continue
                replay(puzzle, trial)
                patch[key] = trial
    print(dict(stats), "improved", len(patch))
    if patch:
        write_bank(args.patch, patch)


if __name__ == "__main__":
    main()
