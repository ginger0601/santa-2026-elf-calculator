# -*- coding: utf-8 -*-
"""R64 board 2: post-optimizer with one equivalent replacement (PLAN.md section 2).

A = rewrite.py search (single deletion, two old values -> one new value).
B = same search plus one equal-cost replacement u -> h, then a second 2->1
    rebuild restricted to the neighbourhood of h's new users and u's old
    upstream/downstream values.  Candidates are scheduled in both parent (P)
    and low-peak archive (Q) orders, then repacked with tail_join.repack.
"""
import argparse
import hashlib
import json
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

ROOT = Path(r'D:/space/codex')
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'solvers' / 'workbuddy'))

import frontier
from rewrite import audit, deletion_masks, new_helpers, rescued, triples
from splice import recipes, schedule
from tail_join import repack

OPS = {'+': lambda a, b: a + b, '-': lambda a, b: a - b,
       '*': lambda a, b: a * b, '/': lambda a, b: a // b}

PILOT8 = ['scored_0117', 'scored_0257', 'scored_0508', 'scored_0204',
          'scored_0494', 'scored_0580', 'scored_0400', 'scored_0442']


def order_of(puzzle, program):
    regs = list(puzzle['start']) + [None] * (48 - len(puzzle['start']))
    out, seen = [], set(puzzle['start'])
    for op, i, j, d in program:
        v = OPS[op](regs[i], regs[j])
        regs[d] = v
        if v not in seen:
            seen.add(v)
            out.append(v)
    return out


def recipe_edges(puzzle, program):
    edges = set()
    for v, (op, a, b) in recipes(puzzle, program).items():
        if op in '+*':
            a, b = sorted((a, b))
        edges.add((v, op, a, b))
    return edges


def canon_recipe(op, a, b):
    if op in '+*':
        a, b = sorted((a, b))
    return op, a, b


def choose_q(puzzle, P, candidates):
    """PLAN 2.1: same recipes, then same valueset, then other equal-length;
    within a class lowest peak, then smallest original index."""
    L = len(P)
    start = set(puzzle['start'])
    Vp = set(frontier.replay(puzzle, P))
    ep = recipe_edges(puzzle, P)
    same_rec, same_vs, other = [], [], []
    for idx, Q in enumerate(candidates):
        if not isinstance(Q, list) or len(Q) != L:
            continue
        try:
            vals = frontier.replay(puzzle, Q)
        except ValueError:
            continue
        if len(Q) - len(vals - start) != 0:
            continue  # equal length and no duplicate-produced values
        peak = frontier.peak_live(Q)
        if peak >= 48:
            continue
        item = (peak, idx)
        if recipe_edges(puzzle, Q) == ep:
            same_rec.append(item)
        elif set(vals) == Vp:
            same_vs.append(item)
        else:
            other.append(item)
    for name, pool_ in (('same_recipes', same_rec), ('same_valueset', same_vs), ('other', other)):
        if pool_:
            peak, idx = min(pool_)
            return idx, peak, name
    return None


def build_graph(puzzle, values, pref=None):
    """Derivations for values from start, preferring pref recipes in their
    topological order, then any ready derivation.  Returns the ancestor-closed
    graph of the goals (needed instructions only), or None if unreachable."""
    start = set(puzzle['start'])
    goals = puzzle['goal']
    values = set(values)
    idx = {}
    for v, op, a, b in triples(values):
        idx.setdefault(v, []).append((op, a, b))
    if pref:
        pref = {v: (op, a, b) for v, (op, a, b) in pref.items()
                if v in values and v not in start}
    pref_order = list(pref) if pref else []
    ready = set(start)
    graph = {}
    remaining = [v for v in values if v not in ready]

    def usable(t):
        op, a, b = t
        return a in ready and b in ready and (
            op in '+*' or (op == '-' and a > b) or (op == '/' and b and a % b == 0))

    while remaining:
        assigned = set()
        # 1) preferred recipes in their own topological order
        for v in pref_order:
            if v in ready or v not in values or v not in remaining:
                continue
            t = pref.get(v)
            if t is not None and usable(t):
                graph[v] = t
                ready.add(v)
                assigned.add(v)
        # 2) any ready derivation for the rest
        for v in sorted(v for v in remaining if v not in assigned):
            for t in idx.get(v, ()):
                if usable(t):
                    graph[v] = t
                    ready.add(v)
                    assigned.add(v)
                    break
        if not assigned:
            break
        remaining = [v for v in remaining if v not in assigned]
    if goals - ready:
        return None
    need = set()
    stack = [t for t in goals if t not in start]
    while stack:
        v = stack.pop()
        if v in need or v in start:
            continue
        if v not in graph:
            return None
        need.add(v)
        _, a, b = graph[v]
        stack.append(a)
        stack.append(b)
    return {v: graph[v] for v in need}


def graph_sig(g):
    return frozenset((v, g[v][0], g[v][1], g[v][2]) for v in g)


def replay_ok(puzzle, prog):
    if prog is None:
        return False
    try:
        frontier.replay(puzzle, prog)
        return True
    except ValueError:
        return False


def solve_A(puzzle, P, budget, seed):
    t0 = time.process_time()
    w0 = time.time()
    stats, best = audit(puzzle, P)
    ok = replay_ok(puzzle, best)
    return {
        'cpu_s': round(time.process_time() - t0, 4),
        'wall_s': round(time.time() - w0, 4),
        'parent_len': len(P),
        'best_len': len(best) if ok else len(P),
        'saved': len(P) - len(best) if ok else 0,
        'valid': ok,
        'audit_stats': stats,
        'program': best if ok and len(best) < len(P) else None,
    }


def solve_B(puzzle, P, Q, budget, seed):
    t0 = time.process_time()
    w0 = time.time()
    deadline = t0 + budget
    L = len(P)
    start = set(puzzle['start'])
    goals = puzzle['goal']
    limit = puzzle['limit']
    V = set(frontier.replay(puzzle, P))
    assert len(P) == len(V - start)
    P_pref = recipes(puzzle, P)
    Q_pref = recipes(puzzle, Q)
    P_order = order_of(puzzle, P)
    Q_order = order_of(puzzle, Q)
    prefs = [('P', P_pref), ('Q', Q_pref)]
    orders = [('P', P_order), ('Q', Q_order)]
    stats = defaultdict(int)
    best = [list(P)]
    seen_valuesets = set()
    seen_graphs = {}  # graph_sig -> True (per valueset eval dedup handled inside)
    truncated = [False]

    def eval_valueset(Vcand, tag):
        """Return whether a strictly shorter valid program was found."""
        key = frozenset(Vcand)
        if key in seen_valuesets:
            return False
        seen_valuesets.add(key)
        stats['eval_' + tag] += 1
        graphs = []
        sigs = set()
        for pname, pref in prefs:
            g = build_graph(puzzle, Vcand, pref)
            if g is None:
                continue
            s = graph_sig(g)
            if s in sigs:
                continue
            sigs.add(s)
            graphs.append((pname, g))
        if not graphs:
            stats['arith_fail'] += 1
            return False
        shorter_found = False
        for pname, g in graphs:
            n = len(g)
            if n >= L:
                stats['arith_not_shorter'] += 1
                continue
            stats['arith_shorter'] += 1
            stats['arith_saved'] += L - n
            sched = {}
            sched_raw = {}
            for oname, order in orders:
                prog = schedule(puzzle, g, {}, (), preferred=order)
                if replay_ok(puzzle, prog):
                    sched[oname] = prog
                    sched_raw[oname] = prog
                    stats['sched_' + oname + '_ok'] += 1
            if not sched:
                for oname, order in orders:
                    prog = repack(puzzle, g, order, width=120, seed=seed)
                    if replay_ok(puzzle, prog):
                        sched['repack_' + oname] = prog
                        stats['repack_' + oname + '_ok'] += 1
            if sched:
                p_ok = 'P' in sched or 'repack_P' in sched
                q_ok = 'Q' in sched or 'repack_Q' in sched
                if q_ok and not p_ok:
                    stats['q_only'] += 1
                    if sched_raw.get('Q') is not None:
                        stats['q_only_sched'] += 1
                    else:
                        stats['q_only_repack'] += 1
                best_here = min(sched.values(), key=len)
                if len(best_here) < L:
                    stats['legal_short'] += 1
                    shorter_found = True
                    if len(best_here) < len(best[0]):
                        best[0] = best_here
        return shorter_found

    # 1) identical search to A (single deletion, 2 old -> 1 new)
    direct_stats, direct_best = audit(puzzle, P)
    stats['direct_saved'] = direct_stats.get('saved', 0)
    if replay_ok(puzzle, direct_best) and len(direct_best) < len(best[0]):
        best[0] = direct_best
    if time.process_time() > deadline:
        truncated[0] = True

    # 2) one equivalent replacement u -> h
    helpers = sorted(V - start - goals)
    reach, allowed, uses = deletion_masks(start, V, helpers)
    first, multiple = new_helpers(V, limit)
    states = {}
    eq_bits = 0
    for h, pair in first.items():
        if time.process_time() > deadline:
            truncated[0] = True
            break
        pairs = multiple.get(h, [pair])
        m = rescued(h, pairs, goals, reach, allowed, uses, minimum=1)
        eq_bits += m.bit_count()
        while m:
            bit = m & -m
            u = helpers[bit.bit_length() - 1]
            m -= bit
            key = frozenset((V - {u}) | {h})
            if key not in states:
                states[key] = (h, u)
    stats['eq_bits'] = eq_bits
    stats['eq_states_dedup'] = len(states)

    P_edges = recipe_edges(puzzle, P)
    ranked = []
    for key, (h, u) in states.items():
        if time.process_time() > deadline:
            truncated[0] = True
            break
        V1 = set(key)
        g1 = build_graph(puzzle, V1, P_pref)
        if g1 is None:
            stats['eq_arith_fail'] += 1
            continue
        stats['eq_arith_ok'] += 1
        h_used = h in g1 or any(h == a or h == b for _, a, b in g1.values())
        changed = 0
        for v, (op, a, b) in g1.items():
            if (v,) + canon_recipe(op, a, b) not in P_edges:
                changed += 1
        ranked.append(((0 if len(g1) < L else 1, 0 if h_used else 1,
                        len(g1), changed, h, u), key, h, u, g1))
    ranked.sort(key=lambda r: r[0])
    kept = ranked[:32]
    stats['eq_states_kept'] = len(kept)
    stats['eq_states_over_cap'] = max(0, len(ranked) - len(kept))

    def near_pair(a, b, g, NB, V1):
        if a in NB or b in NB:
            return True
        # g can also be adjacent if it helps build a neighbourhood value.
        for y in NB:
            if y <= 1:
                continue
            xs = {y - g, y + g, g - y, y * g}
            if g and y % g == 0:
                xs.add(y // g)
            if y and g % y == 0:
                xs.add(g // y)
            for x in xs:
                if x <= 0 or x == g or x == a or x == b or x not in V1:
                    continue
                if (g + x == y or abs(g - x) == y or g * x == y
                        or (x and g % x == 0 and g // x == y)
                        or (g and x % g == 0 and x // g == y)):
                    return True
        return False

    for _, key, h, u, g1 in kept:
        if time.process_time() > deadline:
            truncated[0] = True
            break
        V1 = set(key)
        stats['eq_states_evaluated'] += 1
        # equivalence state itself could already be shorter (dead values)
        if eval_valueset(V1, 'v1'):
            stats['eq_direct_short'] += 1
            continue  # already shorter than parent
        if time.process_time() > deadline:
            truncated[0] = True
            break

        helpers1 = sorted(V1 - start - goals)
        reach1, allowed1, uses1 = deletion_masks(start, V1, helpers1)
        full = (1 << len(helpers1)) - 1
        direct = full
        for t in goals:
            direct &= reach1[t]
        cands = []
        for i, v in enumerate(helpers1):
            if direct & (1 << i):
                cands.append((0, 0, (V1 - {v}, 'single', (v,))))
        Gp = P_pref
        new_users_h = {v for v, (op, a, b) in g1.items() if a == h or b == h}
        old_users_u = {v for v, (op, a, b) in Gp.items() if a == u or b == u}
        ops_u = set(Gp[u][1:]) if u in Gp else set()
        operands_new = set()
        for v in new_users_h:
            operands_new.update(g1[v][1:])
        operands_old = set()
        for v in old_users_u:
            if v in Gp:
                operands_old.update(Gp[v][1:])
        NB = {h, u} | new_users_h | old_users_u | ops_u | operands_new | operands_old
        users1 = Counter()
        for v, (op, a, b) in g1.items():
            users1[a] += 1
            if b != a:
                users1[b] += 1
        first1, multiple1 = new_helpers(V1, limit)
        checked = 0
        for g, pair in first1.items():
            checked += 1
            if (checked & 255) == 0 and time.process_time() > deadline:
                truncated[0] = True
                break
            if g == u:
                stats['forbid_swapback'] += 1
                continue
            pairs = multiple1.get(g, [pair])
            m = rescued(g, pairs, goals, reach1, allowed1, uses1, minimum=2)
            if m.bit_count() < 2:
                continue
            rem = [v for i, v in enumerate(helpers1) if m & (1 << i)]
            for a, b in combinations(rem, 2):
                stats['pairs2_total'] += 1
                if not near_pair(a, b, g, NB, V1):
                    stats['pairs2_non_near'] += 1
                    continue
                stats['pairs2_near'] += 1
                V2 = (V1 - {a, b}) | {g}
                score = int(users1.get(a, 0) == 1) + int(users1.get(b, 0) == 1)
                cands.append((-score, 0, (V2, 'pair2to1', (a, b, g))))
        cands.sort(key=lambda c: (c[0], c[1], str(c[2][2])))
        for _, _, (V2, kind, info) in cands:
            if time.process_time() > deadline:
                truncated[0] = True
                break
            k2 = frozenset(V2)
            if k2 in seen_valuesets:
                stats['second_dup'] += 1
                continue
            stats['second_' + kind] += 1
            eval_valueset(V2, 'second_' + kind)

    ok = replay_ok(puzzle, best[0])
    final = best[0] if ok else list(P)
    return {
        'budget_s': budget,
        'cpu_s': round(time.process_time() - t0, 4),
        'wall_s': round(time.time() - w0, 4),
        'parent_len': L,
        'best_len': len(final),
        'saved': L - len(final),
        'valid': ok and len(final) <= L,
        'truncated': bool(truncated[0]),
        'stats': dict(stats),
        'direct_audit_stats': direct_stats,
        'program': final if len(final) < L else None,
    }


def run_one(pid, P, candidates, budget, seed):
    puz = frontier.load_puzzles(Path(r'D:/space/codex/data/puzzles.csv'))
    puzzle = puz[pid]
    L = len(P)
    peakP = frontier.peak_live(P)
    qinfo = choose_q(puzzle, P, candidates)
    if qinfo is None:
        return {'id': pid, 'error': 'no Q', 'parent_len': L, 'peak_P': peakP}
    qidx, qpeak, qcat = qinfo
    Q = candidates[qidx]
    # regression assertions: P and Q replay, same length
    frontier.replay(puzzle, P)
    frontier.replay(puzzle, Q)
    A = solve_A(puzzle, P, budget, seed)
    B = solve_B(puzzle, P, Q, budget, seed)
    a_len = A['best_len']
    b_len = B['best_len']
    rec = {
        'id': pid,
        'parent_len': L,
        'peak_P': peakP,
        'Q': {'idx': qidx, 'peak': qpeak, 'category': qcat, 'len': len(Q),
              'sha256_16': hashlib.sha256(json.dumps(Q, separators=(',', ':')).encode()).hexdigest()[:16]},
        'A': A,
        'B': B,
        'winner': 'B' if b_len < a_len else ('A' if a_len < b_len else 'tie'),
        'merged_len': min(a_len, b_len),
        'gain_vs_parent': L - min(a_len, b_len),
    }
    # keep only winning program bodies (avoid bloating results)
    win = None
    if b_len < L:
        win = B['program']
    elif a_len < L:
        win = A['program']
    if win is not None:
        rec['program_sha256_16'] = hashlib.sha256(
            json.dumps(win, separators=(',', ':')).encode()).hexdigest()[:16]
        rec['program'] = win
    else:
        rec['program'] = None
    return rec


def selftest():
    """Graph reconstruction and Q-rule reproducibility on real parent programs."""
    full = frontier.load_puzzles(Path(r'D:/space/codex/data/puzzles.csv'))
    base = frontier.read_bank(Path(r'D:/space/codex/submissions/local-verified-124146/candidate.csv'), full)
    for pid in ['scored_0117', 'scored_0257', 'scored_0508']:
        P = base[pid]
        g = build_graph(full[pid], set(frontier.replay(full[pid], P)), recipes(full[pid], P))
        assert g is not None and len(g) == len(P), (pid, len(g) if g else None, len(P))
        prog = schedule(full[pid], g, {}, (), preferred=order_of(full[pid], P))
        assert replay_ok(full[pid], prog) and len(prog) == len(P), pid
    # pickled Q rule reproducibility on 0117
    pool = json.load(open(r'D:/space/codex/data/wb_r61/pool.json', encoding='utf-8'))
    q = choose_q(full['scored_0117'], base['scored_0117'], pool['scored_0117'])
    assert q == (0, 40, 'same_recipes'), q
    return {'status': 'ok', '0117_Q': q}


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('selftest')
    p_one = sub.add_parser('one')
    p_one.add_argument('--id', default='scored_0117')
    p_one.add_argument('--budget', type=float, default=20.0)
    p_one.add_argument('--seed', type=int, default=6201)
    p_bench = sub.add_parser('bench')
    p_bench.add_argument('--out', type=Path, required=True)
    p_bench.add_argument('--budget', type=float, default=20.0)
    p_bench.add_argument('--seed', type=int, default=6201)
    p_bench.add_argument('--workers', type=int, default=8)
    p_bench.add_argument('--ids', default=','.join(PILOT8))
    args = ap.parse_args()

    if args.cmd == 'selftest':
        out = selftest()
    elif args.cmd == 'one':
        puz = frontier.load_puzzles(Path(r'D:/space/codex/data/puzzles.csv'))
        base = frontier.read_bank(Path(r'D:/space/codex/submissions/local-verified-124146/candidate.csv'), puz)
        pool = json.load(open(r'D:/space/codex/data/wb_r61/pool.json', encoding='utf-8'))
        out = run_one(args.id, base[args.id], pool[args.id], args.budget, args.seed)
    else:
        ids = [x for x in args.ids.split(',') if x]
        puz = frontier.load_puzzles(Path(r'D:/space/codex/data/puzzles.csv'))
        base = frontier.read_bank(Path(r'D:/space/codex/submissions/local-verified-124146/candidate.csv'), puz)
        pool = json.load(open(r'D:/space/codex/data/wb_r61/pool.json', encoding='utf-8'))
        args.out.mkdir(parents=True, exist_ok=False)
        t0 = time.time()
        recs = []
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(run_one, pid, base[pid], pool[pid], args.budget, args.seed): pid for pid in ids}
            for fut in futs:
                try:
                    recs.append(fut.result())
                except Exception as e:  # keep honest failure record
                    recs.append({'id': futs[fut], 'error': repr(e)})
        recs.sort(key=lambda r: r['id'])
        wall = time.time() - t0
        patch = {}
        with (args.out / 'results.jsonl').open('w', encoding='utf-8') as f:
            for r in recs:
                prog = r.get('program')
                slim = {k: v for k, v in r.items() if k != 'program'}
                slim['has_program'] = prog is not None
                f.write(json.dumps(slim, ensure_ascii=False) + '\n')
                if prog is not None:
                    patch[r['id']] = prog
                    (args.out / (r['id'] + '.json')).write_text(json.dumps(r, ensure_ascii=False), encoding='utf-8')
        if patch:
            frontier.write_bank(args.out / 'patch.csv', patch)
        agg = Counter()
        a_saved = b_saved = a_len_sum = b_len_sum = parent_sum = 0
        for r in recs:
            if 'error' in r:
                continue
            parent_sum += r['parent_len']
            a_len_sum += r['A']['best_len']
            b_len_sum += r['B']['best_len']
            a_saved += r['A']['saved']
            b_saved += r['B']['saved']
            for k, v in r['B']['stats'].items():
                agg[k] += v
        summary = {
            'budget_s': args.budget, 'seed': args.seed, 'workers': args.workers,
            'wall_s': round(wall, 2), 'puzzles': len(ids),
            'parent_sum': parent_sum,
            'A_sum': a_len_sum, 'B_sum': b_len_sum,
            'A_saved': a_saved, 'B_saved': b_saved,
            'merged_gain': parent_sum - min(a_len_sum, b_len_sum),
            'A_cpu_sum': round(sum(r['A']['cpu_s'] for r in recs if 'A' in r), 2),
            'B_cpu_sum': round(sum(r['B']['cpu_s'] for r in recs if 'B' in r), 2),
            'wins_B': sum(1 for r in recs if r.get('winner') == 'B'),
            'wins_A': sum(1 for r in recs if r.get('winner') == 'A'),
            'ties': sum(1 for r in recs if r.get('winner') == 'tie'),
            'truncated': [r['id'] for r in recs if r.get('B', {}).get('truncated')],
            'B_stats_sum': dict(agg),
            'errors': [r for r in recs if 'error' in r],
        }
        (args.out / 'summary.json').write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding='utf-8')
        out = summary
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
