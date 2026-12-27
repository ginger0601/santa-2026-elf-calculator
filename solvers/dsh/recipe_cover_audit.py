"""Recipe-graph minimum value-set cover optimistic audit (Muse 8118191281, 2026-12-28 00:00).

Pool: ghazarosbarseghyan91/santa-2026-program-pool pool.json (24 programs per puzzle,
1000 puzzles) + current 123,651 candidate.  Union all per-puzzle recipes; greedily
minimise the non-start value set covering all goals (a valid backward cover using
recipes from the union is a virtual-best candidate; not a solver, <=90 CPU s).
If virtual best >= current total -> no optimistic gain -> stop, no pilot.
If gain > 0 -> bounded small control (synthetic positive first; verify strict shorter).
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import defaultdict
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier

POOL = Path(r'D:\space\codex\data\wb_r122\datasets\ghazarosbarseghyan91__santa-2026-program-pool\pool.json')
BASE = REPO / 'submissions' / 'local-verified-123651' / 'candidate.csv'
CUR_TOTAL = 123651
CPU_CAP = 90.0


def program_recipes(p, prog, rec):
    ns = len(p['start']); regv = list(p['start']) + [None] * (48 - ns)
    for op, a, b, d in prog:
        x, y = regv[a], regv[b]
        v = {'+': x + y, '-': x - y, '*': x * y, '/': x // y if y else -1}[op]
        rec[v].add((op, x, y)); regv[d] = v


def greedy_cover(p, rec):
    starts = set(p['start']); goals = set(p['goal'])
    selected = set(); needed = set(goals); chosen = {}
    # reachability check and iterative backward cover
    while needed - starts - selected:
        cand = []
        for v in needed - starts - selected:
            best = None; bestcost = 999
            for op, a, b in rec.get(v, ()):
                if a == v or b == v: continue
                newops = (0 if a in starts or a in selected or a == v else 1) + (0 if b in starts or b in selected or b == v else 1)
                if newops < bestcost:
                    bestcost = newops; best = (op, a, b)
            if best is not None:
                cand.append((bestcost, v, best))
        if not cand:
            return None
        cand.sort(key=lambda z: (z[0], z[1]))
        cost, v, recipe = cand[0]
        selected.add(v); chosen[v] = recipe
        op, a, b = recipe
        if a not in starts: needed.add(a)
        if b not in starts: needed.add(b)
    return {'len': len(selected), 'selected': sorted(selected), 'chosen': {str(k): list(v) for k, v in chosen.items()}}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--cpu', type=float, default=CPU_CAP)
    a = ap.parse_args()
    t0 = time.process_time()
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv'); bank = frontier.read_bank(BASE, pz)
    pool = json.load(open(POOL, encoding='utf-8'))
    rows = []; total = 0; missing = 0; maxgain = 0
    for pid in sorted(pz):
        if time.process_time() - t0 > a.cpu:
            print('CPU deadline at', pid, flush=True); break
        p = pz[pid]; rec = defaultdict(set)
        for prog in pool.get(pid, []):
            try: program_recipes(p, prog, rec)
            except Exception: pass
        try: program_recipes(p, bank[pid], rec)
        except Exception: pass
        r = greedy_cover(p, rec)
        if r is None:
            missing += 1; rows.append({'id': pid, 'cover': None, 'cur': len(bank[pid])}); continue
        total += r['len']; gain = len(bank[pid]) - r['len']; maxgain = max(maxgain, gain)
        rows.append({'id': pid, 'cover': r['len'], 'cur': len(bank[pid]), 'gain': gain,
                     'selected': r['selected'], 'chosen': r['chosen']})
    out = {'pool': str(POOL), 'current_total': CUR_TOTAL, 'covered_puzzles': len(rows) - missing,
           'missing_puzzles': missing, 'virtual_best_sum': total, 'gain': CUR_TOTAL - total,
           'max_single_gain': maxgain, 'cpu_s': round(time.process_time() - t0, 2), 'rows': rows}
    Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('AUDIT', json.dumps({k: out[k] for k in ('covered_puzzles', 'missing_puzzles', 'virtual_best_sum', 'gain', 'max_single_gain', 'cpu_s')}), flush=True)


if __name__ == '__main__':
    main()
