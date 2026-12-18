"""Reproducible lower-bound calibration on the 200 official practice puzzles."""

import csv
import json
from collections import deque
from pathlib import Path


def tiny_bfs(start, targets, limit):
    # All positive values fit simultaneously. Keeping every value ever made
    # dominates overwrites, so BFS over distinct value sets proves optimality.
    if limit + len(start) - len(set(start)) > 48:
        raise ValueError("tiny BFS requires room for every value")
    queue = deque([(tuple(start), [])])
    seen = {frozenset(start)}
    while queue:
        values, program = queue.popleft()
        if targets.issubset(values):
            return program
        for i, a in enumerate(values):
            for j, b in enumerate(values):
                if a < b:
                    continue
                results = [("+", a + b), ("*", a * b), ("-", a - b)]
                if a % b == 0:
                    results.append(("/", a // b))
                for op, result in results:
                    if result in values or not 1 <= result <= limit:
                        continue
                    extended = values + (result,)
                    key = frozenset(extended)
                    if key not in seen:
                        seen.add(key)
                        queue.append((extended, program + [[op, i, j, len(values)]]))
    raise ValueError("unreachable targets")


def binary(start, targets):
    """Control: one shared constant, then independent binary Horner chains."""
    registers = {value: i for i, value in enumerate(start)}
    program = []
    if 1 not in registers:
        registers[1] = len(start)
        program.append(["/", 0, 0, registers[1]])
    unit = registers[1]
    for target in sorted(targets - registers.keys()):
        source = unit
        for bit in bin(target)[3:]:
            program.append(["+", source, source, 47])
            source = 47
            if bit == "1":
                program.append(["+", source, unit, 47])
    return program


def balanced(start, targets, limit, radius):
    """Keep small digits and the most recent output. Register 47 is scratch."""
    base = 2 * radius
    registers = {value: i for i, value in enumerate(start)}
    program = []
    slot = len(start)
    for value in range(1, radius + 1):
        if value in registers:
            continue
        if value == 1:
            program.append(["/", 0, 0, slot])
        else:
            program.append(["+", registers[value - 1], registers[1], slot])
        registers[value] = slot
        slot += 1
    if base not in registers:
        program.append(["+", registers[radius], registers[radius], slot])
        registers[base] = slot
        slot += 1
    if slot > 46:
        raise ValueError("dictionary exceeds register budget")

    def build(value):
        digits = []
        while value not in registers:
            quotient, digit = divmod(value, base)
            extra = 0
            if digit > radius:
                if (quotient + 1) * base <= limit:
                    quotient += 1
                    digit -= base
                else:
                    # Avoid overshooting the puzzle limit before subtraction.
                    extra = radius
                    digit -= radius
            digits.append((digit, extra))
            value = quotient
        source = registers[value]
        steps = []
        for digit, extra in reversed(digits):
            steps.append(["*", source, registers[base], 47])
            source = 47
            if digit:
                op = "+" if digit > 0 else "-"
                steps.append([op, source, registers[abs(digit)], 47])
            if extra:
                steps.append(["+", source, registers[extra], 47])
        return steps, source

    previous = None
    for target in sorted(targets - registers.keys()):
        direct, _ = build(target)
        if previous is not None:
            via_gap, source = build(target - previous)
            via_gap.append(["+", 46, source, 47])
            if len(via_gap) < len(direct):
                direct = via_gap
        direct[-1][3] = 46
        program.extend(direct)
        previous = target
    return program


def verify(start, targets, limit, program):
    payload = json.dumps(program, separators=(",", ":"))
    if len(program) > 4096 or len(payload.encode("utf-8")) > 131072:
        raise ValueError("program too long")
    registers = list(start) + [None] * (48 - len(start))
    covered = set(start)
    for op, i, j, dest in json.loads(payload):
        if any(type(r) is not int or not 0 <= r < 48 for r in (i, j, dest)):
            raise ValueError("bad register")
        a, b = registers[i], registers[j]
        if a is None or b is None:
            raise ValueError("undefined source")
        if op == "+":
            value = a + b
        elif op == "-":
            value = a - b
        elif op == "*":
            value = a * b
        elif op == "/" and a % b == 0:
            value = a // b
        else:
            raise ValueError("bad instruction")
        if not 1 <= value <= limit:
            raise ValueError("bad value")
        registers[dest] = value
        covered.add(value)
    if not targets <= covered:
        raise ValueError("uncovered target")
    return payload


def calibrate(row):
    start = json.loads(row["starting_values"])
    targets = set(json.loads(row["targets"]))
    limit = int(row["value_limit"])
    bound = len(targets - set(start))
    if int(row["lower_bound"]) != bound or int(row["registers"]) != 48:
        raise ValueError(row["id"])
    control = binary(start, targets)
    best = control
    method = "binary"
    if row["family"] == "tiny":
        best = tiny_bfs(start, targets, limit)
        method = "bfs"
    else:
        for radius in range(2, min(45 - len(start), limit // 2) + 1):
            trial = balanced(start, targets, limit, radius)
            if len(trial) < len(best):
                method = f"base_{2 * radius}"
                best = trial
    metrics = dict(id=row["id"], family=row["family"], tier=row["design_tier"],
                   bound=bound, binary=len(control), champion=len(best),
                   gap=len(best) - bound, saved=len(control) - len(best), method=method)
    return metrics, verify(start, targets, limit, control), verify(start, targets, limit, best)


def main():
    with Path("data/practice_puzzles.csv").open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    if {row["id"] for row in rows} != {f"practice_{i:04d}" for i in range(1, 201)} or len(rows) != 200:
        raise ValueError("practice IDs do not match")
    results = [calibrate(row) for row in rows]
    output = Path("data/practice")
    output.mkdir(exist_ok=True)
    for index, name in enumerate(("binary", "champion"), start=1):
        with (output / f"{name}.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["id", "program"])
            writer.writerows((result[0]["id"], result[index]) for result in results)
    metrics = [result[0] for result in results]
    with (output / "metrics.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(metrics[0]))
        writer.writeheader()
        writer.writerows(metrics)
    print("group n lower_bound binary champion gap saved saved_pct hit_bound")
    groups = {"overall": metrics}
    for key in ("family", "tier"):
        for label in sorted({row[key] for row in metrics}):
            groups[label] = [row for row in metrics if row[key] == label]
    for label, group in groups.items():
        totals = {key: sum(row[key] for row in group)
                  for key in ("bound", "binary", "champion", "gap", "saved")}
        rate = totals["saved"] / totals["binary"]
        print(label, len(group), *totals.values(), f"{rate:.2%}", sum(row["gap"] == 0 for row in group))


if __name__ == "__main__":
    main()
