"""Explain failed double removals for the two rows with proposals. No leaderboard actions."""
from collections import Counter, defaultdict
from pathlib import Path
from unittest.mock import patch
import argparse
import json
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import closure_cost as cc
import frontier
import rewrite


def fixed_point(starts, edges):
    ready = set(starts)
    while True:
        before = len(ready)
        for v, op, a, b in edges:
            if a in ready and b in ready:
                ready.add(v)
        if before == len(ready):
            return ready


def explain(p, pool, h, drops):
    old = set(pool)
    goals = p["goal"]
    start = set(p["start"])
    trial = (old - set(drops)) | {h}
    # Use an independent forward scan rather than the search's incremental masks.
    edges = list(rewrite.triples(trial))
    ready = fixed_point(start, edges)
    missing = goals - ready
    if not missing:
        raise AssertionError("the proposed joint repair is in fact feasible")
    for v in drops:
        if not goals <= fixed_point(start, list(rewrite.triples((old - {v}) | {h}))):
            raise AssertionError("a single removal was already impossible")
    # Necessary test: can one more fresh value even cross this cut? It must first
    # be made from ready, then be used to derive a blocked value. No scheduling here.
    _, helpers = rewrite.new_helpers(trial, p["limit"])
    blocked = trial - ready
    bridges = set()
    recovered = 0
    prunable = 0
    for z, pairs in helpers.items():
        if z in drops or not any(a in ready and b in ready for a, b in pairs):
            continue
        if (z+z not in blocked and z*z not in blocked and
                not any((a in ready and b in blocked) or (b in ready and a in blocked) for a,b in pairs)):
            continue
        bridges.add(z)
        augmented = trial | {z}
        r = fixed_point(start, list(rewrite.triples(augmented)))
        if goals <= r:
            recovered += 1
            # Equal length before the third removal. Do not treat this as a saved step.
            optional = sorted((r & old) - start - goals)
            reach, _, _ = rewrite.deletion_masks(start, r, optional)
            mask = rewrite.survivors(goals, reach, (1 << len(optional)) - 1)
            if mask or (old - set(drops) - r):
                prunable += 1
    return (len(missing), min(missing), len(blocked), h in ready, len(bridges), recovered, prunable)


def main():
    parser = argparse.ArgumentParser()
    for x in ("base", "puzzles", "results", "out"):
        parser.add_argument("--"+x, required=True, type=Path)
    a = parser.parse_args()
    design = cc.ROOT/"work/CLOSURE_1224_DESIGN.json"
    cfg = json.loads(design.read_text())
    run = json.loads(a.results.read_text())
    if (run["design_sha256"] != frontier.digest(design) or frontier.digest(a.base) != cfg["parent_sha256"]
            or frontier.digest(a.puzzles) != cfg["puzzles_sha256"]):
        raise ValueError("mismatched design")
    pz = frontier.load_puzzles(a.puzzles)
    bank = frontier.read_bank(a.base, pz)
    t0 = time.process_time()
    cache = {}
    counts = defaultdict(Counter)
    moves = cc.moves

    def log_moves(p, pool, seed):
        candidates, swaps = moves(p, pool, seed)
        for h, drops in candidates:
            if h is None:
                raise ValueError("expected pairs only")
            key = (p["id"], pool, h, drops)
            if key not in cache:
                cache[key] = explain(p, pool, h, drops)
            counts[(p["id"], arm, h, drops)][cache[key]] += 1
        return candidates, swaps

    with patch.object(cc, "moves", log_moves):
        for row in run["results"]:
            k = row["id"]
            for arm in ("A", "B"):
                if not row[arm]["stats"]["pair_proposals"]:
                    continue
                again, _ = cc.search(pz[k], bank[k], arm, cfg)
                if again["stats"] != row[arm]["stats"]:
                    raise ValueError("nondeterministic search " + k)
    rows = []
    for (k, arm, h, drops), outcomes in counts.items():
        for (miss, sample, n, built, bridges, recovered, removable), times in outcomes.items():
            rows.append(dict(id=k, arm=arm, added=h, removed=drops, occurrences=times, missing=miss,
                             first_missing=sample, blocked=n, built=built, bridge_count=bridges,
                             restored=recovered, third_drop_possible=removable))
    result = dict(replay_cpu_s=round(time.process_time()-t0, 3), distinct_pools=len(cache), details=rows)
    a.out.write_text(json.dumps(result, indent=1)+"\n")
    print("pools", len(cache), "patterns", len(rows), "cpu", result["replay_cpu_s"])


if __name__ == "__main__":
    main()
