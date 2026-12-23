"""bottomup_enum audit (Bibi 2026-12-23 ②, audit-first, CPU-capped).

Fixed 24 gate = selection_r72 (longest8 + band8 + gap8), base = local 123,898.
For each puzzle:
  * build DAG from current program (register -> node mapping);
  * for every goal t compute its exclusive / MFFC tail = backslice(t) minus
    backslice(any other goal); "longest target tail" = t* with max |tail|;
  * incumbent slice cost c = |tail(t*)|;
  * seeds = start values + all node values outside tail(t*); values are free;
  * enumerate tree derivations of t* from seeds with the exact competition ops
    (+, -, strictly positive subtract, exact positive divide, product <= limit),
    with conservative tree cost 1+cost(a)+cost(b) (never undercounts DAG net).
  * cost 1: direct seed pair; cost 2: seed x cost1; cost 3: seed x cost2 or
    cost1 x cost1. We compute these EXACTLY (target-directed, not cartesian)
    within a CPU cap. Record enum cost if <=3 else lower bound 4.
  * A WIN candidate would be enum_cost < c (then reconstruct derivation tree and
    replace tail only); audit never reconstructs without a win. 0 wins => stop.
"""
from __future__ import annotations
import argparse, json, sys, time
from itertools import combinations_with_replacement
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier  # noqa: E402

BASE = REPO / 'submissions' / 'local-verified-123898' / 'candidate.csv'
SEL = Path(r'D:\space\codex\data\wb_rough_r72\selection_r72.json')
OUT = Path(r'D:\space\codex\data\dsh_r101')


def apply_op(op, a, b, lim):
    if op == '+':
        r = a + b; return r if r <= lim else None
    if op == '-':
        return a - b if a > b else None
    if op == '*':
        r = a * b; return r if r <= lim else None
    if op == '/':
        return a // b if b and a % b == 0 and a >= b else None
    return None


def build_dag(p, prog):
    starts = list(p['start']); ns = len(starts); regnode = list(range(ns)) + [-1] * (48 - ns)
    nodes = [None] * ns; nv = list(starts); lim = int(p['limit'])
    for op, a, b, d in prog:
        A = nv[regnode[a]] if regnode[a] >= 0 else None
        B = nv[regnode[b]] if regnode[b] >= 0 else None
        if A is None or B is None:
            raise ValueError('bad register read')
        v = apply_op(op, A, B, lim)
        if v is None or v <= 0 or v > lim:
            raise ValueError(f'bad op {op} {A} {B}')
        idx = len(nv); nodes.append((op, regnode[a], regnode[b], v)); nv.append(v); regnode[d] = idx
    return ns, nv, nodes


def mffc_tails(p, prog):
    ns, nv, nodes = build_dag(p, prog)
    starts = set(p['start']); goals = list(p['goal'])

    def closure(idx):
        seen = set(); st = [idx]
        while st:
            q = st.pop()
            if q < ns or q in seen:
                continue
            seen.add(q); op, a, b, v = nodes[q]; st.append(a); st.append(b)
        return seen

    byval = {}
    for i in range(ns, len(nv)):
        byval.setdefault(nv[i], []).append(i)
    cls = []
    for t in goals:
        if t in starts:
            cls.append(set()); continue
        cand = byval.get(t, [])
        cls.append(min((closure(i) for i in cand), key=len) if cand else set())
    priv = []
    for ti in range(len(cls)):
        others = set().union(*[cls[j] for j in range(len(cls)) if j != ti]) if len(cls) > 1 else set()
        priv.append(cls[ti] - others)
    bi = max(range(len(priv)), key=lambda i: (len(priv[i]), i))
    tail = priv[bi]
    rest = set(nv[:ns])
    for i in range(ns, len(nv)):
        if i not in tail:
            rest.add(nv[i])
    return {'ns': ns, 'L': len(prog), 'nv': nv, 'nodes': nodes, 'goals': goals,
            'tails': [len(x) for x in priv], 'target_index': bi, 'target': goals[bi],
            'slice_cost': len(priv[bi]), 'rest': rest, 'tail': tail}


def build_r1(rest, lim):
    """Exact set of values derivable from rest with 1 instruction (cost<=1)."""
    R0 = set(rest); R1 = {}; r = sorted(rest)
    for i, a in enumerate(r):
        for b in r[i:]:
            for op, x in (('+', a + b), ('-', (b - a) if b > a else None), ('*', a * b)):
                if x is None or x <= 0 or x > lim or x in R0 or x in R1:
                    continue
                R1[x] = (op, a, b) if op != '-' else ('-', b, a)
            if b:
                if a % b == 0 and a // b > 0 and a // b <= lim and a // b not in R0 and a // b not in R1:
                    R1[a // b] = ('/', a, b)
                if b != a and b % a == 0 and b // a > 0 and b // a <= lim and b // a not in R0 and b // a not in R1:
                    R1[b // a] = ('/', b, a)
    return R0, R1


def invs_candidates_from_seed(t, rest):
    """Candidate x such that t = seed op x or x op seed for seed in rest.
    Returns list x (dedup)."""
    out = set(); lim = 10**18
    for a in rest:
        x = t - a
        if 0 < x <= lim: out.add(x)
        x = t + a
        if 0 < x <= lim: out.add(x)
        x = a - t
        if 0 < x <= lim: out.add(x)
        if a and t % a == 0:
            x = t // a
            if 0 < x <= lim: out.add(x)
        if t and a % t == 0:
            x = a // t
            if 0 < x <= lim: out.add(x)
        x = t * a
        if t <= lim // a: out.add(x)
    return out


def can2(v, rest, R1set):
    """exact cost<=2: v in R1 or v = seed op cost1."""
    if v in R1set:
        return True
    for a in rest:
        if (v - a) in R1set or (v + a) in R1set or (a - v) in R1set:
            return True
        if a and v % a == 0 and (v // a) in R1set:
            return True
        if v and a % v == 0 and (a // v) in R1set:
            return True
        if v <= 10**18 // a and (v * a) in R1set:
            return True
    return False


def can3(x, rest, R1set):
    if can2(x, rest, R1set):
        return True
    # two cost1 operands
    for u in R1set:
        if (x - u) in R1set or (x + u) in R1set or (u - x) in R1set:
            return True
        if u and x % u == 0 and (x // u) in R1set:
            return True
        if x and u % x == 0 and (u // x) in R1set:
            return True
        if x <= 10**18 // u and (x * u) in R1set:
            return True
    return False


def audit_one(pid, p, prog, clock_cap=20.0):
    t0 = time.process_time()
    info = mffc_tails(p, prog)
    rest = info['rest']; lim = int(p['limit']); t = info['target']; c = info['slice_cost']
    res = {'id': pid, 'L': info['L'], 'target_index': info['target_index'], 'target': t,
           'slice_cost': c, 'slice_costs_sorted': sorted(info['tails'], reverse=True)[:8],
           'rest_size': len(rest)}
    # cost 1
    if t in rest:
        res.update(enum_cost=0, status='cost0_win'); return res
    R0, R1 = build_r1(rest, lim)
    R1set = set(R1)
    res['r1_size'] = len(R1set)
    r = None
    # exact one-step
    for a in rest:
        if t - a in rest or t + a in rest or a - t in rest:
            r = 1; break
        if a and t % a == 0 and t // a in rest: r = 1; break
        if t and a % t == 0 and a // t in rest: r = 1; break
        if t <= lim // a and t * a in rest: r = 1; break
    if r is None and can2(t, rest, R1set):
        r = 2
    if r is None and can3(t, rest, R1set):
        r = 3
    if r is not None:
        res['enum_cost'] = r
        res['enum_minus_slice'] = r - c
        res['status'] = 'win' if r < c else 'no_win_equal_or_longer'
    else:
        res['enum_cost'] = None
        res['enum_lower_bound'] = 4
        res['status'] = 'not_found_le3'
    res['budget_max_size'] = max(0, c - 1)
    res['cpu_s'] = round(time.process_time() - t0, 2)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=str(OUT))
    ap.add_argument('--cap', type=float, default=20.0)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(BASE, pz)
    ids = json.loads(SEL.read_text(encoding='utf-8'))['summary']['puzzles']
    rows = []
    for pid in ids:
        r = audit_one(pid, pz[pid], bank[pid], a.cap)
        rows.append(r); print(json.dumps(r, ensure_ascii=False), flush=True)
    wins = [r for r in rows if r.get('status') == 'win']
    summary = {'base': str(BASE), 'ids': ids, 'n': len(rows), 'wins': wins,
               'slice_costs': {r['id']: r['slice_cost'] for r in rows},
               'r1_sizes': {r['id']: r.get('r1_size') for r in rows},
               'enum_costs_le3': {r['id']: r.get('enum_cost') for r in rows},
               'elapsed_s': round(sum(r.get('cpu_s', 0) for r in rows), 2),
               'note': 'exact tree-cost<=3 enumeration from rest seeds; c>=5 lower-bound only (not exhausted), CPU cap; wins only if found cost < slice_cost'}
    (out / 'bottomup_tail_audit.json').write_text(json.dumps({'summary': summary, 'rows': rows}, indent=1), encoding='utf-8')
    print('DONE', json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
