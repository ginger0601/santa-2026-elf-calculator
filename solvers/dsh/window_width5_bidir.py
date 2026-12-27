"""Width-5 bidirectional search prototype (Muse 8111281037/8111281391, 2026-12-27 12:00).

Synthetic positive first (width 5, known 4-step replacement).  If it passes, run ONLY
the two previously selected width-5 room windows scored_0831 and scored_0916, with
per-window state cap 200,000 and total CPU cap 60 s.  Meet-in-the-middle:
  forward BFS from live_in <=2 steps; backward from required needed-sets <=2 steps
  using inverse recipes over universe U; meet when backward needed-set <= forward values.
No expansion beyond these two windows.
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import deque
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier
from solvers.bibi.window_superopt import legal_results, replay

BASE = REPO / 'submissions' / 'local-verified-123687' / 'candidate.csv'
PIDS = ['scored_0831', 'scored_0916']
WIDTH = 5


def extract_w5_room(p, prog):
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
            win_vals = {nv[ns + i] for i in range(pos, end)}
            out.append({'pos': pos, 'w': w, 'live_in': sorted(live_in), 'required': sorted(req),
                        'n_live': len(live_in), 'need': len(req), 'window_values': sorted(win_vals)})
    return out


def forward_states(live_in, limit, max_steps=2, state_cap=100000, deadline=None):
    start = frozenset(live_in); seen = {start: []}; q = deque([(start, [])])
    while q:
        if deadline is not None and time.process_time() > deadline: break
        vals, path = q.popleft()
        if len(path) >= max_steps: continue
        res = legal_results(vals, limit)
        for r, (op, a, b) in res.items():
            nv = vals | {r}
            if nv in seen: continue
            seen[nv] = path + [(op, a, b, r)]
            q.append((nv, seen[nv]))
            if len(seen) >= state_cap: return seen, True
    return seen, False


def backward_states(required, live_in, U, limit, max_steps=2, state_cap=50000, deadline=None):
    start = frozenset(set(required) - set(live_in))
    seen = {start: []}; q = deque([(start, [])])
    # recipes: for each target t in U, list (op,a,b) from U producing t
    recs = {t: [] for t in U}
    Ulist = sorted(U)
    for a in Ulist:
        for b in Ulist:
            for r, op in ((a + b, '+'), (a * b, '*'), (a - b, '-') if a > b else (None, None), (a // b, '/') if b and a % b == 0 else (None, None)):
                if r is not None and r in recs and 0 < r <= limit:
                    recs[r].append((op, a, b))
    while q:
        if deadline is not None and time.process_time() > deadline: break
        need, steps = q.popleft()
        if len(steps) >= max_steps: continue
        for t in sorted(need):
            for op, a, b in recs.get(t, ()):
                nn = (set(need) - {t}) | {a, b}
                nn = frozenset(v for v in nn if v not in live_in)
                if nn in seen: continue
                ns = steps + [(op, a, b, t)]
                seen[nn] = ns; q.append((nn, ns))
                if len(seen) >= state_cap: return seen, True
    return seen, False


def bidir(live_in, required, limit, U, max_len=4, total_state_cap=200000, deadline=None):
    fcap = total_state_cap // 2; bcap = total_state_cap - fcap
    fstates, ftr = forward_states(live_in, limit, max_steps=2, state_cap=fcap, deadline=deadline)
    bstates, btr = backward_states(required, live_in, U, limit, max_steps=2, state_cap=bcap, deadline=deadline)
    # meet: backward need-set subset of forward values
    for need, bsteps in sorted(bstates.items(), key=lambda kv: (len(kv[0]), len(kv[1]))):
        for fv, fpath in fstates.items():
            if need <= fv:
                full = fpath + list(reversed(bsteps))
                try:
                    got = replay(set(live_in), full, limit)
                except Exception:
                    continue
                if set(required) <= got and len(full) <= max_len and len(full) < WIDTH:
                    return {'path': full, 'fpath': fpath, 'bsteps': list(reversed(bsteps)),
                            'forward_states': len(fstates), 'backward_states': len(bstates),
                            'f_truncated': ftr, 'b_truncated': btr, 'verify_ok': True}
    return {'path': None, 'forward_states': len(fstates), 'backward_states': len(bstates),
            'f_truncated': ftr, 'b_truncated': btr}


def selftest():
    # width5, known 4-step replacement: 2+3=5;5*5=25;2*3=6;25+6=31
    live_in = [2, 3]; req = [31]; U = {2, 3, 5, 6, 25, 31}
    r = bidir(live_in, req, 10**6, U, max_len=4, total_state_cap=200000, deadline=time.process_time() + 20)
    out = {'width': 5, 'live_in': live_in, 'required': req, 'need': 1,
           'found': r['path'] is not None,
           'repl_len': None if r['path'] is None else len(r['path']),
           'path': r['path'], 'forward_states': r['forward_states'], 'backward_states': r['backward_states'],
           'f_truncated': r['f_truncated'], 'b_truncated': r['b_truncated']}
    if r['path'] is not None:
        got = replay(set(live_in), r['path'], 10**6)
        out['independent_verify'] = {'replay_ok': set(req) <= got, 'produced': sorted(got), 'path_len': len(r['path'])}
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--mode', choices=['selftest', 'pilot'], required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--cpu', type=float, default=60.0)
    a = ap.parse_args()
    if a.mode == 'selftest':
        r = selftest(); Path(a.out).write_text(json.dumps(r, indent=1), encoding='utf-8'); print('SELFTEST', json.dumps(r), flush=True); return
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv'); bank = frontier.read_bank(BASE, pz)
    rows = []; wins = []; cpu0 = time.process_time(); deadline = cpu0 + a.cpu
    for pid in PIDS:
        p = pz[pid]; prog = bank[pid]; ws = extract_w5_room(p, prog)
        rec = {'id': pid, 'n_room_windows': len(ws), 'windows': []}
        if not ws:
            rec['note'] = 'no width5 room window'; rows.append(rec); continue
        # use the first width5 room window as the selected test window
        w = ws[0]; rec['chosen'] = {k: w[k] for k in ('pos', 'w', 'n_live', 'need')}
        U = set(w['live_in']) | set(w['required']) | set(w['window_values'])
        # add one-step reachable values from live_in to universe
        vals1 = set(legal_results(set(w['live_in']), p['limit']).keys())
        U |= set(sorted(vals1)[:200])
        r = bidir(w['live_in'], w['required'], p['limit'], U, max_len=4, total_state_cap=200000, deadline=deadline)
        rec.update({'forward_states': r['forward_states'], 'backward_states': r['backward_states'],
                    'f_truncated': r['f_truncated'], 'b_truncated': r['b_truncated'],
                    'win': r['path'] is not None, 'cpu_s': round(time.process_time() - cpu0, 2)})
        if r['path'] is not None:
            got = replay(set(w['live_in']), r['path'], p['limit'])
            rec.update({'repl_len': len(r['path']), 'verify_ok': set(w['required']) <= got, 'path': r['path']})
            wins.append({'id': pid, **rec})
        rows.append(rec)
        if time.process_time() >= deadline: break
    out = {'base_sha256': '3d042922066883af17ac5300c17a14696323d71d09c3972b3fe723ebe84e0263',
           'pids': PIDS, 'width': WIDTH, 'cpu_cap': a.cpu, 'total_cpu_s': round(time.process_time() - cpu0, 2),
           'rows': rows, 'wins': wins}
    Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('PILOT', json.dumps({'rows': [{k: r[k] for k in r if k in ('id','n_room_windows','chosen','forward_states','backward_states','f_truncated','b_truncated','win','cpu_s')} for r in rows], 'wins': len(wins), 'total_cpu_s': out['total_cpu_s']}), flush=True)


if __name__ == '__main__':
    main()
