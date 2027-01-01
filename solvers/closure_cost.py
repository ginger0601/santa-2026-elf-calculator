"""Paired closure-cost search. Only neutral move admission differs between A and B."""
import argparse
import hashlib
import importlib.util
import json
import sys
import time
from collections import Counter, deque
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import frontier
import rewrite
import splice
import tail_join


def closure(puzzle, pool, preferred):
    """One acyclic derivation per reachable value, then eliminate all dead writes."""
    ready = set(puzzle["start"])
    goals = puzzle["goal"]
    graph = {}
    for v, (op, a, b) in preferred.items():
        if v in pool and a in ready and b in ready:
            ready.add(v)
            graph[v] = op, a, b
    if not goals <= ready:
        edges = list(rewrite.triples(pool))
        while not goals <= ready:
            before = len(ready)
            for v, op, a, b in edges:
                if v not in ready and a in ready and b in ready:
                    graph[v] = op, a, b
                    ready.add(v)
            if len(ready) == before:
                return None
    used = set(goals)
    for v in reversed(graph):
        if v in used:
            used.update(graph[v][1:])
    return {v: r for v, r in graph.items() if v in used}


def place(puzzle, graph, pref, expensive, stats):
    # Reordering never creates a score by itself. The destination also needs a slot.
    for mode in ("pref", "dfs", 12, 64) if expensive else ("pref", "dfs"):
        if mode in ("pref", "dfs"):
            trial = splice.schedule(puzzle, graph, {}, (), preferred=pref if mode == "pref" else ())
        else:
            trial = tail_join.repack(puzzle, graph, list(pref), mode, 0)
        if trial is None:
            continue
        frontier.replay(puzzle, trial)
        if len(trial) != len(graph) or frontier.peak_live(trial) > 48:
            raise RuntimeError("schedule length or register mismatch")
        stats["placed_" + str(mode)] += 1
        return trial
    return None


def values_at(mask, ordered):
    while mask:
        bit = mask & -mask
        yield ordered[bit.bit_length()-1]
        mask ^= bit


def neutral_cost(arm, lost):
    # Every lost target needs the sole new value in any successful repair.
    # Existing instructions are charged once in both arms.
    return max(1, lost) if arm == "A" else 1


def moves(puzzle, pool, seed):
    goals = puzzle["goal"]
    start = set(puzzle["start"])
    old = sorted(pool - start - goals)
    reach, allowed, uses = rewrite.deletion_masks(start, pool, old)
    drop = rewrite.survivors(goals, reach, (1 << len(old)) - 1)
    lost = {v: sum(not (reach[t] >> i & 1) for t in goals) for i, v in enumerate(old)}
    shortcuts = [(None, (v,)) for v in values_at(drop, old)]
    _, mult = rewrite.new_helpers(pool, puzzle["limit"])
    swaps = []
    for h, pairs in mult.items():
        mask = rewrite.rescued(h, pairs, goals, reach, allowed, uses, minimum=1)
        if not mask:
            continue
        can = list(values_at(mask, old))
        shortcuts.extend((h, pair) for pair in combinations(can, 2))
        for v in can:
            rank = hashlib.blake2s(f"{seed}/{v}/{h}".encode(), digest_size=8).digest()
            swaps.append((-lost[v], rank, h, v))
    return shortcuts, sorted(swaps)


def search(puzzle, parent, arm, cfg):
    t0 = time.process_time()
    deadline = t0 + cfg["cpu_seconds"]
    root = frozenset(frontier.replay(puzzle, parent))
    L = len(parent)
    if len(root - set(puzzle["start"])) != L:
        raise ValueError("Instance graph needed for repeated writes")
    best = parent
    queue = deque([(parent, root, 0)])
    seen = {root}
    checked = set()
    stats = Counter()
    example = None
    trace = []
    peak = frontier.peak_live(parent)

    def attempt(pool, h, removed, pref, depth, lost=None):
        nonlocal best, peak, example
        nxt = pool.difference(removed)
        if h is not None:
            nxt = nxt.union((h,))
        if nxt in seen or nxt in checked:
            stats["duplicate"] += 1
            return False
        if lost is None:
            checked.add(nxt)
        graph = closure(puzzle, nxt, pref)
        if graph is None:
            stats["incompatible"] += 1
            return False
        short = len(graph) < L
        stats["short_graphs" if short else "equal_graphs"] += 1
        trial = place(puzzle, graph, pref, short, stats)
        if trial is None:
            stats["short_unscheduled" if short else "equal_unscheduled"] += 1
            return False
        if short:
            stats["short_programs"] += 1
            if len(trial) < len(best):
                best = trial
                trace.append(dict(depth=depth, length=len(trial), peak=frontier.peak_live(trial)))
            return False
        if len(trial) != L or frontier.replay(puzzle, trial) != nxt:
            raise ValueError("neutral state changed")
        peak = min(peak, frontier.peak_live(trial))
        seen.add(nxt)
        queue.append((trial, nxt, depth+1))
        stats["admitted"] += 1
        if lost is not None and lost > 1:
            stats["shared_admitted"] += 1
            if example is None:
                example = dict(removed=removed[0], added=h, goals=lost,
                               actual=len(trial), peak=frontier.peak_live(trial))
        return True

    stop = "exhausted"
    while queue:
        if stats["states"] >= cfg["max_states"]:
            stop = "states"
            break
        if time.process_time() >= deadline:
            stop = "cpu"
            break
        program, pool, depth = queue.popleft()
        pref = splice.recipes(puzzle, program)
        shortcuts, swaps = moves(puzzle, pool, cfg["seed"] + depth)
        stats["states"] += 1
        stats["depth_" + str(depth)] += 1
        stats["direct"] += sum(h is None for h, _ in shortcuts)
        stats["pair_proposals"] += sum(h is not None for h, _ in shortcuts)
        stats["neutral_proposals"] += len(swaps)
        stats["shared_proposals"] += sum(n < -1 for n, *_ in swaps)
        if depth == 0:
            stats["root_swaps"] = len(swaps)
            stats["root_shared"] = stats["shared_proposals"]
            stats["root_cuts"] = len(shortcuts)
        for h, removed in shortcuts:
            if time.process_time() >= deadline:
                stop = "cpu"
                break
            attempt(pool, h, removed, pref, depth)
        if stop == "cpu":
            break
        if depth == cfg["depth"] or stats["states"] + len(queue) >= cfg["max_states"]:
            continue
        added = 0
        for minus_lost, _, h, v in swaps:
            if time.process_time() >= deadline:
                stop = "cpu"
                break
            if neutral_cost(arm, -minus_lost) > 1:
                stats["rejected_cost"] += 1
                continue
            added += int(attempt(pool, h, (v,), pref, depth, -minus_lost))
            if added >= cfg["fanout"] or stats["states"] + len(queue) >= cfg["max_states"]:
                break
        if stop == "cpu":
            break
    if stop == "exhausted" and stats["states"] == cfg["max_states"]:
        stop = "states"
    elif stop == "exhausted":
        stop = "queue_empty"
    result = dict(arm=arm, cpu_s=round(time.process_time()-t0, 4), stop=stop,
                  stats=dict(stats), best=len(best), best_peak=frontier.peak_live(best),
                  min_equal_peak=peak, example=example, improvements=trace)
    return result, best


def pair(job):
    row, puzzle, parent, cfg = job
    result = dict(row)
    winner = parent
    for arm in ("A", "B"):
        result[arm], cand = search(puzzle, parent, arm, cfg)
        if len(cand) < len(winner):
            winner = cand
    for metric in ("root_cuts", "root_swaps", "root_shared"):
        if result["A"]["stats"][metric] != result["B"]["stats"][metric]:
            raise RuntimeError("unequal root proposals")
    return result, winner


def main():
    parser = argparse.ArgumentParser()
    for name in ("base", "puzzles", "verify", "out"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--design", type=Path, default=ROOT / "work/CLOSURE_1224_DESIGN.json")
    args = parser.parse_args()
    cfg = json.loads(args.design.read_text(encoding="utf-8"))
    for attr, tag in (("base", "parent"), ("puzzles", "puzzles"), ("verify", "verify")):
        if frontier.digest(getattr(args, attr)) != cfg[tag+"_sha256"]:
            raise ValueError("input mismatch: " + attr)
    spec = importlib.util.spec_from_file_location("verifier", args.verify)
    verify = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(verify)
    puzzles = frontier.load_puzzles(args.puzzles)
    vps = verify.load_puzzles(str(args.puzzles))

    def checked(path):
        bank = frontier.read_bank(path, puzzles)
        ok, score, msg = verify.verify_submission(vps, str(path))
        if not ok or score != frontier.total(bank):
            raise RuntimeError(msg)
        return bank

    base = checked(args.base)
    selected = cfg["rows"]
    if len({r["id"] for r in selected}) != 24 or len(selected) != 24 or frontier.total(base) != cfg["score"]:
        raise ValueError("invalid design")
    jobs = []
    for row in selected:
        key = row["id"]
        p = base[key]
        if (len(p), frontier.peak_live(p)) != (row["L"], row["peak"]):
            raise ValueError(key)
        jobs.append((row, puzzles[key], p, cfg))
    out = args.out
    out.mkdir(parents=True, exist_ok=False)
    t0 = time.monotonic()
    merged = dict(base)
    rows = []
    with ProcessPoolExecutor(max_workers=cfg["workers"]) as pool:
        for r, winner in pool.map(pair, jobs):
            rows.append(r)
            key = r["id"]
            if len(winner) < len(merged[key]):
                merged[key] = winner
            print(key, [(x["stats"]["states"], x["best"], x["cpu_s"]) for x in (r["A"],r["B"])], flush=True)
            (out / (key+".json")).write_text(json.dumps(r, indent=1)+"\n", encoding="utf-8")
    if merged == base:
        (out/"candidate.csv").write_bytes(args.base.read_bytes())
    else:
        frontier.write_bank(out/"candidate.csv", merged)
    final = checked(out/"candidate.csv")
    if final != merged or any(len(final[k]) > len(base[k]) for k in base):
        raise RuntimeError("merge regression")
    report = dict(design_sha256=frontier.digest(args.design), source_sha256=frontier.digest(Path(__file__)),
                  parent=cfg["score"], score=frontier.total(final), rows_verified=len(final),
                  candidate_sha256=frontier.digest(out/"candidate.csv"), workers=cfg["workers"],
                  wall_s=round(time.monotonic()-t0, 3), results=rows)
    (out/"results.json").write_text(json.dumps(report, indent=1)+"\n", encoding="utf-8")
    print("verified", report["score"], report["wall_s"], flush=True)


if __name__ == "__main__":
    main()
