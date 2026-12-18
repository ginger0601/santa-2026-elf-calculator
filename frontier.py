"""Exact local replay and strictly improving per-puzzle merge for Santa 2026."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


def load_puzzles(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream, strict=True))
    prefix, n = ("practice", 200) if "lower_bound" in rows[0] else ("scored", 1000)
    puzzles = {r["id"]: r for r in rows}
    if len(rows) != n or set(puzzles) != {f"{prefix}_{i:04d}" for i in range(1, n + 1)}:
        raise ValueError("Puzzle ID mismatch")
    for row in rows:
        row["start"] = json.loads(row["starting_values"])
        row["goal"] = set(json.loads(row["targets"])) - set(row["start"])
        row["limit"] = int(row["value_limit"])
        if int(row["registers"]) != 48 or int(row.get("lower_bound", len(row["goal"]))) != len(row["goal"]):
            raise ValueError(row["id"])
    return puzzles


def replay(puzzle, program):
    if type(program) is not list or len(program) > 4096:
        raise ValueError("invalid program or instruction count")
    registers = puzzle["start"] + [None] * (48 - len(puzzle["start"]))
    values = set(puzzle["start"])
    for pc, instruction in enumerate(program):
        if type(instruction) is not list or len(instruction) != 4:
            raise ValueError(f"step {pc}: expected 4 fields")
        op, i, j, dest = instruction
        if any(type(r) is not int or not 0 <= r < 48 for r in (i, j, dest)):
            raise ValueError(f"step {pc}: invalid index")
        a, b = registers[i], registers[j]
        if a is None or b is None:
            raise ValueError(f"step {pc}: undefined source")
        if op == "+":
            value = a + b
        elif op == "*":
            value = a * b
        elif op == "-" and a > b:
            value = a - b
        elif op == "/" and a % b == 0:
            value = a // b
        else:
            raise ValueError(f"step {pc}: illegal operation")
        if not 1 <= value <= puzzle["limit"]:
            raise ValueError(f"step {pc}: result out of range")
        registers[dest] = value
        values.add(value)
    if puzzle["goal"] - values:
        raise ValueError("uncovered targets")
    return values


def read_bank(path, puzzles, *, partial=False):
    programs = {}
    csv.field_size_limit(1 << 20)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != ["id", "program"]:
            raise ValueError(f"{path}: expected id,program")
        for key, cell in reader:
            if key not in puzzles or key in programs or len(cell.encode("utf-8")) > 131072:
                raise ValueError(f"{path}: invalid ID or cell size at {key}")
            try:
                program = json.loads(cell)
                replay(puzzles[key], program)
            except ValueError as exc:
                raise ValueError(f"{path}: {key}: {exc}") from exc
            programs[key] = program
    if not programs or (not partial and programs.keys() != puzzles.keys()):
        raise ValueError(f"{path}: incomplete bank")
    return programs


def peak_live(program):
    # Include the destination even when its target is never read again.
    live = set()
    peak = 0
    for _, i, j, dest in reversed(program):
        peak = max(peak, len(live | {dest}))
        live.discard(dest)
        live.update((i, j))
        peak = max(peak, len(live))
    return peak


def total(bank):
    return sum(map(len, bank.values()))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_bank(path, bank):
    with path.open("x", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["id", "program"])
        for key, program in sorted(bank.items()):
            writer.writerow([key, json.dumps(program, separators=(",", ":"))])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("candidates", nargs="*", type=Path, help="Complete CSVs")
    parser.add_argument("--patch", action="append", type=Path, default=[], help="Sparse CSV")
    parser.add_argument("--puzzles", type=Path, default=Path("data/puzzles.csv"))
    parser.add_argument("--out", type=Path, help="New directory for audit and any improvement")
    args = parser.parse_args()
    puzzles = load_puzzles(args.puzzles)
    base = read_bank(args.base, puzzles)
    best = base.copy()
    sources = dict.fromkeys(base, str(args.base))
    print(f"base {args.base} n={len(base)} cv={total(base)} sha256={digest(args.base)}")
    for path in args.candidates + args.patch:
        challenger = read_bank(path, puzzles, partial=path in args.patch)
        wins = losses = saved = 0
        for key, program in challenger.items():
            wins += len(program) < len(base[key])
            losses += len(program) > len(base[key])
            if len(program) < len(best[key]):
                saved += len(best[key]) - len(program)
                best[key] = program
                sources[key] = str(path)
        print(f"{path} n={len(challenger)} length={total(challenger)} vs_base={wins}W/{losses}L "
              f"incremental_saved={saved} sha256={digest(path)}")
    gain = total(base) - total(best)
    print(f"merged={total(best)} saved={gain} changed={sum(best[k] != base[k] for k in base)}")
    if args.out is None:
        return
    args.out.mkdir(parents=True, exist_ok=False)
    with (args.out / "audit.csv").open("x", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["id", "before", "after", "saved", "bound", "gap", "peak_live", "source"])
        for key in sorted(best):
            before, after = len(base[key]), len(best[key])
            bound = len(puzzles[key]["goal"])
            writer.writerow([key, before, after, before - after, bound, after - bound,
                             peak_live(best[key]), sources[key]])
    if gain > 0:
        path = args.out / "candidate.csv"
        write_bank(path, best)
        verified = read_bank(path, puzzles)
        if verified != best or total(verified) >= total(base):
            raise ValueError("merged CSV failed verification")
        print(f"verified {path} n={len(verified)} cv={total(verified)} sha256={digest(path)}")


if __name__ == "__main__":
    main()
