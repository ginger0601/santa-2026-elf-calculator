"""Closure-cost paired search (Codex 8018812282, 2026-12-24).

State = a legal, verified program of length L (equal-length states are admitted as
intermediate states, the only new admission rule).  From each state:
  * direct single-value deletion and "one new value for two old" (rewrite.audit);
  * equal-length one-for-one swap: remove one helper x (losing targets), add one
    new helper h derived from the remaining reachable set R_x, recheck joint
    reachability from starts, schedule, replay.
A: for a removed helper that loses k targets, charges k (one new intermediate per
   lost target) -> only k == 1 equal swaps admitted.
B: same new source h can serve all lost targets -> charged once (cost 1) -> k >= 1
   equal swaps admitted when one h rescues all lost targets jointly.
Only a strict shorter actual program counts as a win; equal-length states never
score.  Hard limits: 45 CPU s/puzzle/arm, 128 states, 4 layers, 8 successors/state.
"""
from __future__ import annotations
import argparse, hashlib, json, math, sys, time
from collections import deque
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontier, rewrite
from splice import recipes

MAX_EQUAL_HELPERS = 32
MAX_LOST = 4


def inv_candidates(t, R, lim):
    out = set()
    for r in R:
        if r <= 0:
            continue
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


def direct_from_h(t, h, R, lim):
    """Can t be produced directly from h and one value in R (or h with itself)?"""
    for r in R:
        if t == h + r or t == h * r: return True
        if h > r and t == h - r: return True
        if r > h and t == r - h: return True
        if r and h % r == 0 and t == h // r: return True
        if h and r % h == 0 and t == r // h: return True
    if t == h + h or t == h * h: return True
    if h and t == h // h: return True
    return False


def equal_swap_candidates(puzzle, program, arm, stats, deadline, max_helpers=MAX_EQUAL_HELPERS):
    """Generate equal-length 1-for-1 swap states.  Returns list of candidate dicts."""
    V = set(frontier.replay(puzzle, program)); start = set(puzzle['start']); goals = set(puzzle['goal']); lim = puzzle['limit']
    helpers = sorted(V - start - goals)
    reach, allowed, uses = rewrite.deletion_masks(start, V, helpers)
    items = []
    for i, x in enumerate(helpers):
        lost = [t for t in goals if not ((reach[t] >> i) & 1)]
        if lost:
            items.append((len(lost), x, i, lost))
    items.sort(key=lambda z: (z[0], z[1]))
    tried = 0; out = []
    for k, x, i, lost in items:
        if arm == 'A' and k != 1:
            stats['equal_skipped_A_cost'] += 1; continue
        if k > MAX_LOST:
            stats['equal_skipped_lost_gt4'] += 1; continue
        if tried >= max_helpers: break
        if time.process_time() > deadline: stats['equal_timeout'] += 1; break
        tried += 1; stats['equal_helpers_tried'] += 1
        R = {v for v in V if (reach[v] >> i) & 1}
        inv = inv_candidates(lost[0], R, lim)
        for t in lost[1:]:
            inv &= inv_candidates(t, R, lim)
            if not inv: break
        if not inv: continue
        # h must be derivable from R by one operation (joint reachability from starts)
        hg = set(rewrite.new_helpers(R, lim)[0])
        cand = sorted(inv & hg)
        stats['equal_h_candidates'] += len(cand)
        for h in cand:
            if h in V or h in goals: continue
            if not all(direct_from_h(t, h, R, lim) for t in lost): continue
            V2 = (V - {x}) | {h}
            stats['equal_realize_tries'] += 1
            possible, trial = rewrite.realize(puzzle, V2, recipes(puzzle, program))
            if not possible or trial is None:
                stats['equal_realize_fail'] += 1; continue
            rv = frontier.replay(puzzle, trial)
            if not goals <= rv:
                stats['equal_replay_fail'] += 1; continue
            if len(trial) > len(program):
                stats['equal_longer'] += 1; continue
            cost = k if arm == 'A' else 1
            out.append({'prog': trial, 'V': set(rv), 'type': 'equal_swap', 'cost': cost,
                        'lost': k, 'x': x, 'h': h})
            stats['equal_ok'] += 1
            if len(trial) < len(program):
                stats['equal_shorter'] += 1
            if len(out) >= 24: break
        if len(out) >= 24: break
    return out


def _peak(prog):
    try: return frontier.peak_live(prog)
    except Exception: return 99


def search_task(puzzle, program, arm, budget=45.0, max_states=128, max_depth=4, max_children=8):
    t0 = time.process_time()
    p = puzzle; goals = set(p['goal'])
    parent_len = len(program)
    rootV = frozenset(frontier.replay(p, program))
    q = deque([{'prog': program, 'V': rootV, 'depth': 0, 'cost': 0}])
    visited = {rootV}; states = 1; expanded = 0; maxdepth = 0
    stats = {'equal_helpers_tried': 0, 'equal_h_candidates': 0, 'equal_realize_tries': 0,
             'equal_realize_fail': 0, 'equal_replay_fail': 0, 'equal_longer': 0, 'equal_ok': 0,
             'equal_shorter': 0, 'equal_skipped_A_cost': 0, 'equal_skipped_lost_gt4': 0,
             'equal_timeout': 0, 'audit_calls': 0, 'audit_shorter': 0}
    win = None; timed_out = False
    while q:
        if time.process_time() - t0 >= budget: timed_out = True; break
        if states >= max_states: break
        st = q.popleft(); prog = st['prog']; depth = st['depth']; curV = set(st['V'])
        if depth >= max_depth: continue
        expanded += 1; maxdepth = max(maxdepth, depth)
        succ = []
        # ---- direct delete + 1-new-for-2-old (rewrite.audit) ----
        stats['audit_calls'] += 1
        ast, best = rewrite.audit(p, prog)
        if best is not None and len(best) < len(prog):
            stats['audit_shorter'] += 1
            if len(best) < parent_len:
                win = {'prog': best, 'type': 'audit_shorter', 'lost': 0, 'cost': 0,
                       'x': None, 'h': None, 'parent_state_len': len(prog)}
                break
            vb = set(frontier.replay(p, best)); succ.append({'prog': best, 'V': frozenset(vb),
                        'type': 'audit_shorter', 'cost': 0, 'lost': 0})
        # ---- equal-length 1-for-1 swaps ----
        eq = equal_swap_candidates(p, prog, arm, stats, t0 + budget)
        for c in eq:
            if len(c['prog']) < parent_len:
                win = {'prog': c['prog'], 'type': c['type'], 'lost': c['lost'], 'cost': c['cost'],
                       'x': c['x'], 'h': c['h'], 'parent_state_len': len(prog)}
                break
            succ.append(c)
        if win: break
        # ---- rank successors and admit at most max_children ----
        # cost first (shorter audit = 0; equal swap cost 1), then length, peak, value-set key
        uniq = {}
        for c in succ:
            key = frozenset(c['V'])
            if key in visited: continue
            c['key'] = key; c['len'] = len(c['prog']); c['peak'] = _peak(c['prog'])
            old = uniq.get(key)
            if old is None or (c['len'], c['peak']) < (old['len'], old['peak']):
                uniq[key] = c
        cand = sorted(uniq.values(), key=lambda c: (c['cost'], c['len'], c['peak'], tuple(sorted(c['V'])[:6])))
        added = 0
        for c in cand[:max_children]:
            if states >= max_states: break
            key = c['key']
            visited.add(key); states += 1; added += 1
            q.append({'prog': c['prog'], 'V': key, 'depth': depth + 1, 'cost': c['cost']})
        if added:
            maxdepth = max(maxdepth, depth + 1)
    out = {'arm': arm, 'parent_len': parent_len, 'win': win is not None,
           'states': states, 'expanded': expanded, 'max_depth': maxdepth, 'timed_out': timed_out,
           'cpu_s': round(time.process_time() - t0, 2), **stats}
    if win is not None:
        wprog = win.pop('prog'); rv = frontier.replay(p, wprog)
        out['win'] = {**win, 'len': len(wprog), 'peak': _peak(wprog),
                      'sha': hashlib.sha256(json.dumps(wprog, separators=(',', ':')).encode()).hexdigest(),
                      'goals_ok': goals <= rv}
        out['win_program'] = wprog
    return out


def selftest():
    """Synthetic paired control: shared h rescues 2 lost goals; A rejects, B admits."""
    # V = {2,3,5,7,6,13,30}; x=6 = 2*3; 13=6+7; 30=6*5.
    # Remove 6; R={2,3,5,7}; h=10=2*5 rescues both: 13=10+3, 30=10*3.
    p = {'id': 'syn_equal', 'start': [2, 3, 5, 7], 'limit': 1000, 'goal': {13, 30}}
    prog = [['*', 0, 1, 4], ['+', 4, 3, 5], ['*', 4, 2, 6]]
    assert frontier.replay(p, prog) == {2, 3, 5, 7, 6, 13, 30}
    statsA = {k: 0 for k in ('equal_helpers_tried', 'equal_h_candidates', 'equal_realize_tries', 'equal_realize_fail', 'equal_replay_fail', 'equal_longer', 'equal_ok', 'equal_shorter', 'equal_skipped_A_cost', 'equal_skipped_lost_gt4', 'equal_timeout')}
    statsB = dict(statsA)
    a = equal_swap_candidates(p, prog, 'A', statsA, time.process_time() + 10)
    b = equal_swap_candidates(p, prog, 'B', statsB, time.process_time() + 10)
    okB = [c for c in b if c['lost'] == 2 and c['h'] == 10 and len(c['prog']) == 3]
    # Direct deletion positive control: redundant helper 2+3=5 unused.
    p2 = {'id': 'syn_direct', 'start': [2, 3], 'limit': 1000, 'goal': {6}}
    prog2 = [['+', 0, 1, 2], ['*', 0, 1, 3]]  # 5 unused, 6 target
    st2, best2 = rewrite.audit(p2, prog2)
    ok_direct = best2 is not None and len(best2) == 1 and frontier.replay(p2, best2) == {2, 3, 6}
    res = {'A_admits': len(a), 'B_admits': len(b), 'B_shared_h_ok': bool(okB),
           'A_stats': statsA, 'B_stats': statsB, 'direct_delete_ok': bool(ok_direct),
           'direct_len': len(best2) if best2 else None}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--id'); ap.add_argument('--arm', choices=['A', 'B']); ap.add_argument('--base')
    ap.add_argument('--budget', type=float, default=45.0); ap.add_argument('--out')
    a = ap.parse_args()
    if a.selftest:
        r = selftest(); print(json.dumps(r, ensure_ascii=False)); return
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(Path(a.base), pz)
    r = search_task(pz[a.id], bank[a.id], a.arm, budget=a.budget)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(r, indent=1), encoding='utf-8')
    print(a.id, a.arm, 'win', r['win'], 'states', r['states'], 'exp', r['expanded'], 'depth', r['max_depth'],
          'cpu', r['cpu_s'], 'eq_ok', r['equal_ok'], 'audit_sh', r['audit_shorter'], flush=True)


if __name__ == '__main__':
    main()
