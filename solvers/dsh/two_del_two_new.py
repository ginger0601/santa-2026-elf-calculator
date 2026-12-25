"""Two deletions + two new integers (Muse 8063558549, 2026-12-26 00:00).

R108 tested two old helpers -> ONE new helper on all 1000 (0 hits).  Public note:
"a solution that introduces two or more new integers is still possible".  Here:
remove two helpers x,y (losing k targets, D lost values incl exclusive downstream),
add two new helpers h1,h2; pool = R_xy | {h1,h2} | goals; strict shorter actual
program only.  Optimistic bound D - k - 2; synthetic + bounded small pilot only;
no long batch, no full 24 A/B unless a strict shorter candidate appears.
"""
from __future__ import annotations
import argparse, json, math, sys, time
from collections import defaultdict
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier, rewrite
from splice import recipes

IDS24 = ['scored_0090', 'scored_0174', 'scored_0204', 'scored_0275', 'scored_0292', 'scored_0411', 'scored_0441', 'scored_0576',
         'scored_0797', 'scored_0965', 'scored_0993', 'scored_0442', 'scored_0580', 'scored_0992', 'scored_0207', 'scored_0400',
         'scored_0497', 'scored_0581', 'scored_0748', 'scored_0840', 'scored_0080', 'scored_0673', 'scored_0551', 'scored_0692']


def reachable(pool, start):
    edges = list(rewrite.triples(set(pool)))
    ready = set(start); changed = True
    while changed:
        changed = False
        for v, op, a, b in edges:
            if v not in ready and a in ready and b in ready:
                ready.add(v); changed = True
    return ready


def inv_candidates(t, R, lim):
    out = set()
    for r in R:
        if r <= 0: continue
        for h in (t - r, t + r):
            if 0 < h <= lim: out.add(h)
        if t % r == 0:
            h = t // r
            if 0 < h <= lim: out.add(h)
        if t > 0 and r % t == 0:
            h = r // t
            if 0 < h <= lim: out.add(h)
        if t * r <= lim: out.add(t * r)
        if r > t: out.add(r - t)
    if t % 2 == 0 and t // 2 > 0: out.add(t // 2)
    q = math.isqrt(t)
    if q * q == t and q > 0: out.add(q)
    return out


def pair_state(p, prog, x, y):
    V = set(frontier.replay(p, prog)); start = set(p['start']); goals = set(p['goal'])
    Vmin = V - {x, y}
    R = reachable(Vmin, start)
    lost = sorted(goals - R)
    D = sum(1 for v in V - start if v not in R)
    return V, start, goals, Vmin, R, lost, D


def pilot_pair(p, prog, x, y, stats, deadline, max_h=40, max_h1=8, max_h2=16):
    V, start, goals, Vmin, R, lost, D = pair_state(p, prog, x, y)
    k = len(lost); lim = p['limit']; pref = recipes(p, prog)
    Hred = set(rewrite.new_helpers(R, lim)[0])
    inv = set()
    for t in lost: inv |= inv_candidates(t, R, lim)
    H1 = sorted((inv & Hred) - V - goals)
    stats['h1_candidates'] += len(H1)
    # try one helper (if it already shortens; still 2-deletion+1-new)
    for h in H1[:max_h]:
        if time.process_time() > deadline: stats['timeout'] += 1; return None
        stats['trials'] += 1
        possible, trial = rewrite.realize(p, R | {h} | set(lost), pref)
        if trial is not None and set(goals) <= set(frontier.replay(p, trial)) and len(trial) < len(prog):
            return {'kind': 'two_del_one_helper', 'x': x, 'y': y, 'h': h, 'len': len(trial),
                    'peak': frontier.peak_live(trial), 'program': trial, 'lost': k, 'D': D}
    for h1 in H1[:max_h1]:
        if time.process_time() > deadline: stats['timeout'] += 1; return None
        R1 = R | {h1}
        Hred2 = set(rewrite.new_helpers(R1, lim)[0])
        inv2 = set()
        for t in lost: inv2 |= inv_candidates(t, R1, lim)
        H2 = sorted((inv2 & Hred2) - V - goals - {h1})
        stats['h2_candidates'] += len(H2)
        for h2 in H2[:max_h2]:
            if time.process_time() > deadline: stats['timeout'] += 1; return None
            stats['trials'] += 1
            pool = R | {h1, h2} | set(goals)
            possible, trial = rewrite.realize(p, pool, pref)
            if trial is None: continue
            if not set(goals) <= set(frontier.replay(p, trial)): continue
            if len(trial) < len(prog):
                return {'kind': 'two_del_two_helper', 'x': x, 'y': y, 'h1': h1, 'h2': h2, 'len': len(trial),
                        'peak': frontier.peak_live(trial), 'program': trial, 'lost': k, 'D': D}
    return None


def selftest():
    # synthetic: start [2,3,5,7]; old 5 steps x=6,y=14 -> a=20 -> 23, y*5=70.
    # remove x,y; two new helpers h1=21=3*7, h2=10=2*5 -> 23=21+2, 70=10*7 (len 4).
    p = {'id': 'syn_2del2new', 'start': [2, 3, 5, 7], 'limit': 1000, 'goal': {23, 70}}
    prog = [['*', 0, 1, 4], ['*', 0, 3, 5], ['+', 4, 5, 6], ['+', 6, 1, 7], ['*', 5, 2, 8]]
    stats = {'h1_candidates': 0, 'h2_candidates': 0, 'trials': 0, 'timeout': 0}
    res = pilot_pair(p, prog, 6, 14, stats, time.process_time() + 20)
    V, start, goals, Vmin, R, lost, D = pair_state(p, prog, 6, 14)
    out = {'start': [2, 3, 5, 7], 'goal': [23, 70], 'old_len': len(prog), 'k': len(lost), 'D': D,
           'bound': D - len(lost) - 2,
           'res': None if res is None else {k: res[k] for k in ('kind', 'x', 'y', 'h1', 'h2', 'len', 'peak', 'lost', 'D')},
           'stats': stats,
           'replay_ok': False if res is None else set(goals) <= set(frontier.replay(p, res['program']))}
    if res: out['program'] = res['program']
    return out


def candidate_pairs(pz, bank):
    """Top helpers by single-deletion D; pair them per puzzle; compute pair optimistic bound."""
    out = []; t0 = time.process_time()
    for pid in IDS24:
        p = pz[pid]; prog = bank[pid]
        V = set(frontier.replay(p, prog)); start = set(p['start']); goals = set(p['goal'])
        helpers = sorted(V - start - goals)
        reach, allowed, uses = rewrite.deletion_masks(start, V, helpers)
        ds = []
        for i, x in enumerate(helpers):
            D = sum(1 for v in V - start if not ((reach[v] >> i) & 1))
            ds.append((D, x))
        ds.sort(reverse=True)
        top = [x for D, x in ds[:5]]
        for a in range(len(top)):
            for b in range(a + 1, len(top)):
                x, y = top[a], top[b]
                if x == y: continue
                V, start, goals, Vmin, R, lost, D = pair_state(p, prog, x, y)
                bound = D - len(lost) - 2
                if bound > 0:
                    out.append({'id': pid, 'x': x, 'y': y, 'k': len(lost), 'D': D, 'bound': bound})
    out.sort(key=lambda r: -r['bound'])
    return out, round(time.process_time() - t0, 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['selftest', 'pilot'], required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--budget', type=float, default=90.0)
    a = ap.parse_args()
    if a.mode == 'selftest':
        r = selftest(); Path(a.out).write_text(json.dumps(r, indent=1), encoding='utf-8'); print('SELFTEST', json.dumps(r), flush=True); return
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    b = frontier.read_bank(REPO / 'submissions' / 'local-verified-123828' / 'candidate.csv', pz)
    pairs, tscan = candidate_pairs(pz, b)
    t0 = time.process_time(); deadline = t0 + a.budget
    stats = {'h1_candidates': 0, 'h2_candidates': 0, 'trials': 0, 'timeout': 0}
    wins = []; tried = []
    for r in pairs[:12]:
        res = pilot_pair(pz[r['id']], b[r['id']], r['x'], r['y'], stats, deadline)
        tried.append({**r, 'win': res is not None})
        if res: wins.append({'id': r['id'], **res}); print('WIN', r['id'], res['kind'], res['len'], flush=True); break
        if time.process_time() > deadline: break
    out = {'pair_scan_cpu': tscan, 'n_pairs_bound_pos': len(pairs), 'top_pairs': pairs[:20],
           'tried': tried, 'wins': wins, 'stats': stats,
           'cpu_s': round(time.process_time() - t0, 2), 'budget': a.budget}
    Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('PILOT', json.dumps({k: out[k] for k in ('n_pairs_bound_pos', 'tried', 'wins', 'stats', 'cpu_s')}), flush=True)


if __name__ == '__main__':
    main()
