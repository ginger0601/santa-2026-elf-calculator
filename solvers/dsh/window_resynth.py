"""Continuous-window exact/bounded resynthesis small control (Muse 8084711932 / 8084959304, 2026-12-26 18:00).

R106 frozen 24 (local-verified-123828, L=4,018).  Take contiguous windows of length
8..12 in the scheduled programs.  live_in = values produced before the window that are
read at/after the window boundary; required = values produced in the window that are
read after the window or are goals.  Search a replacement of <= w-1 instructions over
live_in that covers required; strict shorter only; check |live_in| + repl <= 48.
Synthetic positive first (existing exact BFS tests), then bounded BFS pilot, <=90 CPU s,
0 wins stops the variant, no expansion to 1000.
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import deque
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier
from solvers.bibi.window_superopt import legal_results, try_window, replay

IDS24 = ['scored_0090', 'scored_0174', 'scored_0204', 'scored_0275', 'scored_0292', 'scored_0411', 'scored_0441', 'scored_0576',
         'scored_0797', 'scored_0965', 'scored_0993', 'scored_0442', 'scored_0580', 'scored_0992', 'scored_0207', 'scored_0400',
         'scored_0497', 'scored_0581', 'scored_0748', 'scored_0840', 'scored_0080', 'scored_0673', 'scored_0551', 'scored_0692']


def extract_windows(p, prog, lengths=(8, 10, 12), positions=(0.0, 0.25, 0.5, 0.75)):
    ns = len(p['start']); nv = list(p['start']); nodes = [None] * ns; regnode = list(range(ns)) + [-1] * (48 - ns)
    for i, (op, a, b, d) in enumerate(prog):
        na, nb = regnode[a], regnode[b]
        x, y = nv[na], nv[nb]
        v = {'+': x + y, '-': x - y, '*': x * y, '/': x // y}[op]
        nv.append(v); nodes.append((op, na, nb, v)); regnode[d] = ns + i
    L = len(prog)
    readers = [set() for _ in range(ns + L)]
    for i, (op, a, b, d) in enumerate(prog):
        na, nb = nodes[ns + i][1], nodes[ns + i][2]
        readers[na].add(i); readers[nb].add(i)
    goals = set(p['goal']); out = []
    for w in lengths:
        if w > L: continue
        for frac in positions:
            pos = min(max(int(round(frac * L)), 0), L - w)
            end = pos + w
            pre = [i for i in range(pos) if any(j >= pos for j in readers[ns + i])]
            live_in = {nv[ns + i] for i in pre}
            req = set()
            for i in range(pos, end):
                v = nv[ns + i]
                if v in goals or any(j >= end for j in readers[ns + i]): req.add(v)
            if not req: continue
            out.append({'pos': pos, 'w': w, 'live_in': sorted(live_in), 'required': sorted(req),
                        'n_live': len(live_in), 'n_req': len(req)})
    # dedupe by (pos,w)
    uniq = {}; 
    for r in out: uniq[(r['pos'], r['w'])] = r
    return list(uniq.values())


def bounded_search(live_in, required, limit, max_len, state_cap=400, branch=16, deadline=None):
    """Bounded BFS over value sets. Returns (path, truncated) or (None, truncated)."""
    req = set(required) - set(live_in)
    if not req: return [], False
    start = frozenset(live_in); seen = {start}; q = deque([(start, [])]); truncated = False
    while q:
        if deadline is not None and time.process_time() > deadline: return None, True
        vals, path = q.popleft()
        if req <= vals: return path, False
        if len(path) >= max_len: continue
        res = legal_results(vals, limit)
        items = [(r, rec) for r, rec in res.items() if r not in vals]
        # prioritize values that are required, then small values
        items.sort(key=lambda z: (0 if z[0] in req else 1, z[0]))
        for r, (op, a, b) in items[:branch]:
            nv = vals | {r}
            if nv in seen: continue
            seen.add(nv); q.append((nv, path + [(op, a, b, r)]))
            if len(seen) >= state_cap:
                truncated = True; q.clear(); break
    return None, truncated


def selftest():
    # exact BFS controls from existing window_superopt
    p1 = try_window({2, 3}, 5, {31}, 10**6)
    p2 = try_window({4, 7}, 6, {28, 11, 39}, 10**6)
    p3 = try_window({2, 3}, 2, {5, 6}, 10**6)  # should be None (already optimal)
    # our bounded BFS on the same synthetic
    b, tr = bounded_search([2, 3], [31], 10**6, 4, state_cap=100000, branch=100)
    return {'exact5_to': None if p1 is None else len(p1), 'exact6_to': None if p2 is None else len(p2),
            'optimal_none': p3 is None,
            'bounded_5_to': None if b is None else len(b), 'bounded_truncated': tr,
            'bounded_values_ok': False if b is None else 31 in replay({2, 3}, b, 10**6)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['selftest', 'pilot'], required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--budget', type=float, default=90.0)
    a = ap.parse_args()
    if a.mode == 'selftest':
        r = selftest(); Path(a.out).write_text(json.dumps(r, indent=1), encoding='utf-8'); print('SELFTEST', json.dumps(r), flush=True); return
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(REPO / 'submissions' / 'local-verified-123828' / 'candidate.csv', pz)
    wins = []; windows = 0; tried = 0; trunc = 0; skipped = 0; cpu0 = time.process_time(); deadline = cpu0 + a.budget
    per_pid = {}
    for pid in IDS24:
        p = pz[pid]; prog = bank[pid]
        ws = extract_windows(p, prog)
        per_pid[pid] = {'windows': len(ws), 'tried': 0, 'wins': 0}
        for w in ws:
            windows += 1
            if time.process_time() > deadline: break
            if w['n_live'] + (w['w'] - 1) > 48:
                skipped += 1; continue
            tried += 1; per_pid[pid]['tried'] += 1
            path, is_trunc = bounded_search(w['live_in'], w['required'], p['limit'], w['w'] - 1,
                                            state_cap=6000, branch=32, deadline=deadline)
            if is_trunc: trunc += 1
            if path is not None and len(path) < w['w']:
                # verify replacement produces required from live_in
                vals = replay(set(w['live_in']), path, p['limit'])
                ok = set(w['required']) <= vals
                wins.append({'id': pid, **{k: w[k] for k in ('pos', 'w', 'live_in', 'required')}, 'repl_len': len(path), 'ok': ok})
                per_pid[pid]['wins'] += 1
                break
        if time.process_time() > deadline: break
    out = {'windows': windows, 'tried': tried, 'truncated_windows': trunc, 'skipped_peak_gt48': skipped,
           'wins': wins, 'per_pid': per_pid, 'cpu_s': round(time.process_time() - cpu0, 2), 'budget': a.budget}
    Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('PILOT', json.dumps({k: out[k] for k in ('windows', 'tried', 'truncated_windows', 'skipped_peak_gt48', 'wins', 'cpu_s')}), flush=True)


if __name__ == '__main__':
    main()
