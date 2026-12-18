"""Run one bounded batch using fleongg's Santa 2026 slow-cooling engine."""

import argparse
import json
import random
import subprocess
import sys
from pathlib import Path

from frontier import digest, load_puzzles, peak_live, read_bank, replay, write_bank


def select_ids(puzzles, best, previous, donor, seed):
    active, pressure, rest = [], [], []
    for key, program in best.items():
        puzzle = puzzles[key]
        gap = len(program) - len(puzzle["goal"])
        if not gap or puzzle["limit"] <= 16:
            continue
        live = peak_live(program)
        fresh = len(previous[key]) - len(program)
        variant = (len(donor[key]) == len(program) and donor[key] != program
                   and replay(puzzle, donor[key]) != replay(puzzle, program))
        if live >= 47:
            pressure.append((-max(0, fresh), -gap, key))
        elif fresh > 0 or variant:
            active.append((-fresh, -gap, key))
        else:
            rest.append(key)
    # Interleave 12 recent/alternative, 5 high-pressure and 3 exploratory jobs per 20.
    rng = random.Random(seed)
    rng.shuffle(rest)
    queues = [[r[-1] for r in sorted(active)], [r[-1] for r in sorted(pressure)], rest]
    ordered = []
    while any(queues):
        for queue, quota in zip(queues, (12, 5, 3)):
            ordered.extend(queue[:quota])
            del queue[:quota]
    return ordered


def collect(path, puzzles, selected):
    results = {}
    reported = set()
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            fields = line.split()
            if len(fields) < 3 or fields[1] not in selected:
                raise ValueError(f"Unexpected engine result: {line[:70]}")
            if fields[0] == "V":
                if int(fields[2]) != len(fields) - 3:
                    raise ValueError("Truncated value set")
                reported.add(fields[1])
                continue  # Unscheduled value set.
            tag, key, start_length, n = fields
            if tag != "R" or int(start_length) != len(selected[key]) or not 0 <= int(n) <= 4096:
                raise ValueError(f"Bad engine header: {line[:70]}")
            program = []
            for _ in range(int(n)):
                op, i, j, dest = next(stream).split()
                program.append([op, int(i), int(j), int(dest)])
            replay(puzzles[key], program)
            reported.add(key)
            if key not in results or len(program) < len(results[key]):
                results[key] = program
    if reported != selected.keys():
        raise ValueError(f"Missing engine output for {sorted(selected.keys() - reported)}")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("out", type=Path, help="New local directory for this batch")
    parser.add_argument("--puzzles", type=Path, default=Path("data/puzzles.csv"))
    parser.add_argument("--engine", type=Path, default=Path("data/engines/gc.exe"))
    parser.add_argument("--config", type=Path, default=Path("data/engines/fleongg/engine/anneal.cfg"))
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--donor", type=Path, help="Alternative equal-length starts")
    parser.add_argument("--ids", nargs="+", help="Explicit IDs override the automatic queue")
    parser.add_argument("--count", type=int, default=20)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--seconds", type=int, default=150)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--seed", type=int, default=121900)
    args = parser.parse_args()
    if min(args.count, args.seconds, args.threads, args.seed) < 1 or args.offset < 0:
        parser.error("Provide positive budgets and a nonnegative offset")
    puzzles = load_puzzles(args.puzzles)
    best = read_bank(args.base, puzzles)
    previous = read_bank(args.previous, puzzles) if args.previous else best
    donor = read_bank(args.donor, puzzles) if args.donor else best
    ids = args.ids
    if ids is None:
        queue = select_ids(puzzles, best, previous, donor, args.seed)
        ids = queue[args.offset:args.offset + args.count]
    if not ids or len(set(ids)) != len(ids) or not set(ids) <= puzzles.keys():
        parser.error("Missing, duplicate or unknown job IDs")
    selected = {}
    for key in ids:
        program = best[key]
        if len(donor[key]) == len(program):
            program = donor[key]
        if len(program) + len(puzzles[key]["start"]) >= 500:
            raise ValueError(f"{key}: seed exceeds the engine's working capacity")
        selected[key] = program

    out = args.out
    out.mkdir(parents=True, exist_ok=False)
    jobs = out / "jobs.txt"
    raw = out / "results.txt"
    command = [str(args.engine.resolve()), "--puzzles", str(args.puzzles), "--best", str(args.base),
               "--jobs", str(jobs), "--threads", str(args.threads), "--secs", str(args.seconds),
               "--cyc", str(args.seconds), "--rb", "0.5", "--cfg", str(args.config),
               "--repair", "6", "--out", str(raw)]
    inputs = [args.base, args.previous, args.donor, args.puzzles, args.engine, args.config]
    hashes = {str(path): digest(path) for path in inputs if path}
    with jobs.open("x", encoding="utf-8") as stream:
        for key, program in selected.items():
            seed = args.seed + int(key.split("_")[-1])
            print("J", key, args.seconds, seed, len(program), file=stream)
            for instruction in program:
                print(*instruction, file=stream)
    (out / "manifest.json").write_text(json.dumps(
        {"sha256": hashes, "command": command, "ids": ids, "seed": args.seed}, indent=2), encoding="utf-8")
    with (out / "run.log").open("x", encoding="utf-8") as log:
        subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True)
    if any(digest(Path(path)) != value for path, value in hashes.items()):
        raise RuntimeError("Inputs changed. Recheck the raw output against the latest baseline.")
    results = collect(raw, puzzles, selected)
    print(f"{len(ids)} jobs, {len(results)} replayed programs", flush=True)
    if not results:
        print("Only unscheduled sets returned. No change to the baseline.")
        return
    patch = out / "replayed.csv"
    write_bank(patch, results)
    subprocess.run([sys.executable, str(Path(__file__).with_name("frontier.py")), str(args.base),
                    "--puzzles", str(args.puzzles), "--patch", str(patch), "--out", str(out / "merge")],
                   check=True)


if __name__ == "__main__":
    main()
