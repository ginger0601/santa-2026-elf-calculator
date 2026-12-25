"""+1 helper net-savings closure audit (Muse 8056146398 / 8056173090, 2026-12-25 18:00).

Untested gap after R106: for a helper x with k>=2 lost targets, R106 tested only
equal-length 1-for-1 direct rescue (one shared h, net 0) and rejected A's k>=2 by
per-target cost.  Here we audit "spend +1 step on a helper, save >=2 downstream":
remove x and its exclusive downstream intermediates, rebuild with 2 new helpers h1,h2
from the reachable set R_x; optimistic bound = D_x - k - 2 (D_x = lost values incl x,
k = lost targets; new cost = 2 helpers + k targets).  Optimistic first; only if
positive, run a bounded small pilot with actual closure / realize / schedule / replay.
No full 24 A/B unless a strict shorter candidate appears in the pilot.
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


def closure(pool, p):
    edges = list(rewrite.triples(set(pool)))
    ready = set(p['start'])
    changed = True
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


def get_state(p, prog):
    V = set(frontier.replay(p, prog)); start = set(p['start']); goals = set(p['goal']); lim = p['limit']
    helpers = sorted(V - start - goals)
    reach, allowed, uses = rewrite.deletion_masks(start, V, helpers)
    return V, start, goals, lim, helpers, reach


def optimistic_audit(bank, pz, ids):
    tot = {'k2plus': 0, 'bound_pos': 0, 'bound_max': -999}
    rows = []
    for pid in ids:
        p = pz[pid]; prog = bank[pid]
        V, start, goals, lim, helpers, reach = get_state(p, prog)
        for i, x in enumerate(helpers):
            lost = [t for t in goals if not ((reach[t] >> i) & 1)]
            k = len(lost)
            if k < 2: continue
            D = sum(1 for v in V - start if not ((reach[v] >> i) & 1))
            bound = D - k - 2
            tot['k2plus'] += 1
            if bound > 0: tot['bound_pos'] += 1
            tot['bound_max'] = max(tot['bound_max'], bound)
            rows.append({'id': pid, 'x': x, 'k': k, 'D': D, 'bound': bound})
    rows.sort(key=lambda r: -r['bound'])
    return tot, rows


def pilot_trial(p, prog, x, stats, deadline, max_h=60, max_h1=14, max_h2=18):
    """Try one-helper cascade and two-helper replacement for candidate x."""
    V, start, goals, lim, helpers, reach = get_state(p, prog)
    i = helpers.index(x)
    lost = [t for t in goals if not ((reach[t] >> i) & 1)]
    k = len(lost)
    R = {v for v in V if (reach[v] >> i) & 1}
    pref = recipes(p, prog)
    Hred = set(rewrite.new_helpers(R, lim)[0])
    # candidates from inverse of any lost target (one helper rescue, direct or cascade)
    inv = set()
    for t in lost: inv |= inv_candidates(t, R, lim)
    H1 = sorted((inv & Hred) - V - goals)
    stats['h1_candidates'] += len(H1)
    for h in H1[:max_h]:
        if time.process_time() > deadline: stats['timeout'] += 1; return None
        stats['trials'] += 1
        pool = R | {h} | set(lost)
        possible, trial = rewrite.realize(p, pool, pref)
        if not possible or trial is None: continue
        if not set(goals) <= set(frontier.replay(p, trial)): continue
        if len(trial) < len(prog):
            return {'kind': 'one_helper_cascade', 'x': x, 'h': h, 'len': len(trial),
                    'peak': frontier.peak_live(trial), 'program': trial, 'lost': k}
    # two helpers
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
            if not possible or trial is None: continue
            if not set(goals) <= set(frontier.replay(p, trial)): continue
            if len(trial) < len(prog):
                return {'kind': 'two_helper_rescue', 'x': x, 'h1': h1, 'h2': h2, 'len': len(trial),
                        'peak': frontier.peak_live(trial), 'program': trial, 'lost': k}
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['audit', 'pilot'], required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--budget', type=float, default=90.0)
    a = ap.parse_args()
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    b828 = frontier.read_bank(REPO / 'submissions' / 'local-verified-123828' / 'candidate.csv', pz)
    b796 = frontier.read_bank(REPO / 'submissions' / 'local-verified-123796' / 'candidate.csv', pz)
    out = {}
    if a.mode == 'audit':
        t0 = time.process_time()
        t24, rows24 = optimistic_audit(b828, pz, IDS24)
        t1000, rows1000 = optimistic_audit(b796, pz, sorted(b796))
        out = {'R106_24_root': t24, 'R106_24_top': rows24[:20], 'ALL_1000_current': t1000,
               'ALL_1000_top': rows1000[:20], 'cpu_s': round(time.process_time() - t0, 2)}
        Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8')
        print('AUDIT', json.dumps({k: out[k] for k in ('R106_24_root', 'ALL_1000_current', 'cpu_s')}), flush=True)
        return
    # pilot: top candidates from R106 24 frozen base, small bounded search
    t24, rows24 = optimistic_audit(b828, pz, IDS24)
    chosen = []
    per_pid = defaultdict(int)
    for r in rows24:
        if per_pid[r['id']] >= 2: continue
        chosen.append(r); per_pid[r['id']] += 1
        if len(chosen) >= 8: break
    t0 = time.process_time(); deadline = t0 + a.budget
    stats = {'h1_candidates': 0, 'h2_candidates': 0, 'trials': 0, 'timeout': 0}
    wins = []; tried = []
    for r in chosen:
        pid = r['id']; x = r['x']
        res = pilot_trial(pz[pid], b828[pid], x, stats, deadline)
        tried.append({'id': pid, 'x': x, 'k': r['k'], 'D': r['D'], 'bound': r['bound'], 'win': res is not None})
        if res is not None: wins.append({'id': pid, **res})
        if time.process_time() > deadline: break
    out = {'chosen': chosen, 'tried': tried, 'wins': wins, 'stats': stats,
           'cpu_s': round(time.process_time() - t0, 2), 'budget': a.budget}
    Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('PILOT', {'tried': len(tried), 'wins': len(wins), 'cpu': out['cpu_s'], 'stats': stats}, flush=True)


if __name__ == '__main__':
    main()
