"""Corrected window resynthesis pilot (Muse 8092074562 / 8092129707, 2026-12-27 00:00).

MAIN: true_livein, need <= width-2, width=4 room windows; exhaustive BFS replacement
of <=3 instructions from live_in to cover required (multi-target). Sample 240 windows
from different puzzles with recorded seed; exhaustive search; CPU hard cap 90 s.
No all-defined-entry-values arm, no borderline, no width 8-12 single BFS.
Synthetic positive before real windows.
"""
from __future__ import annotations
import argparse, json, random, sys, time
from collections import deque
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier
from solvers.bibi.window_superopt import legal_results, replay

BASE = REPO / 'submissions' / 'local-verified-123728' / 'candidate.csv'
SEED = 20261227
SAMPLE = 240
WIDTH = 4
MAX_CPU = 90.0


def extract_width4_room(p, prog):
    ns = len(p['start']); nv = list(p['start']); nodes = [None] * ns; regnode = list(range(ns)) + [-1] * (48 - ns)
    for i, (op, a, b, d) in enumerate(prog):
        na, nb = regnode[a], regnode[b]
        x, y = nv[na], nv[nb]
        v = {'+': x + y, '-': x - y, '*': x * y, '/': x // y}[op]
        nv.append(v); nodes.append((op, na, nb, v)); regnode[d] = ns + i
    L = len(prog); readers = [set() for _ in range(ns + L)]
    for i, (op, a, b, d) in enumerate(prog):
        na, nb = nodes[ns + i][1], nodes[ns + i][2]
        readers[na].add(i); readers[nb].add(i)
    goals = set(p['goal']); out = []
    w = WIDTH
    for pos in range(0, L - w + 1):
        end = pos + w
        pre = [i for i in range(pos) if any(j >= pos for j in readers[ns + i])]
        live_in = {nv[ns + i] for i in pre}
        req = set()
        for i in range(pos, end):
            v = nv[ns + i]
            if v in goals or any(j >= end for j in readers[ns + i]): req.add(v)
        if len(req) <= w - 2:
            out.append({'pos': pos, 'w': w, 'live_in': sorted(live_in), 'required': sorted(req),
                        'n_live': len(live_in), 'need': len(req)})
    return out


def exhaustive(live_in, required, limit, max_len=3, state_cap=2_000_000, deadline=None):
    req = set(required) - set(live_in)
    if not req: return [], 0, False
    start = frozenset(live_in); seen = {start}; q = deque([(start, [])]); states = 0; truncated = False
    while q:
        if deadline is not None and states % 2000 == 0 and time.process_time() > deadline:
            return None, states, True
        vals, path = q.popleft(); states += 1
        if req <= vals: return path, states, False
        if len(path) >= max_len: continue
        res = legal_results(vals, limit)
        for r, (op, a, b) in res.items():
            nv = vals | {r}
            if nv in seen: continue
            seen.add(nv); q.append((nv, path + [(op, a, b, r)]))
            if len(seen) >= state_cap:
                truncated = True; return None, states, True
    return None, states, truncated


def selftest():
    # width4 window: live_in {2,3}, required {5,6}, need=2 <=2; replacement 2<4.
    path, states, tr = exhaustive([2, 3], [5, 6], 10**6, max_len=3)
    ok = path is not None and len(path) <= 3 and {5, 6} <= replay({2, 3}, path, 10**6)
    return {'live_in': [2, 3], 'required': [5, 6], 'width': 4, 'need': 2,
            'repl_len': None if path is None else len(path), 'states': states, 'truncated': tr,
            'independent_verify': {'replay_ok': bool(ok), 'produced': sorted(replay({2, 3}, path, 10**6)) if path else []},
            'path': path}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['selftest', 'scan'], required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--cpu', type=float, default=MAX_CPU)
    a = ap.parse_args()
    if a.mode == 'selftest':
        r = selftest(); Path(a.out).write_text(json.dumps(r, indent=1), encoding='utf-8'); print('SELFTEST', json.dumps(r), flush=True); return
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(BASE, pz)
    t0 = time.process_time()
    allw = {}; total = 0
    for pid in sorted(bank):
        ws = extract_width4_room(pz[pid], bank[pid])
        if ws: allw[pid] = ws; total += len(ws)
    t_scan = time.process_time() - t0
    pids = sorted(allw)
    rng = random.Random(SEED)
    chosen = rng.sample(pids, min(SAMPLE, len(pids)))
    sample = []
    for pid in chosen:
        w = rng.choice(allw[pid])
        sample.append({'id': pid, **w})
    rows = []; wins = []; completed = 0; cpu0 = time.process_time(); deadline = cpu0 + a.cpu
    for i, item in enumerate(sample):
        if time.process_time() - cpu0 >= a.cpu or time.process_time() >= t0 + a.cpu:
            break
        p = pz[item['id']]; prog = bank[item['id']]
        path, states, trunc = exhaustive(item['live_in'], item['required'], p['limit'], max_len=3, state_cap=200000, deadline=t0 + a.cpu)
        completed += 1
        row = {'id': item['id'], 'pos': item['pos'], 'need': item['need'], 'n_live': item['n_live'],
               'states': states, 'truncated': trunc, 'win': path is not None}
        if path is not None:
            ok = set(item['required']) <= set(replay(set(item['live_in']), path, p['limit']))
            row.update({'repl_len': len(path), 'verify_ok': ok, 'path': path})
            wins.append(row)
        rows.append(row)
    out = {'base_sha256': '018c28154a5653b76994a537f9d8ecf336799bb0f6818aa486675d08d815e4b0',
           'width': WIDTH, 'room_rule': 'need <= width-2 (true_livein)',
           'total_width4_room_windows': total, 'puzzles_with_room': len(allw),
           'seed': SEED, 'sample_target': SAMPLE, 'sample_size': len(sample),
           'completed': completed, 'wins': wins, 'truncated_windows': sum(1 for r in rows if r['truncated']),
           'states_total': sum(r['states'] for r in rows), 'max_states': max([r['states'] for r in rows], default=0),
           'scan_cpu_s': round(t_scan, 2), 'search_cpu_s': round(time.process_time() - cpu0, 2),
           'total_cpu_s': round(time.process_time() - t0, 2), 'cpu_cap': a.cpu, 'rows': rows}
    Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('SCAN', json.dumps({k: out[k] for k in ('total_width4_room_windows', 'puzzles_with_room', 'sample_size', 'completed', 'truncated_windows', 'states_total', 'max_states', 'wins', 'scan_cpu_s', 'search_cpu_s', 'total_cpu_s')}), flush=True)


if __name__ == '__main__':
    main()
