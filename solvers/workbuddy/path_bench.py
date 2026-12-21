"""Formal 16-puzzle A/B/C equal-CPU comparison for path reconnect (R58).

A: existing R55 full-target anneal engine gc.exe (P0 and Q half time each).
B: path_reconnect restricted to values in P0 U Q.
C: path_reconnect with invented intermediate values.
20 CPU seconds per puzzle/group/seed, two seeds 5701/5702, max 8 parallel.
Local CPU only; no Kaggle submission.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

STRATA = {
    "hint48": ["scored_0992", "scored_0117", "scored_0204", "scored_0580"],
    "hintLT48": ["scored_0993", "scored_0090", "scored_0468", "scored_0373"],
    "nohint48": ["scored_0776", "scored_0133", "scored_0108", "scored_0663"],
    "nohintLT48": ["scored_0028", "scored_0769", "scored_0375", "scored_0098"],
}
PUZZLE_STRATUM = {pid: k for k, v in STRATA.items() for pid in v}
ALL_IDS = [pid for k in STRATA for pid in STRATA[k]]
SEEDS = [5701, 5702]
POOL_PATH = ROOT / "data" / "wb_r54" / "pool.json"
BASE_PATH = ROOT / "submissions" / "local-verified-124160" / "candidate.csv"


def load_base():
    from frontier import load_puzzles, read_bank
    puzzles = load_puzzles(ROOT / "data" / "puzzles.csv")
    bank = read_bank(BASE_PATH, puzzles)
    pool = json.loads(POOL_PATH.read_text())
    return puzzles, bank, pool


def pick_q(p, P0, pool, pid):
    import solvers.workbuddy.path_reconnect as m
    cands, _ = m.donor_candidates(p, P0, len(P0), pool[pid])
    q1, q2 = m.pick_donors(cands)
    return q1


def task_bc(pid, group, seed, secs):
    from frontier import replay, peak_live
    import solvers.workbuddy.path_reconnect as m
    puzzles, bank, pool = load_base()
    p = puzzles[pid]; P0 = bank[pid]; L = len(P0)
    q = pick_q(p, P0, pool, pid)
    Q = q["prog"]
    res = {"id": pid, "group": group, "seed": seed, "stratum": PUZZLE_STRATUM[pid],
           "L": L, "q_idx": q["idx"], "q_len": q["len"], "q_d": q["d"]}
    t0 = time.process_time()
    solver = m.Solver(p, P0, Q, secs, seed=seed, restrict=(group == "B"))
    solver.t0_cpu = t0
    solver.t0_wall = time.time()
    solver.deadline = t0 + secs
    best, short, transitions = solver.run_trial(max_replacements=4, width=12,
                                                max_depth=64, max_y=6, W_slack=16, max_h=6)
    cpu = time.process_time() - t0
    # collect produced programs from stats programs list
    progs = solver.stats.get("programs", [])
    produced_lens = [x["len"] for x in progs]
    try:
        replay(p, best)
        best_ok = True
    except Exception:
        best_ok = False
    res.update({
        "cpu_s": round(cpu, 3), "best_len": len(best) if best_ok else None,
        "best_ok": best_ok, "short_count": len(short), "transition_steps": len(transitions) if isinstance(transitions, list) else 0,
        "programs": len(progs), "min_produced_len": min(produced_lens) if produced_lens else None,
        "stats": {k: v for k, v in solver.stats.items() if k not in ("programs",)},
    })
    if best_ok and best is not P0:
        res["best_peak"] = peak_live(best)
        res["best_program"] = best
    return res


def task_a(pid, seed, secs):
    from frontier import replay, load_puzzles, read_bank
    puzzles = load_puzzles(ROOT / "data" / "puzzles.csv")
    bank = read_bank(BASE_PATH, puzzles)
    pool = json.loads(POOL_PATH.read_text())
    p = puzzles[pid]; P0 = bank[pid]; L = len(P0)
    q = pick_q(p, P0, pool, pid)
    Q = q["prog"]
    half = secs / 2.0
    tmpd = Path(tempfile.mkdtemp(prefix="wb_bench_a_"))
    jf = tmpd / "jobs.txt"
    with jf.open("w", encoding="utf-8") as f:
        for tag, prog in (("P", P0), ("Q", Q)):
            # per-job seed derived deterministically
            js = (seed * 1000003 + (0 if tag == "P" else 7)) % (2**31 - 1)
            print("J", pid, int(half), js, len(prog), file=f)
            for ins in prog:
                print(ins[0], ins[1], ins[2], ins[3], file=f)
    raw = tmpd / "out.txt"
    cmd = [str(ROOT / "data/engines/gc.exe"), "--puzzles", str(ROOT / "data/puzzles.csv"),
           "--best", str(BASE_PATH), "--jobs", str(jf), "--threads", "1",
           "--secs", str(int(half)), "--cyc", str(int(half)), "--rb", "0.5",
           "--cfg", str(ROOT / "data/engines/fleongg/engine/anneal.cfg"),
           "--repair", "0", "--out", str(raw)]
    t0 = time.time(); c0 = time.process_time(); os0 = os.times()
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    wall = time.time() - t0
    os1 = os.times()
    cpu = (os1.children_user + os1.children_system) - (os0.children_user + os0.children_system)
    best_len = L
    best_prog = None
    if raw.exists():
        lines = raw.read_text(encoding="utf-8", errors="replace").splitlines()
        i = 0
        while i < len(lines):
            parts = lines[i].split()
            if not parts:
                i += 1; continue
            if parts[0] == "R" and len(parts) >= 4:
                k = parts[1]; n = int(parts[3])
                prog = []
                ok = True
                for t in range(1, n + 1):
                    if i + t >= len(lines):
                        ok = False; break
                    xs = lines[i + t].split()
                    if len(xs) != 4:
                        ok = False; break
                    prog.append([xs[0], int(xs[1]), int(xs[2]), int(xs[3])])
                i += n + 1
                if not ok or k != pid:
                    continue
                try:
                    replay(p, prog)
                except Exception:
                    continue
                if len(prog) < best_len:
                    best_len = len(prog); best_prog = prog
            else:
                i += 1
    res = {"id": pid, "group": "A", "seed": seed, "stratum": PUZZLE_STRATUM[pid],
           "L": L, "q_idx": q["idx"], "q_len": q["len"], "q_d": q["d"],
           "cpu_s": round(cpu, 3), "wall_s": round(wall, 3), "best_len": best_len,
           "best_ok": True, "produced_any": best_prog is not None,
           "min_produced_len": best_len if best_prog is not None else None}
    qdir = tmpd
    if best_prog is not None:
        res["best_program"] = best_prog
    return res


def run_task(spec):
    kind = spec[0]
    if kind == "A":
        _, pid, seed, secs = spec
        return task_a(pid, seed, secs)
    _, pid, group, seed, secs = spec
    return task_bc(pid, group, seed, secs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--secs", type=float, default=20.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out-dir", default=str(ROOT / "data" / "wb_path_r58" / "bench"))
    args = ap.parse_args()
    outdir = Path(args.out_dir)
    outdir.mkdir(parents=True, exist_ok=True)
    specs = []
    for pid in ALL_IDS:
        for seed in SEEDS:
            specs.append(("A", pid, seed, args.secs))
            specs.append(("BC", pid, "B", seed, args.secs))
            specs.append(("BC", pid, "C", seed, args.secs))
    print("tasks", len(specs), "secs", args.secs, "workers", args.workers, flush=True)
    t0 = time.time()
    results = []
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(run_task, sp): sp for sp in specs}
        done = 0
        for fut in as_completed(futs):
            sp = futs[fut]
            try:
                r = fut.result()
            except Exception as exc:
                r = {"error": repr(exc), "spec": list(map(str, sp))}
            results.append(r)
            done += 1
            if done % 8 == 0 or done == len(specs):
                print("done", done, "/", len(specs), "wall", round(time.time() - t0, 1), flush=True)
    order = {"A": 0, "B": 1, "C": 2}
    results.sort(key=lambda r: (r.get("stratum", ""), r.get("id", ""), order.get(r.get("group", "A"), 9), r.get("seed", 0)))
    with (outdir / "results.jsonl").open("w", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # summary per puzzle/group best across 2 seeds
    puzzles = sorted(set(r["id"] for r in results if "id" in r))
    grid = {}
    for r in results:
        if "id" not in r:
            continue
        key = (r["id"], r["group"])
        prev = grid.get(key)
        bl = r.get("best_len")
        if prev is None or (bl is not None and (prev["best_len"] is None or bl < prev["best_len"])):
            grid[key] = {"best_len": bl, "seeds": [r["seed"]], "cpu_s": [r.get("cpu_s")],
                         "produced": r.get("produced_any", r.get("min_produced_len") is not None)}
        else:
            prev["seeds"].append(r["seed"]); prev["cpu_s"].append(r.get("cpu_s"))
            if r.get("produced_any", r.get("min_produced_len") is not None):
                prev["produced"] = True
    rows = []
    wins = {"B_vs_A": [], "C_vs_A": [], "C_vs_B": []}
    net = {"B_vs_A": 0, "C_vs_A": 0, "C_vs_B": 0}
    total_gain = 0
    for pid in ALL_IDS:
        L = grid[(pid, "A")]["best_len"]
        A = grid[(pid, "A")]["best_len"]; B = grid[(pid, "B")]["best_len"]; C = grid[(pid, "C")]["best_len"]
        m = min([x for x in (A, B, C, L) if x is not None])
        row = {"id": pid, "stratum": PUZZLE_STRATUM[pid], "L": L, "A": A, "B": B, "C": C,
               "min": m, "gain": L - m}
        total_gain += L - m
        for name, x, y in (("B_vs_A", B, A), ("C_vs_A", C, A), ("C_vs_B", C, B)):
            if x is None or y is None:
                rows_unknown = True
                continue
            if x < y:
                wins[name].append(pid); net[name] += y - x
            elif x > y:
                net[name] -= x - y
        rows.append(row)
    summary = {"secs": args.secs, "workers": args.workers, "tasks": len(specs),
               "wall_s": round(time.time() - t0, 1), "L_sum": sum(r["L"] for r in rows),
               "best_sum": sum(min(r["A"], r["B"], r["C"]) for r in rows),
               "total_gain": total_gain, "wins": wins, "net": net, "rows": rows}
    (outdir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps({k: summary[k] for k in ("L_sum", "best_sum", "total_gain", "wins", "net", "wall_s")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
