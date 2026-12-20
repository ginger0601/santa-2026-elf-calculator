"""Run a bounded, resumable focus batch on one puzzle before promoting the method.

Uses fleongg's slow-cooling engine and goodpjw2008's Triwalk binaries.
All program inputs and outputs stay local. No network or submission operations.
"""
import argparse
import csv
from datetime import datetime, timezone
import json
import os
import random
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import monotonic

from frontier import digest, load_puzzles, peak_live, read_bank, replay, total, write_bank

FOCUS = "scored_0870"
FOLLOW = ["scored_" + x for x in ("0373", "0251", "0527", "0729", "0992")]
PLANS = (
    ("shrink", "deep=1 h=1 M=256 shi=0.85 slo=0.008 shr=0.08"),
    ("tri", ""),
    ("halving", "deep=1 h=1 M=320 plan=1 n=4 rhs=0.55 shi=1.3 slo=0.01 shr=0.06 t3=6"),
    ("chain", "deep=1 h=1 M=200 plan=2 cf=0.4 cl=0.15 rhs=0.25 shi=1 slo=0.015 shr=0.10"),
    ("tri", ""),
    ("wide", "deep=1 h=1 M=384 shi=2.25 slo=0.01 shr=0.04 t3=8 pref=1 g=0.35"),
)


def save(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, separators=(",", ":")), encoding="utf8")
    tmp.replace(path)


def baseline(initial, puzzles):
    # WorkBuddy can advance the parent during a run. Validate the file itself.
    bank = read_bank(initial, puzzles)
    best = total(bank)
    choices = []
    for f in initial.parent.parent.glob("local-verified-*/candidate.csv"):
        match = re.fullmatch(r"local-verified-(\d+)", f.parent.name)
        if match and int(match[1]) < best:
            choices.append((int(match[1]), f))
    for n, f in sorted(choices):
        try:
            other = read_bank(f, puzzles)
        except (ValueError, OSError, csv.Error):
            continue
        if total(other) == n:
            return f, other
    return initial, bank


def bank_for(puzzle, reference, inputs):
    # Preserve diversity of interior values, not permutations of the same DAG.
    seen = {}
    for r in [reference] + inputs:
        if len(r) != len(reference):
            continue
        signature = frozenset(replay(puzzle, r))
        if signature not in seen or peak_live(r) < peak_live(seen[signature]):
            seen[signature] = r
    distinct = list(seen.values())
    return distinct[:20] + distinct[max(20, len(distinct)-60):]


def search(args, path, puzzle, parent, seeds, seconds, first_seed, method):
    key = puzzle["id"]
    mode, cfg = method
    jobs = []
    for i, program in enumerate(seeds):
        jobs.append((first_seed+i, program))
    header = [key, len(puzzle["start"]), *puzzle["start"], len(puzzle["goal"]),
              *sorted(puzzle["goal"]), puzzle["limit"], 48]
    options = dict(creationflags=getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0),
                   check=True, text=True, timeout=seconds * 3 + 120)
    out = path / key
    out.mkdir(exist_ok=True)
    if mode == "tri":
        def run(job):
            seed, program = job
            cmd = [str(args.engines / "tw.exe"), "--time", str(seconds),
                   "--seed", str(seed), "--T", str((0.13, 0.22, 0.37)[seed % 3]),
                   "--cap", "3", "--rb", "0.6", "--deep", "0.5",
                   "--cycles", "2", "--reset", str(max(5, seconds//5))]
            data = "P " + " ".join(map(str, [*header, len(program)])) + "\n"
            data += "".join(" ".join(map(str, row)) + "\n" for row in program)
            result = subprocess.run(cmd, input=data, capture_output=True, **options)
            (out / f"{seed}.log").write_text(result.stderr, encoding="utf8")
            return result.stdout
        with ThreadPoolExecutor(max_workers=len(jobs)) as executor:
            raw = "".join(executor.map(run, jobs))
    else:
        config, tasks, result = out/"engine.cfg", out/"jobs.txt", out/"results.txt"
        config.write_text(f"{mode} {cfg}\n", encoding="utf8")
        with tasks.open("x", encoding="utf8") as stream:
            for seed, program in jobs:
                print("J", key, seconds, seed, len(program), file=stream)
                for ins in program:
                    print(*ins, file=stream)
        cmd = [str(args.engines / "gc.exe"), "--puzzles", str(args.puzzles),
               "--best", str(parent), "--jobs", str(tasks), "--threads", str(len(jobs)),
               "--secs", str(seconds), "--cyc", str(seconds), "--rb", "0.55",
               "--cfg", str(config), "--repair", "12", "--out", str(result)]
        with (out/"engine.log").open("x", encoding="utf8") as log:
            subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, **options)
        raw = result.read_text(encoding="utf8")
    found = []
    counts = Counter()
    stream = iter(raw.splitlines())
    for line in stream:
        h = line.split()
        if not h:
            continue
        if h[1] != key:
            raise ValueError("Wrong puzzle returned")
        if h[0] == "V" and mode != "tri":
            counts["value_set"] += 1
            continue
        if len(h) != 4 or h[0] not in ("R", "V") or not 1 <= int(h[3]) <= 4096:
            raise ValueError("Bad engine output")
        r = []
        for _ in range(int(h[3])):
            op, a, b, c = next(stream).split()
            r.append([op, int(a), int(b), int(c)])
        replay(puzzle, r)
        found.append(r)
        counts[str(len(r))] += 1
    counts["missing"] = len(jobs) - len(found) - counts["value_set"]
    if mode != "tri" and counts["missing"]:
        raise ValueError("Incomplete slow-cooling batch")
    save(out/"replayed.json", {key:found})
    save(out/"batch.json", dict(method=mode, seconds=seconds, seed=first_seed,
                                starts=len(jobs), counts=counts))
    return found


def verify(args, path, parent, bank, changes, puzzles):
    candidate = dict(bank)
    for key, prog in changes.items():
        if len(prog) < len(candidate[key]):
            candidate[key] = prog
    wins = {k:[len(bank[k]), len(v)] for k,v in candidate.items() if len(v)<len(bank[k])}
    if not wins:
        return None
    path.mkdir(exist_ok=True)
    file = path/"candidate.csv"
    temp = path/"new.csv"
    if temp.exists():
        raise RuntimeError("Inspect partial output before retrying")
    write_bank(temp, candidate)
    temp.replace(file)
    checked = read_bank(file, puzzles)
    saved = sum(a-b for a,b in wins.values())
    if checked != candidate or total(checked) != total(bank)-saved:
        raise ValueError("Frontier replay mismatch")
    result = subprocess.run([sys.executable, str(args.verify), "verify", "--submission",
                             str(file), "--puzzles", str(args.puzzles)], check=True,
                            text=True, capture_output=True, timeout=90)
    report = json.loads(result.stdout)
    if not report["valid"] or report["rows"] != 1000 or report["total_instructions"] != total(checked):
        raise ValueError("Independent replay mismatch")
    save(path/"verify.json", report)
    write_bank(temp, {k:checked[k] for k in wins})
    temp.replace(path/"patch.csv")
    summary = dict(parent=digest(parent), before=total(bank), after=total(checked),
                   wins=wins, sha256=digest(file), rows=1000, verified=True)
    save(path/"result.json", summary)
    return summary


def promote(args, puzzles, pilot):
    """Resume an interrupted follow-up without rerunning the successful pilot."""
    ix = pilot["batch"]
    path = args.out / f"{ix:06d}"
    src = path/"pilot"/"candidate.csv"
    if digest(src) != pilot["sha256"] or not pilot["verified"]:
        raise ValueError("Pilot fingerprint mismatch")
    accepted = read_bank(src, puzzles)[FOCUS]
    if len(accepted) > 186 or FOCUS not in pilot["wins"]:
        raise ValueError("The pilot did not pass the focus gate")
    changes = {FOCUS:accepted}
    parent, bank = baseline(args.base, puzzles)
    method = PLANS[ix % len(PLANS)]
    for j, key in enumerate(FOLLOW):
        if (args.out/"STOP").exists():
            return
        record = path/key/"replayed.json"
        if record.exists():
            candidates = json.loads(record.read_bytes())[key]
            for candidate in candidates:
                replay(puzzles[key], candidate)
        else:
            candidates = search(args, path, puzzles[key], parent, [bank[key]]*args.threads,
                                min(120, args.seconds), 10871000+100*ix+1000*j, method)
        changes[key] = min([bank[key]]+candidates, key=len)
    parent, bank = baseline(parent,puzzles)
    result = verify(args, path/"merged", parent, bank, changes, puzzles)
    if result:
        save(args.out/"signal.json",dict(result,batch=ix,method=method[0]))
    else:
        # A concurrently verified parent can absorb all gains.
        (args.out/"pilot.json").replace(path/"superseded.json")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("base", type=Path)
    p.add_argument("pool", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--verify", type=Path, required=True)
    p.add_argument("--puzzles", type=Path, default=Path("data/puzzles.csv"))
    p.add_argument("--engines", type=Path, default=Path("data/engines"))
    p.add_argument("--seconds", type=int, default=300)
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--batches", type=int, default=1)
    p.add_argument("--until", type=datetime.fromisoformat, help="Optional UTC deadline, including +00:00")
    args = p.parse_args()
    if min(args.seconds, args.batches, args.threads) < 1:
        p.error("Positive budgets required")
    if args.until and not args.until.tzinfo:
        p.error("Include a timezone offset in --until")
    args.out.mkdir(parents=True, exist_ok=True)
    if (args.out/"signal.json").exists() or (args.out/"STOP").exists():
        return
    if args.until and datetime.now(timezone.utc) >= args.until:
        return
    puzzles = load_puzzles(args.puzzles)
    if not args.verify.is_file():
        p.error("Missing independent verifier")
    if (args.out/"pilot.json").exists():
        promote(args, puzzles, json.loads((args.out/"pilot.json").read_bytes()))
        return
    archive = args.out/"archive.json"
    available = json.loads((archive if archive.exists() else args.pool).read_bytes())[FOCUS]
    n = 1 + max((int(f.name) for f in args.out.iterdir() if f.is_dir() and f.name.isdigit()), default=-1)
    for ix in range(n, n+args.batches):
        if (args.out/"STOP").exists():
            break
        if args.until and datetime.now(timezone.utc) >= args.until:
            break
        start = monotonic()
        parent, bank = baseline(args.base, puzzles)
        current = bank[FOCUS]
        if len(current) < 187:
            save(args.out/"rebase.json", dict(parent=digest(parent), cv=total(bank),
                                               external_focus_length=len(current)))
        need = min(186, len(current)-1)
        available = bank_for(puzzles[FOCUS], current, available)
        seed = 871000 + 100*ix
        method = PLANS[ix % len(PLANS)]
        rnd = random.Random(seed)
        seeds = [current] + rnd.sample(available, min(len(available), args.threads-1))
        while len(seeds) < args.threads:
            seeds.append(rnd.choice(available))
        path = args.out / f"{ix:06d}"
        path.mkdir()
        save(path/"starts.json", {FOCUS:seeds})
        results = search(args,path,puzzles[FOCUS],parent,seeds,args.seconds,seed,method)
        best = min([current]+results,key=len)
        available = bank_for(puzzles[FOCUS],current,available+results)
        save(archive, {FOCUS:available})
        status = dict(batch=ix, method=method[0], parent=digest(parent), cv=total(bank),
                      before=len(current), best=len(best), starts=len(seeds), variants=len(available),
                      seconds=round(monotonic()-start,2))
        save(path/"status.json", status)
        save(args.out/"latest.json",status)
        print(json.dumps(status),flush=True)
        if len(best)>need:
            continue
        changes = {FOCUS:best}
        parent, bank = baseline(parent,puzzles)
        pilot = verify(args, path/"pilot",parent,bank,changes,puzzles)
        if not pilot:
            continue
        pilot.update(batch=ix,method=method[0])
        save(args.out/"pilot.json",pilot)
        promote(args,puzzles,pilot)
        break


if __name__ == "__main__":
    main()
