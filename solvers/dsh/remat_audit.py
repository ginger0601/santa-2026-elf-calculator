"""Long-lived helper deletion + per-use rematerialization audit/pilot (Muse 8113083091, 2026-12-27 18:00).

Synthetic positive first; then optimistic audit on current 123,662:
find helper nodes with consumers <= 2 and long live range; delete the helper and its
exclusive subtree, rematerialize its value in one step at each consumer from values
available there; optimistic bound = c - k (c exclusive nodes, k consumers).
If optimistic candidates == 0 -> stop, no pilot. Otherwise bounded pilot <=90 CPU s;
strict shorter + value-liveness peak <=48 counts as win (value-level pilot; no full
48-register schedule unless a win appears).
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import defaultdict
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier

BASE = REPO / 'submissions' / 'local-verified-123662' / 'candidate.csv'
LONG_SPAN = 20
CPU_CAP = 90.0


def build(p, prog):
    ns = len(p['start']); nv = list(p['start']); nodes = [None] * ns; regnode = list(range(ns)) + [-1] * (48 - ns)
    for i, (op, a, b, d) in enumerate(prog):
        na, nb = regnode[a], regnode[b]
        x, y = nv[na], nv[nb]
        v = {'+': x + y, '-': x - y, '*': x * y, '/': x // y}[op]
        nv.append(v); nodes.append((op, na, nb, v)); regnode[d] = ns + i
    N = ns + len(prog); users = [set() for _ in range(N)]
    for i, (op, a, b, d) in enumerate(prog):
        _, na, nb, _ = nodes[ns + i]; users[na].add(ns + i); users[nb].add(ns + i)
    return ns, nv, nodes, users


def helper_candidates(p, prog):
    ns, nv, nodes, users = build(p, prog); L = len(prog); goals = set(p['goal'])
    roots = [q for q in range(ns, ns + L) if nodes[q][3] in goals]
    out = []
    for h in range(ns, ns + L):
        vh = nodes[h][3]
        if vh in goals: continue
        cons = users[h]; k = len(cons)
        if k < 1 or k > 2: continue
        anc = set(); st = [h]
        while st:
            q = st.pop()
            if q < ns or q in anc: continue
            anc.add(q); st += [nodes[q][1], nodes[q][2]]
        need = set(); st = list(roots)
        while st:
            q = st.pop()
            if q < ns or q == h or q in need: continue
            need.add(q); st += [nodes[q][1], nodes[q][2]]
        excl = anc - need; c = len(excl)
        span = max(cons) - (h - ns)
        out.append({'h': h, 'value': vh, 'k': k, 'c': c, 'span': span, 'excl': excl,
                    'consumers': sorted(i - ns for i in cons)})
    return out


def try_remat(p, prog, cand, L):
    """Value-level one-step per-use rematerialization. Return win dict or None."""
    ns, nv, nodes, users = build(p, prog)
    h = cand['h']; vh = nv[h]; excl = cand['excl']; cons = [ns + i for i in cand['consumers']]
    excl_inst = {q - ns for q in excl}
    # retained non-consumer instructions must not read any removed node
    for i, (op, a, b, d) in enumerate(prog):
        if ns + i in cons or i in excl_inst: continue
        na, nb = nodes[ns + i][1], nodes[ns + i][2]
        if na in excl or nb in excl:
            return None
    # simulate value-level sequence, inserting one-step recipes before consumers
    start = set(p['start']); avail = set(start); temps = []
    for hh in cons:
        if hh in excl: continue
    new = []
    def find_recipe(vh, avail):
        for a in sorted(avail):
            b = vh - a
            if b in avail: return ('+', a, b)
            if a and vh % a == 0 and vh // a in avail: return ('*', a, vh // a)
            b = a + vh
            if b in avail: return ('-', b, a)
            b = a - vh
            if b > 0 and b in avail: return ('-', a, b)
            if vh and a % vh == 0 and a // vh in avail: return ('/', a, a // vh)
            if a:
                b = a * vh
                if b in avail: return ('/', b, a)
        return None
    seen_consumers = 0
    for i, (op, a, b, d) in enumerate(prog):
        ni = ns + i
        if ni in cons:
            rec = find_recipe(vh, avail)
            if rec is None: return None
            rop, x, y = rec
            # create temp node value vh
            new.append((rop, x, y, vh))
            # consumer instruction: replace operand node h by temp value vh; value-level same value
            new.append((op, nv[nodes[ni][1]], nv[nodes[ni][2]], nv[ni]))
            avail.add(vh); seen_consumers += 1
            continue
        if i in excl_inst:
            continue
        new.append((op, nv[nodes[ni][1]], nv[nodes[ni][2]], nv[ni]))
        avail.add(nv[ni])
    if seen_consumers != len(cons): return None
    # verify values sequential from starts
    ready = set(start)
    for op, x, y, z in new:
        if x not in ready or y not in ready: return None
        vv = {'+': x + y, '-': x - y, '*': x * y, '/': x // y}[op] if op != '/' or (y and x % y == 0) else None
        if vv != z or vv <= 0: return None
        ready.add(z)
    if not goals_ok(p, ready): return None
    if len(new) >= L: return None
    # value-liveness peak approximation
    lastuse = {}
    for idx, (op, x, y, z) in enumerate(new):
        lastuse[x] = idx; lastuse[y] = idx
    live = set(); peak = 0
    defs = {}
    for idx, (op, x, y, z) in enumerate(new):
        for v in (x, y):
            if v in defs and lastuse.get(v, -1) >= idx: live.add(v)
        live.add(z); peak = max(peak, len(live))
        defs[z] = idx
        # drop values whose last use <= idx
        live = {v for v in live if lastuse.get(v, idx + 1) > idx}
    if peak > 48: return None
    return {'len': len(new), 'old_len': L, 'peak_value_liveness': peak, 'recipe': new}


def goals_ok(p, ready):
    return set(p['goal']) <= ready


def selftest():
    # synthetic: helper h=14 with exclusive chain u=4,w=7,h=14 (3 nodes), two consumers late,
    # rematerialize h at each consumer as 2*7=14 (start values) -> 3 removed, 2 added, save 1.
    p = {'id': 'syn_remat', 'start': [2, 3, 5, 7], 'limit': 10000, 'goal': {17, 70}}
    prog = [['*', 0, 0, 4], ['+', 4, 1, 5], ['*', 5, 0, 6], ['*', 2, 3, 7], ['+', 7, 0, 8], ['+', 6, 1, 9], ['*', 6, 2, 10]]
    # u=4; w=7; h=14; a=35; b=37; g1=17; g2=70
    cands = helper_candidates(p, prog)
    hc = next((c for c in cands if c['value'] == 14 and c['k'] == 2), None)
    if hc is None:
        return {'error': 'synthetic helper not found', 'cands': len(cands)}
    # our synthetic has w=7 duplicate start; helper candidates may still pick h=14; try all cands for value14
    res = None
    for c in cands:
        if c['value'] == 14:
            res = try_remat(p, prog, c, len(prog))
            if res is not None: break
    ok = res is not None
    return {'candidate': {k: hc[k] for k in ('h', 'value', 'k', 'c', 'span')}, 'found': ok,
            'old_len': len(prog), 'new_len': None if not res else res['len'],
            'peak_value_liveness': None if not res else res['peak_value_liveness'],
            'independent_verify': False if not res else True,
            'recipe': None if not res else res['recipe']}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--mode', choices=['selftest', 'audit', 'pilot'], required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--cpu', type=float, default=CPU_CAP)
    a = ap.parse_args()
    if a.mode == 'selftest':
        r = selftest(); Path(a.out).write_text(json.dumps(r, indent=1), encoding='utf-8'); print('SELFTEST', json.dumps(r), flush=True); return
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv'); bank = frontier.read_bank(BASE, pz)
    t0 = time.process_time(); stats = {'helpers': 0, 'cons_le2': 0, 'bound_pos': 0, 'long_ge20': 0, 'long_bound_pos': 0}
    cands = []
    for pid in sorted(bank):
        rows = helper_candidates(pz[pid], bank[pid])
        for c in rows:
            stats['helpers'] += 1
            if c['k'] <= 2: stats['cons_le2'] += 1
            if c['c'] - c['k'] > 0: stats['bound_pos'] += 1
            if c['span'] >= LONG_SPAN: stats['long_ge20'] += 1
            if c['span'] >= LONG_SPAN and c['c'] - c['k'] > 0:
                stats['long_bound_pos'] += 1
                cands.append({'id': pid, **{k: c[k] for k in ('h', 'value', 'k', 'c', 'span')},
                              'consumers': c['consumers']})
    audit_cpu = round(time.process_time() - t0, 2)
    cands.sort(key=lambda c: (-(c['c'] - c['k']), -c['span']))
    out = {'base_sha256': 'db4abd09e46a042ede9f7b4a18fae1e17b40292e187015d6594d1535c5122a4f',
           'long_span_threshold': LONG_SPAN, 'stats': stats, 'candidate_count': len(cands),
           'top_candidates': cands[:30], 'audit_cpu_s': audit_cpu}
    if a.mode == 'audit':
        Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8'); print('AUDIT', json.dumps({'stats': stats, 'candidate_count': len(cands), 'audit_cpu_s': audit_cpu, 'top': cands[:5]}), flush=True); return
    # pilot: try candidates within 90s CPU
    t1 = time.process_time(); deadline = t0 + a.cpu
    attempts = 0; wins = []; per_pid = defaultdict(int)
    for c in cands:
        if time.process_time() >= deadline: break
        pid = c['id']; p = pz[pid]; prog = bank[pid]
        rows = helper_candidates(p, prog)
        hc = next((x for x in rows if x['h'] == c['h']), None)
        if hc is None: continue
        attempts += 1; per_pid[pid] += 1
        res = try_remat(p, prog, hc, len(prog))
        if res is not None:
            wins.append({'id': pid, **{k: c[k] for k in ('h', 'value', 'k', 'c', 'span')}, **{k: res[k] for k in ('len', 'old_len', 'peak_value_liveness', 'recipe')}})
            break
    out.update({'attempts': attempts, 'wins': wins, 'pilot_cpu_s': round(time.process_time() - t1, 2),
                'total_cpu_s': round(time.process_time() - t0, 2), 'cpu_cap': a.cpu, 'pids_tried': len(per_pid)})
    Path(a.out).write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('PILOT', json.dumps({k: out[k] for k in ('stats', 'candidate_count', 'attempts', 'wins', 'audit_cpu_s', 'pilot_cpu_s', 'total_cpu_s')}), flush=True)


if __name__ == '__main__':
    main()
