# -*- coding: utf-8 -*-
"""Two-point exact cancellation constructor (PLAN 2026-12-22, board 3).

Given a parent program, pick two non-ancestor intermediate nodes u, v whose
sensitivity vectors are parallel.  Change both: u' = u + (e/g) t,
v' = v - (d/g) t.  Check the exact first-order propagation through the parent
DAG, rebuild the changed suffix, construct u' and v' from K (start values plus
retained parent results independent of u, v) with few new instructions, and
schedule/replay the resulting full program.  Group A restricts every computed
value to the same-puzzle start/parent/archive integer union; group B removes
that restriction while keeping A's generation order.
"""
import argparse
import hashlib
import json
import math
import random
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(r'D:/space/codex')
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'solvers' / 'workbuddy'))

import frontier
import splice
import tail_join

OPS4 = ('+', '-', '*', '/')
PILOT24 = [f'scored_{i:04d}' for i in [992, 117, 508, 580, 494, 204, 729, 581,
                                        993, 257, 251, 876, 90, 49, 859, 698,
                                        405, 450, 129, 610, 69, 982, 331, 36]]
MAX_WITNESS = 4
MAX_DERIVS = 8


def calc(op, a, b):
    if op == '+':
        return a + b
    if op == '-':
        return a - b if a > b else None
    if op == '*':
        return a * b
    if op == '/':
        return a // b if b and a % b == 0 else None
    raise ValueError(op)


def insts_of(puzzle, program, keep_states=False):
    regs = list(puzzle['start']) + [None] * (48 - len(puzzle['start']))
    inst = []
    states = []
    for op, i, j, d in program:
        if keep_states:
            states.append(list(regs))
        a, b = regs[i], regs[j]
        y = calc(op, a, b)
        if y is None or y < 1:
            raise ValueError('illegal parent instruction')
        regs[d] = y
        inst.append((y, op, a, b))
    return inst, states


def program_value_set(puzzle, program):
    vals = set(puzzle['start'])
    regs = list(puzzle['start']) + [None] * (48 - len(puzzle['start']))
    for op, i, j, d in program:
        a, b = regs[i], regs[j]
        y = calc(op, a, b)
        regs[d] = y
        vals.add(y)
    return vals


def ceil_div(a, b):
    # b > 0
    return -((-a) // b)


def prepare(puzzle, P, pool_list, group):
    inst, states = insts_of(puzzle, P, keep_states=True)
    L = len(inst)
    start = list(puzzle['start'])
    S = set(start)
    goals = list(puzzle['goal'])
    limit = puzzle['limit']
    graph = {}
    pos = {}
    for pc, (y, op, a, b) in enumerate(inst):
        if y in S or y in graph:
            raise ValueError('duplicate parent value')
        graph[y] = (op, a, b)
        pos[y] = pc
    # observation points: targets and division inputs that are produced values
    obs = set(goals)
    for y, op, a, b in inst:
        if op == '/':
            if a in graph:
                obs.add(a)
            if b in graph:
                obs.add(b)
    obs -= S
    obslist = sorted(obs)
    oid = {v: k for k, v in enumerate(obslist)}
    s = {v: {oid[v]: 1} for v in obslist}

    def addto(x, sy, mul):
        if mul == 0:
            return
        sx = s.get(x)
        if sx is None:
            sx = {}
            s[x] = sx
        if mul == 1:
            for k, val in sy.items():
                nv = sx.get(k, 0) + val
                if nv:
                    sx[k] = nv
                elif k in sx:
                    del sx[k]
        elif mul == -1:
            for k, val in sy.items():
                nv = sx.get(k, 0) - val
                if nv:
                    sx[k] = nv
                elif k in sx:
                    del sx[k]
        else:
            for k, val in sy.items():
                nv = sx.get(k, 0) + val * mul
                if nv:
                    sx[k] = nv
                elif k in sx:
                    del sx[k]

    for y, op, a, b in reversed(inst):
        sy = s.get(y)
        if not sy:
            continue
        if op == '+':
            addto(a, sy, 1)
            addto(b, sy, 1)
        elif op == '-':
            addto(a, sy, 1)
            addto(b, sy, -1)
        elif op == '*':
            addto(a, sy, b)
            addto(b, sy, a)
        # division inputs are observations; no propagation

    N = len(obslist)

    def norm(sy):
        dense = [0] * N
        for k, val in sy.items():
            dense[k] = val
        g = 0
        for val in dense:
            g = math.gcd(g, abs(val))
        if g == 0:
            return None, 0
        w = tuple(val // g for val in dense)
        for val in w:
            if val != 0:
                if val < 0:
                    return tuple(-x for x in w), -g
                return w, g
        return None, 0

    byw = {}
    for pc, (y, op, a, b) in enumerate(inst):
        if y in obs:
            continue
        sy = s.get(y)
        if not sy:
            continue
        w, dv = norm(sy)
        if w is None:
            continue
        byw.setdefault(w, []).append((pc, y, dv))

    anc = {}
    for pc, (y, op, a, b) in enumerate(inst):
        m = 1 << pc
        if a in anc:
            m |= anc[a]
        if b in anc:
            m |= anc[b]
        anc[y] = m

    # archive value union for A filter and out-of-pool stats
    archive_values = set(S) | set(graph)
    pool_valid = 0
    for q in pool_list:
        if not isinstance(q, list):
            continue
        try:
            frontier.replay(puzzle, q)
            pool_valid += 1
        except ValueError:
            continue
        archive_values |= program_value_set(puzzle, q)
    archive_values |= set(obslist)

    raw_pairs = 0
    nodep_pairs = 0
    exact_pairs = []
    cdist = Counter()
    for w, lst in byw.items():
        n = len(lst)
        for i in range(n):
            pc1, y1, d1 = lst[i]
            for j in range(i + 1, n):
                pc2, y2, d2 = lst[j]
                raw_pairs += 1
                if (anc[y1] >> pc2) & 1 or (anc[y2] >> pc1) & 1:
                    continue
                nodep_pairs += 1
                g = math.gcd(abs(d1), abs(d2))
                alpha = d2 // g
                beta = -(d1 // g)
                # exact propagation check
                c = {}
                ok = True
                for y, op, a, b in inst:
                    if y == y1:
                        c[y] = alpha
                        continue
                    if y == y2:
                        c[y] = beta
                        continue
                    ca = c.get(a, 0)
                    cb = c.get(b, 0)
                    if op == '+':
                        cy = ca + cb
                    elif op == '-':
                        cy = ca - cb
                    elif op == '*':
                        if ca and cb:
                            ok = False
                            break
                        cy = b * ca + a * cb
                    else:
                        if ca or cb:
                            ok = False
                            break
                        cy = 0
                    if cy:
                        c[y] = cy
                if not ok:
                    continue
                if any(c.get(t, 0) for t in goals):
                    continue
                if any(c.get(y, 0) for y, op, a, b in inst if op == '/'):
                    continue
                # bounds for t
                lo = None
                hi = None
                for y, cy in c.items():
                    if cy > 0:
                        l = ceil_div(1 - y, cy)
                        h = (limit - y) // cy
                    elif cy < 0:
                        k = -cy
                        l = ceil_div(y - limit, k)
                        h = (y - 1) // k
                    else:
                        continue
                    lo = l if lo is None else max(lo, l)
                    hi = h if hi is None else min(hi, h)
                if lo is None or lo > hi:
                    continue
                # R / C / K
                R = set()
                stack = list(goals)
                while stack:
                    wv = stack.pop()
                    if wv in S or wv == y1 or wv == y2 or wv in R:
                        continue
                    if wv not in graph:
                        continue
                    R.add(wv)
                    _, aa, bb = graph[wv]
                    stack.append(aa)
                    stack.append(bb)
                C = L - len(R)
                K = set(S)
                for wv in R:
                    am = anc[wv]
                    if ((am >> pc1) & 1) == 0 and ((am >> pc2) & 1) == 0:
                        K.add(wv)
                K_list = sorted(K)
                K_set = set(K)
                cdist[C] += 1
                exact_pairs.append({
                    'u': y1, 'v': y2, 'pc_u': pc1, 'pc_v': pc2,
                    'd_u': d1, 'd_v': d2, 'alpha': alpha, 'beta': beta,
                    'c': c, 'R': R, 'C': C, 'K_list': K_list, 'K_set': K_set,
                    'lo': lo, 'hi': hi,
                })
    exact_pairs.sort(key=lambda p: (-p['C'], min(p['pc_u'], p['pc_v']),
                                     max(p['pc_u'], p['pc_v'])))
    return {
        'puzzle': puzzle, 'P': P, 'inst': inst, 'states': states,
        'L': L, 'start': start, 'S': S, 'goals': goals, 'limit': limit,
        'graph': graph, 'pos': pos, 'anc': anc,
        'raw_pairs': raw_pairs, 'nodep_pairs': nodep_pairs,
        'pairs': exact_pairs, 'cdist': dict(cdist),
        'archive_values': archive_values, 'pool_valid': pool_valid,
        'group': group, 'obs': obslist, 's': s,
    }


def build_one(K_list, K_set, limit, allowed):
    """One-instruction results from K with up to 4 distinct-input witnesses."""
    table = {}
    trunc = [0]

    def add(x, op, a, b):
        if x < 1 or x > limit or x in K_set:
            return
        if allowed is not None and x not in allowed:
            return
        w = table.get(x)
        key = (a, b) if a <= b else (b, a)
        if w is None:
            table[x] = [(op, a, b, key)]
        else:
            for _, _, _, kk in w:
                if kk == key:
                    return
            if len(w) < MAX_WITNESS:
                w.append((op, a, b, key))
            else:
                trunc[0] += 1

    n = len(K_list)
    plus_mul_add = add
    for i in range(n):
        a = K_list[i]
        for j in range(i, n):
            b = K_list[j]
            x = a + b
            if x <= limit:
                plus_mul_add(x, '+', a, b)
            x = a * b
            if x <= limit:
                plus_mul_add(x, '*', a, b)
            if a > b:
                plus_mul_add(a - b, '-', a, b)
                if a % b == 0:
                    plus_mul_add(a // b, '/', a, b)
            elif b > a:
                plus_mul_add(b - a, '-', b, a)
                if b % a == 0:
                    plus_mul_add(b // a, '/', b, a)
            else:
                if a % b == 0:
                    plus_mul_add(a // b, '/', a, b)
    return table, trunc[0]


def make_deriv_1(x, witness, K_set):
    if x in K_set:
        return None
    op, a, b, _ = witness
    return {x: (op, a, b)}


def merge_nodes(*dicts):
    out = {}
    for d in dicts:
        for k, v in d.items():
            if k in out and out[k] != v:
                return None
            out[k] = v
    return out


def extend_derivs(X, base_nodes, K_list, K_set, one, allowed, limit, max_add):
    """Derivations for X with <= max_add new instructions on top of base_nodes."""
    if X < 1 or X > limit:
        return []
    if allowed is not None and X not in allowed:
        return []
    avail_set = K_set | set(base_nodes)
    out = []
    seen = set()
    base_keys = list(base_nodes.keys())
    avail_list = K_list + base_keys
    emit_cap = MAX_DERIVS * 3

    def emit(nodes, addn):
        if len(out) >= emit_cap:
            return
        key = tuple(sorted(nodes.items()))
        if key in seen:
            return
        seen.add(key)
        out.append((nodes, addn))

    if X in avail_set:
        emit(dict(base_nodes), 0)
        return out
    if max_add <= 0:
        return out

    # 1 additional step: direct from K (one table)
    if X in one:
        for wit in one[X]:
            emit({**base_nodes, X: (wit[0], wit[1], wit[2])}, 1)

    # 1 additional step using a base value (solved in O(1) per op)
    if base_keys:
        for x in base_keys:
            forms = []
            k = X - x
            if k in avail_set:
                forms.append(('+', x, k))
            if X % x == 0:
                k = X // x
                if k in avail_set:
                    forms.append(('*', x, k))
            k = x - X
            if k > 0 and k in avail_set:
                forms.append(('-', x, k))
            k = X + x
            if k in avail_set:
                forms.append(('-', k, x))
            if X and x % X == 0:
                k = x // X
                if k in avail_set:
                    forms.append(('/', x, k))
            k = X * x
            if k <= limit and k in avail_set:
                forms.append(('/', k, x))
            for f in forms:
                if calc(f[0], f[1], f[2]) == X:
                    emit({**base_nodes, X: f}, 1)
    if max_add <= 1:
        out.sort(key=lambda pr: (pr[1], len(pr[0])))
        return out[:MAX_DERIVS]

    # local one-step values produced with at least one base value
    local = {}
    if base_keys:
        for x in base_keys:
            for k in avail_list:
                for op in OPS4:
                    v = calc(op, x, k)
                    if v is not None and v not in avail_set:
                        if allowed is None or v in allowed:
                            w = local.get(v)
                            if w is None:
                                local[v] = [(op, x, k)]
                            elif len(w) < MAX_WITNESS:
                                w.append((op, x, k))
                    if k != x:
                        v = calc(op, k, x)
                        if v is not None and v not in avail_set:
                            if allowed is None or v in allowed:
                                w = local.get(v)
                                if w is None:
                                    local[v] = [(op, k, x)]
                                elif len(w) < MAX_WITNESS:
                                    w.append((op, k, x))

    one_get = one.get
    local_get = local.get

    def try_z(z, formula):
        if z is None or z < 1 or z == X or z in avail_set:
            return
        wz = one_get(z)
        if wz:
            for wit in wz:
                emit({**base_nodes, z: (wit[0], wit[1], wit[2]), X: formula}, 2)
        wz = local_get(z)
        if wz:
            for wit in wz:
                emit({**base_nodes, z: wit, X: formula}, 2)

    for k in avail_list:
        # solve z for X = op(z, k) or op(k, z)
        z = X - k
        if z > 0:
            try_z(z, ('+', z, k))
        if k and X % k == 0:
            z = X // k
            try_z(z, ('*', z, k))
        z = X + k
        try_z(z, ('-', z, k))
        if k > X:
            z = k - X
            try_z(z, ('-', k, z))
        z = X * k
        if z <= limit:
            try_z(z, ('/', z, k))
        if X and k % X == 0:
            z = k // X
            try_z(z, ('/', k, z))
        # same operand final step z op z
        if X % 2 == 0:
            z = X // 2
            try_z(z, ('+', z, z))
        r = math.isqrt(X)
        if r * r == X:
            try_z(r, ('*', r, r))
        if X == 1:
            try_z(1, ('/', 1, 1))
        if len(out) >= emit_cap:
            break
    out.sort(key=lambda pr: (pr[1], len(pr[0])))
    return out[:MAX_DERIVS]


def schedule_order(puzzle, graph, preferred):
    """Topological order from preferred order then goals, with cycle check."""
    order = []
    done = set(puzzle['start'])
    visiting = set()

    def visit(v):
        if v in done:
            return True
        if v in visiting:
            return False
        if v not in graph:
            return False
        visiting.add(v)
        _, a, b = graph[v]
        if not visit(a) or not visit(b):
            return False
        visiting.remove(v)
        done.add(v)
        order.append(v)
        return True

    for v in preferred:
        if v in graph and v not in done:
            if not visit(v):
                return None
    for v in sorted(puzzle['goal']):
        if not visit(v):
            return None
    return order


def allocate_order(puzzle, graph, order):
    users = Counter()
    for v in order:
        op, a, b = graph[v]
        users[a] += 1
        users[b] += 1
    slots = {}
    for i, v in enumerate(puzzle['start']):
        if users.get(v, 0) > 0 and v not in slots:
            slots[v] = i
    free = set(range(48)) - set(slots.values())
    prog = []
    for v in order:
        op, a, b = graph[v]
        if a not in slots or b not in slots:
            return None
        i, j = slots[a], slots[b]
        for x in (a, b):
            users[x] -= 1
            if users[x] == 0 and x in slots:
                free.add(slots.pop(x))
        if not free:
            return None
        dest = min(free)
        free.remove(dest)
        prog.append([op, i, j, dest])
        if users.get(v, 0) > 0:
            slots[v] = dest
        else:
            free.add(dest)
    return prog


def assemble(prep, pair, t, D, seed):
    """Build full graph from retained R + derivations D + changed suffix."""
    puzzle = prep['puzzle']
    inst = prep['inst']
    graph = prep['graph']
    S = prep['S']
    limit = prep['limit']
    L = prep['L']
    u, v = pair['u'], pair['v']
    alpha, beta = pair['alpha'], pair['beta']
    c = pair['c']
    R = pair['R']
    K_set = pair['K_set']
    new_u = u + alpha * t
    new_v = v + beta * t
    if not (1 <= new_u <= limit and 1 <= new_v <= limit):
        return None, 'bounds'
    # check deriv keys are usable
    D2 = {}
    for k, (op, a, b) in D.items():
        if k in K_set:
            continue
        D2[k] = (op, a, b)
    if new_u not in K_set and new_u not in D2:
        return None, 'no_u_deriv'
    if new_v not in K_set and new_v not in D2:
        return None, 'no_v_deriv'
    # target values must match deriv targets
    new_map = {}
    for w in R:
        nw = w + c.get(w, 0) * t
        if not (1 <= nw <= limit):
            return None, 'bounds'
        new_map[w] = nw
    produced = set()
    # values produced by D nodes and by changed R nodes must be distinct
    for k in D2:
        if k in produced:
            return None, 'collision'
        produced.add(k)
    for w in R:
        nw = new_map[w]
        if nw in produced or nw in S:
            # allow exact same formula? reject for safety
            return None, 'collision'
        produced.add(nw)
    # new_u/new_v must be produced or in K; if produced by R node collision handled
    full = dict(D2)
    for w in R:
        op, a, b = graph[w]

        def tr(x):
            if x == u:
                return new_u
            if x == v:
                return new_v
            if x in new_map:
                return new_map[x]
            if x in S:
                return x
            if x in K_set:
                return x
            return None

        na = tr(a)
        nb = tr(b)
        if na is None or nb is None:
            return None, 'missing_input'
        nw = new_map[w]
        full[nw] = (op, na, nb)
    # prune from goals
    needed = set()
    vis = set()

    def pr(v):
        if v in S:
            return True
        if v in vis:
            return False
        if v not in full:
            return False
        vis.add(v)
        op, a, b = full[v]
        if not pr(a) or not pr(b):
            return False
        vis.remove(v)
        needed.add(v)
        return True

    for g in puzzle['goal']:
        if not pr(g):
            return None, 'cycle'
    pruned = {k: full[k] for k in needed}
    # quick length check only for win/equal handled by caller
    # preferred order: mapped parent order, inserting D nodes near u/v
    d_topo = []
    doneD = set()

    def visitD(x):
        if x in doneD:
            return
        op, a, b = D2[x]
        if a in D2 and a not in doneD:
            visitD(a)
        if b in D2 and b not in doneD:
            visitD(b)
        doneD.add(x)
        d_topo.append(x)

    for k in sorted(D2):
        visitD(k)
    pref = []
    d_inserted = False
    for pc, (y, op, a, b) in enumerate(inst):
        if (pc == pair['pc_u'] or pc == pair['pc_v']) and not d_inserted:
            pref.extend(d_topo)
            d_inserted = True
        if pc == pair['pc_u']:
            if new_u in pruned:
                pref.append(new_u)
            continue
        if pc == pair['pc_v']:
            if new_v in pruned:
                pref.append(new_v)
            continue
        if y in new_map:
            ny = new_map[y]
            if ny in pruned:
                pref.append(ny)
    if not d_inserted:
        pref.extend(d_topo)
    for k in d_topo:
        if k in pruned and k not in pref:
            pref.append(k)
    # dedupe pref preserving order
    seenp = set()
    pref2 = []
    for x in pref:
        if x not in seenp:
            seenp.add(x)
            pref2.append(x)
    order = schedule_order(puzzle, pruned, pref2)
    prog = None
    how = None
    if order is not None and len(order) == len(pruned):
        prog = allocate_order(puzzle, pruned, order)
        if prog is not None:
            how = 'schedule'
    if prog is None:
        try:
            prog = tail_join.repack(puzzle, pruned, pref2, width=12, seed=seed & 0xffff)
            if prog is not None:
                how = 'repack12'
        except Exception:
            prog = None
    if prog is None:
        try:
            prog = tail_join.repack(puzzle, pruned, pref2, width=64, seed=seed & 0xffff)
            if prog is not None:
                how = 'repack64'
        except Exception:
            prog = None
    if prog is None:
        return None, 'schedule_fail'
    try:
        frontier.replay(puzzle, prog)
    except ValueError:
        return None, 'replay_fail'
    return (prog, how, len(pruned)), None


def solve_task(args):
    pid, group, P, pool_list, budget, seed = args
    t0 = time.process_time()
    w0 = time.time()
    hard_deadline = t0 + budget
    cheap_end = t0 + min(5.0, budget * 0.25) if budget >= 1 else t0 + budget
    extra_end = t0 + budget - min(1.0, budget * 0.05)
    puzzle = frontier.load_puzzles(Path(str(ROOT / 'data' / 'puzzles.csv')))[pid]
    stats = Counter()
    result = {
        'id': pid, 'group': group, 'L': len(P), 'budget_s': budget,
        'seed': seed, 'pair_counts': {}, 'candidates': {},
        'timeout': False, 'stopped_on_win': False, 'best_len': None,
        'saved': 0, 'program': None, 'schedule': None, 'peak': None,
        'out_of_pool': None, 'first_win': None, 'stats': {},
        'pair_results': [],
    }
    try:
        prep = prepare(puzzle, P, pool_list, group)
    except Exception as e:
        result['error'] = 'prepare:' + repr(e)
        result['cpu_s'] = round(time.process_time() - t0, 3)
        result['wall_s'] = round(time.time() - w0, 3)
        return result
    L = prep['L']
    limit = prep['limit']
    allowed = prep['archive_values'] if group == 'A' else None
    result['pair_counts'] = {
        'raw': prep['raw_pairs'], 'nodep': prep['nodep_pairs'],
        'exact': len(prep['pairs']), 'cdist': prep['cdist'],
        'pool_valid': prep['pool_valid'],
    }
    pairs = prep['pairs']
    stats['pairs_total'] = len(pairs)
    best = [None]  # (len, prog, how, pair info, t, D, peak, outpool)

    def allowed_val(x):
        return allowed is None or x in allowed

    def attempt(pair, t, D, kind):
        if time.process_time() > hard_deadline:
            result['timeout'] = True
            return False
        if not (pair['lo'] <= t <= pair['hi']) or t == 0:
            return False
        nodes = D
        # prune D nodes unreachable from new targets quickly
        if len(nodes) >= pair['C']:
            stats['m_ge_C'] += 1
            return False
        try:
            res, why = assemble(prep, pair, t, nodes, seed)
        except Exception as e:
            stats['assemble_exc'] += 1
            return False
        if res is None:
            stats['fail_' + why] += 1
            return False
        prog, how, nlen = res
        if len(prog) != nlen:
            stats['len_mismatch'] += 1
        if len(prog) < L:
            stats['wins'] += 1
            vals = frontier.replay(puzzle, prog)
            peak = frontier.peak_live(prog)
            produced = set(vals) - set(prep['start'])
            outpool = sum(1 for x in produced if x not in prep['archive_values'])
            info = {
                'kind': kind, 'len': len(prog), 'saved': L - len(prog),
                'pair': [pair['pc_u'] + 1, pair['pc_v'] + 1],
                'u': pair['u'], 'v': pair['v'], 't': t, 'm': len(nodes),
                'C': pair['C'], 'peak': peak, 'out_of_pool': outpool,
                'schedule': how,
                'program_sha256_16': hashlib.sha256(
                    json.dumps(prog, separators=(',', ':')).encode()).hexdigest()[:16],
            }
            result['first_win'] = info
            result['best_len'] = len(prog)
            result['saved'] = L - len(prog)
            result['program'] = prog
            result['schedule'] = how
            result['peak'] = peak
            result['out_of_pool'] = outpool
            result['stopped_on_win'] = True
            return True
        if len(prog) == L:
            stats['legal_equal'] += 1
        else:
            stats['legal_longer'] += 1
        return False

    # cheap phase: 0/0, 0/1 for all pairs; 1/1 for C >= 3
    for pi, pair in enumerate(pairs):
        if result['stopped_on_win'] or time.process_time() > hard_deadline:
            result['timeout'] = time.process_time() > hard_deadline
            break
        u, v = pair['u'], pair['v']
        alpha, beta = pair['alpha'], pair['beta']
        lo, hi = pair['lo'], pair['hi']
        C = pair['C']
        K_list = pair['K_list']
        K_set = pair['K_set']
        one, one_trunc = build_one(K_list, K_set, limit, allowed)
        stats['one_tables'] += 1
        stats['one_values'] += len(one)
        stats['one_trunc'] += one_trunc
        stats['one_max'] = max(stats['one_max'], len(one))
        prec = {'pair': [pair['pc_u'] + 1, pair['pc_v'] + 1], 'C': C,
                'u': u, 'v': v, 'alpha': alpha, 'beta': beta,
                'K': len(K_list), 'one': len(one), 'hits': 0}
        seen_cand = set()
        tried_pair = 0

        def check_cand(uv_val, vv_val, t, nodes, kind):
            nonlocal tried_pair
            if uv_val != u + alpha * t or vv_val != v + beta * t:
                return False
            if not allowed_val(uv_val) or not allowed_val(vv_val):
                return False
            if t == 0 or not (lo <= t <= hi):
                return False
            key = (uv_val, vv_val, t, kind)
            if key in seen_cand:
                return False
            seen_cand.add(key)
            if len(nodes) >= C:
                return False
            stats['cand_' + kind] += 1
            tried_pair += 1
            return attempt(pair, t, nodes, kind)

        # special collapsed target u' == v'
        if alpha != beta and (v - u) % (alpha - beta) == 0:
            t0c = (v - u) // (alpha - beta)
            if t0c != 0 and lo <= t0c <= hi:
                x = u + alpha * t0c
                if x == v + beta * t0c and allowed_val(x):
                    if x in K_set:
                        if check_cand(x, x, t0c, {}, 'collapse0'):
                            result['pair_results'].append(prec)
                            break
                    elif x in one:
                        for wit in one[x]:
                            if check_cand(x, x, t0c, make_deriv_1(x, wit, K_set), 'collapse1'):
                                break
                        if result['stopped_on_win']:
                            result['pair_results'].append(prec)
                            break

        # 0+1 and 0+0 both directions
        for x in K_list:
            if result['stopped_on_win'] or time.process_time() > hard_deadline:
                break
            if (x - u) % alpha == 0:
                t = (x - u) // alpha
                if t != 0 and lo <= t <= hi:
                    y2 = v + beta * t
                    if allowed_val(y2):
                        if y2 in K_set:
                            if check_cand(x, y2, t, {}, '0+0'):
                                break
                        elif y2 in one:
                            for wit in one[y2]:
                                D = make_deriv_1(y2, wit, K_set)
                                if D is not None and check_cand(x, y2, t, D, '0+1'):
                                    break
                            if result['stopped_on_win']:
                                break
            if (x - v) % beta == 0:
                t = (x - v) // beta
                if t != 0 and lo <= t <= hi:
                    y2 = u + alpha * t
                    if allowed_val(y2):
                        if y2 in K_set:
                            if check_cand(y2, x, t, {}, '0+0'):
                                break
                        elif y2 in one:
                            for wit in one[y2]:
                                D = make_deriv_1(y2, wit, K_set)
                                if D is not None and check_cand(y2, x, t, D, '0+1'):
                                    break
                            if result['stopped_on_win']:
                                break
        if result['stopped_on_win']:
            result['pair_results'].append(prec)
            break
        # 1+1 for C >= 3
        if C >= 3 and time.process_time() <= hard_deadline:
            scanned = 0
            cap = 120000
            for x, wl in one.items():
                if result['stopped_on_win'] or time.process_time() > hard_deadline:
                    break
                if scanned >= cap:
                    stats['scan11_trunc'] += 1
                    break
                scanned += 1
                # x as u'
                if (x - u) % alpha == 0:
                    t = (x - u) // alpha
                    if t != 0 and lo <= t <= hi:
                        y2 = v + beta * t
                        if y2 in one and allowed_val(y2):
                            for w1 in wl:
                                D1 = make_deriv_1(x, w1, K_set)
                                if D1 is None:
                                    continue
                                if y2 == x:
                                    if check_cand(x, y2, t, D1, '1+1same'):
                                        break
                                else:
                                    for w2 in one[y2]:
                                        D2 = make_deriv_1(y2, w2, K_set)
                                        if D2 is None:
                                            continue
                                        D = merge_nodes(D1, D2)
                                        if D is not None:
                                            if check_cand(x, y2, t, D, '1+1'):
                                                break
                                    if result['stopped_on_win']:
                                        break
                                if result['stopped_on_win']:
                                    break
                if result['stopped_on_win']:
                    break
                # x as v'
                if (x - v) % beta == 0:
                    t = (x - v) // beta
                    if t != 0 and lo <= t <= hi:
                        y2 = u + alpha * t
                        if y2 in one and allowed_val(y2):
                            for w1 in wl:
                                D1 = make_deriv_1(x, w1, K_set)
                                if D1 is None:
                                    continue
                                if y2 == x:
                                    if check_cand(y2, x, t, D1, '1+1same'):
                                        break
                                else:
                                    for w2 in one[y2]:
                                        D2 = make_deriv_1(y2, w2, K_set)
                                        if D2 is None:
                                            continue
                                        D = merge_nodes(D1, D2)
                                        if D is not None:
                                            if check_cand(y2, x, t, D, '1+1'):
                                                break
                                    if result['stopped_on_win']:
                                        break
                                if result['stopped_on_win']:
                                    break
                if result['stopped_on_win']:
                    break
            stats['scan11_total'] += scanned
        prec['hits'] = tried_pair
        result['pair_results'].append(prec)
    # deep phase
    if not result['stopped_on_win'] and time.process_time() < extra_end:
        remaining_pairs = list(range(len(pairs)))
        for idx, pi in enumerate(remaining_pairs):
            if result['stopped_on_win'] or time.process_time() >= hard_deadline:
                result['timeout'] = time.process_time() > hard_deadline
                break
            pair = pairs[pi]
            C = pair['C']
            if C < 3:
                continue
            # per-pair slice: remaining time divided among remaining eligible pairs
            now = time.process_time()
            left_pairs = max(1, sum(1 for pj in remaining_pairs[idx:] if pairs[pj]['C'] >= 3))
            end_limit = min(extra_end if now < extra_end else hard_deadline,
                            now + max(0.05, (max(0.0, extra_end - now)) / left_pairs))
            if now >= extra_end:
                end_limit = now + max(0.05, (hard_deadline - now) / left_pairs)
            u, v = pair['u'], pair['v']
            alpha, beta = pair['alpha'], pair['beta']
            lo, hi = pair['lo'], pair['hi']
            K_list = pair['K_list']
            K_set = pair['K_set']
            one, one_trunc = build_one(K_list, K_set, limit, allowed)
            if time.process_time() > hard_deadline:
                result['timeout'] = True
                break
            stats['deep_tables'] += 1

            def deep_attempt(x_val, t, D, kind, pair=pair):
                return attempt(pair, t, D, kind)

            # 0+2: both directions from K
            stop_deep = False
            for x in K_list:
                if result['stopped_on_win'] or time.process_time() >= end_limit:
                    break
                if (x - u) % alpha == 0:
                    t = (x - u) // alpha
                    if t != 0 and lo <= t <= hi:
                        X = v + beta * t
                        if allowed_val(X) and X not in K_set and X not in one:
                            for D, addn in extend_derivs(X, {}, K_list, K_set, one, allowed, limit, 2):
                                if addn <= 2 and len(D) < C:
                                    stats['cand_0+2'] += 1
                                    if deep_attempt(x, t, D, '0+2'):
                                        stop_deep = True
                                        break
                if result['stopped_on_win'] or stop_deep:
                    break
                if (x - v) % beta == 0:
                    t = (x - v) // beta
                    if t != 0 and lo <= t <= hi:
                        X = u + alpha * t
                        if allowed_val(X) and X not in K_set and X not in one:
                            for D, addn in extend_derivs(X, {}, K_list, K_set, one, allowed, limit, 2):
                                if addn <= 2 and len(D) < C:
                                    stats['cand_0+2'] += 1
                                    if deep_attempt(x, t, D, '0+2'):
                                        stop_deep = True
                                        break
            if stop_deep or result['stopped_on_win']:
                continue
            # reserve part of a C>=5 pair's slice for 2+2
            if C >= 5:
                t_now = time.process_time()
                limit_12 = t_now + max(0.02, (end_limit - t_now) * 0.55)
            else:
                limit_12 = end_limit
            # 1+2 (cheap side in one table; target side <=2 extra)
            scanned_x = 0
            for x, wl in one.items():
                if result['stopped_on_win'] or time.process_time() >= limit_12:
                    stats['deep_trunc_pairs'] += 1
                    break
                scanned_x += 1
                base0 = make_deriv_1(x, wl[0], K_set)
                base_list = [base0] if base0 is not None else []
                for sign, val_u, val_v, other_old, coeff in (
                        ('u', x, None, v, beta), ('v', None, x, u, alpha)):
                    if sign == 'u':
                        if (x - u) % alpha:
                            continue
                        t = (x - u) // alpha
                        if t == 0 or not (lo <= t <= hi):
                            continue
                        X = v + beta * t
                    else:
                        if (x - v) % beta:
                            continue
                        t = (x - v) // beta
                        if t == 0 or not (lo <= t <= hi):
                            continue
                        X = u + alpha * t
                    if not allowed_val(X) or X in K_set or X in one or X == x:
                        continue
                    for base in base_list:
                        for D, addn in extend_derivs(X, base, K_list, K_set, one,
                                                     allowed, limit, 1 if C <= 3 else 2):
                            if len(D) < C:
                                stats['cand_1+2'] += 1
                                if deep_attempt(x if sign == 'v' else X,
                                                t, D, '1+2'):
                                    result['stopped_on_win'] = True
                                    break
                        if result['stopped_on_win']:
                            break
                    if result['stopped_on_win']:
                        break
                if result['stopped_on_win']:
                    break
            stats['deep_scan_x'] += scanned_x
            if result['stopped_on_win']:
                continue
            # 2+2 shared-intermediate / indexed match for C >= 5
            if C >= 5 and time.process_time() < end_limit:
                u_index = {}
                z_done = 0
                for z, zwl in one.items():
                    if time.process_time() >= end_limit or result['stopped_on_win']:
                        stats['scan22_trunc'] += 1
                        break
                    z_done += 1
                    zwit = zwl[0]
                    if z in K_set:
                        continue
                    # build results of z op k and k op z, k in K plus z,z
                    results_map = {}
                    for k in K_list:
                        for op in OPS4:
                            v1 = calc(op, z, k)
                            if v1 is not None and 1 <= v1 <= limit:
                                results_map.setdefault(v1, (op, z, k))
                            if k != z:
                                v2 = calc(op, k, z)
                                if v2 is not None and 1 <= v2 <= limit:
                                    results_map.setdefault(v2, (op, k, z))
                    for op in OPS4:
                        v1 = calc(op, z, z)
                        if v1 is not None and 1 <= v1 <= limit:
                            results_map.setdefault(v1, (op, z, z))
                    # shared intermediate candidates
                    local_u = {}
                    local_v = {}
                    for X, form in results_map.items():
                        if X in K_set or X == z:
                            continue
                        if (X - u) % alpha == 0:
                            t = (X - u) // alpha
                            if t != 0 and lo <= t <= hi and allowed_val(X):
                                local_u.setdefault(t, []).append((X, form))
                        if (X - v) % beta == 0:
                            t = (X - v) // beta
                            if t != 0 and lo <= t <= hi and allowed_val(X):
                                local_v.setdefault(t, []).append((X, form))
                    for t, lu in local_u.items():
                        if t not in local_v:
                            continue
                        for xu, fu in lu:
                            for xv, fv in local_v[t]:
                                if not allowed_val(xv):
                                    continue
                                D = {z: (zwit[0], zwit[1], zwit[2]),
                                     xu: fu, xv: fv}
                                if xu == xv:
                                    D.pop(xv, None)
                                    D[xu] = fu
                                if len(D) < C:
                                    stats['cand_2+2'] += 1
                                    if deep_attempt(xu, t, D, '2+2shared'):
                                        result['stopped_on_win'] = True
                                        break
                            if result['stopped_on_win']:
                                break
                        if result['stopped_on_win']:
                            break
                    if result['stopped_on_win']:
                        break
                    # global u index for non-shared 2+2 (first formula only)
                    for X, form in results_map.items():
                        if (X - u) % alpha == 0 and allowed_val(X) and X not in K_set:
                            t = (X - u) // alpha
                            if t != 0 and lo <= t <= hi and t not in u_index:
                                u_index[t] = (X, (z, zwit[0], zwit[1], zwit[2]), form, z)
                    for X, form in results_map.items():
                        if (X - v) % beta == 0 and allowed_val(X) and X not in K_set:
                            t = (X - v) // beta
                            if t != 0 and lo <= t <= hi and t in u_index:
                                xu, uz, uform, zu = u_index[t]
                                if zu == z:
                                    continue  # already handled as shared
                                D = {zu: (uz[1], uz[2], uz[3]),
                                     xu: uform,
                                     z: (zwit[0], zwit[1], zwit[2]),
                                     X: form}
                                if len(D) < C:
                                    stats['cand_2+2'] += 1
                                    if deep_attempt(xu, t, D, '2+2'):
                                        result['stopped_on_win'] = True
                                        break
                    if result['stopped_on_win']:
                        break
                stats['scan22_z'] += z_done
    # finalize
    # drop heavy fields from prep not needed
    result['stats'] = dict(stats)
    result['cpu_s'] = round(time.process_time() - t0, 3)
    result['wall_s'] = round(time.time() - w0, 3)
    return result


def run_bench(ids, out_dir, budget, workers, seed, group_filter=None, pool_path=None):
    puzzles = frontier.load_puzzles(ROOT / 'data' / 'puzzles.csv')
    base = frontier.read_bank(ROOT / 'submissions' / 'local-verified-124138' / 'candidate.csv', puzzles)
    if pool_path is None:
        pool_path = ROOT / 'data' / 'wb_r69' / 'pool.json'
    pool = json.loads(Path(pool_path).read_bytes())
    keys = [x if x.startswith('scored_') else f'scored_{int(x):04d}' for x in ids]
    tasks = []
    for pid in keys:
        pl = pool.get(pid, [])
        for group in ('A', 'B'):
            if group_filter and group != group_filter:
                continue
            tasks.append((pid, group, base[pid], pl, budget, seed))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    recs = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(solve_task, task): (task[0], task[1]) for task in tasks}
        for fut in futs:
            pid, group = futs[fut]
            try:
                recs.append(fut.result())
            except Exception as e:
                recs.append({'id': pid, 'group': group, 'error': repr(e)})
    wall = time.time() - t0
    recs.sort(key=lambda r: (r['id'], r['group']))
    with (out / 'results.jsonl').open('w', encoding='utf-8') as f:
        for r in recs:
            prog = r.pop('program', None)
            slim = {k: v for k, v in r.items() if k != 'pair_results'}
            slim['has_program'] = prog is not None
            f.write(json.dumps(slim, ensure_ascii=False) + '\n')
            if prog is not None:
                (out / f"{r['id']}_{r['group']}.json").write_text(
                    json.dumps({**r, 'program': prog}, ensure_ascii=False), encoding='utf-8')
    # summary
    per = []
    for r in recs:
        per.append({'id': r['id'], 'group': r['group'], 'L': r.get('L'),
                    'best_len': r.get('best_len'), 'saved': r.get('saved', 0),
                    'cpu_s': r.get('cpu_s'), 'wall_s': r.get('wall_s'),
                    'stopped_on_win': r.get('stopped_on_win'),
                    'timeout': r.get('timeout'), 'error': r.get('error'),
                    'first_win': r.get('first_win'), 'stats': r.get('stats'),
                    'pair_counts': r.get('pair_counts')})
    summary = {'budget_s': budget, 'workers': workers, 'seed': seed,
               'puzzles': keys, 'tasks': len(tasks), 'wall_s': round(wall, 2),
               'cpu_total_s': round(sum(r.get('cpu_s', 0) for r in recs), 2),
               'a_cpu_s': round(sum(r.get('cpu_s', 0) for r in recs if r.get('group') == 'A'), 2),
               'b_cpu_s': round(sum(r.get('cpu_s', 0) for r in recs if r.get('group') == 'B'), 2),
               'per_task': per}
    (out / 'summary.json').write_text(json.dumps(summary, indent=1, ensure_ascii=False),
                                       encoding='utf-8')
    return summary


def narrow_test(puzzle, P, pool_list, pair_positions, out_path=None):
    """Narrow equal-length one-step alternative test at two positions (1-based)."""
    prep = prepare(puzzle, P, pool_list, 'B')
    inst = prep['inst']
    L = prep['L']
    p1, p2 = pair_positions
    pc1, pc2 = p1 - 1, p2 - 1
    y1, op1, a1, b1 = inst[pc1]
    y2, op2, a2, b2 = inst[pc2]
    # locate exact pair record
    rec = None
    for pair in prep['pairs']:
        if pair['pc_u'] == pc1 and pair['pc_v'] == pc2:
            rec = pair
            break
    if rec is None:
        return {'ok': False, 'reason': 'pair_not_exact'}
    u, v, alpha, beta = rec['u'], rec['v'], rec['alpha'], rec['beta']
    anc = prep['anc']
    desc = {y for y in prep['graph'] if y == u or y == v or
            ((anc[y] >> pc1) & 1) or ((anc[y] >> pc2) & 1)}
    forbidden = set(prep['archive_values'])
    states = prep['states']

    def one_step(pos):
        before = states[pos - 1]
        avail = []
        seen = set()
        for slot, val in enumerate(before):
            if val is None or val in desc or val in seen:
                continue
            seen.add(val)
            avail.append((slot, val))
        res = {}
        for s1, a in avail:
            for s2, b in avail:
                for op in OPS4:
                    x = calc(op, a, b)
                    if x is None or not (1 <= x <= prep['limit']):
                        continue
                    if x in forbidden:
                        continue
                    if x not in res:
                        res[x] = (op, s1, s2)
        return res

    r1 = one_step(p1)
    r2 = one_step(p2)
    matches = []
    for x1, f1 in r1.items():
        if (x1 - u) % alpha:
            continue
        t = (x1 - u) // alpha
        if t == 0:
            continue
        x2 = v + beta * t
        if x2 in r2 and x2 != x1:
            prog = [list(x) for x in P]
            o1, i1, j1 = f1
            o2, i2, j2 = f2 = r2[x2]
            prog[pc1] = [o1, i1, j1, P[pc1][3]]
            prog[pc2] = [o2, i2, j2, P[pc2][3]]
            try:
                frontier.replay(puzzle, prog)
                regs = list(puzzle['start']) + [None] * (48 - len(puzzle['start']))
                prod = []
                for op, i, j, d in prog:
                    aa, bb = regs[i], regs[j]
                    yy = calc(op, aa, bb)
                    regs[d] = yy
                    prod.append(yy)
                dup = [x for x, k in Counter(prod).items() if k > 1]
                if dup:
                    continue
                single = []
                for which in (1, 2):
                    ps = [list(x) for x in P]
                    if which == 1:
                        ps[pc1] = [o1, i1, j1, P[pc1][3]]
                    else:
                        ps[pc2] = [o2, i2, j2, P[pc2][3]]
                    try:
                        frontier.replay(puzzle, ps)
                        single.append('valid')
                    except ValueError as e:
                        single.append(str(e))
                matches.append({
                    'positions': [p1, p2], 't': t, 'new': [x1, x2],
                    'formulas': [list(f1), list(f2)],
                    'len': len(prog), 'peak': frontier.peak_live(prog),
                    'single_change': single,
                    'values_in_archive': [x1 in forbidden, x2 in forbidden],
                })
            except ValueError:
                continue
    out = {'id': puzzle['id'], 'L': L, 'positions': [p1, p2],
           'u': u, 'v': v, 'alpha': alpha, 'beta': beta,
           'C': rec['C'], 'K': len(rec['K_list']),
           'one_step_counts': [len(r1), len(r2)], 'matches': matches,
           'ok': bool(matches)}
    if out_path:
        Path(out_path).write_text(json.dumps(out, indent=1, ensure_ascii=False),
                                  encoding='utf-8')
    return out


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    pb = sub.add_parser('bench')
    pb.add_argument('--out', required=True)
    pb.add_argument('--budget', type=float, default=20.0)
    pb.add_argument('--workers', type=int, default=8)
    pb.add_argument('--seed', type=int, default=6902)
    pb.add_argument('--ids', default=','.join(PILOT24))
    pb.add_argument('--group', default=None)
    pb.add_argument('--pool', default=None)
    pr = sub.add_parser('narrow')
    pr.add_argument('--ids', default='scored_0508')
    pr.add_argument('--positions', default='168,172')
    pr.add_argument('--out', default=None)
    args = ap.parse_args()
    if args.cmd == 'bench':
        ids = [x for x in args.ids.split(',') if x]
        s = run_bench(ids, args.out, args.budget, args.workers, args.seed,
                      args.group, args.pool)
        print(json.dumps({k: s[k] for k in ('budget_s', 'workers', 'seed',
                                            'tasks', 'wall_s', 'cpu_total_s',
                                            'a_cpu_s', 'b_cpu_s')}, ensure_ascii=False))
        for t in s['per_task']:
            print(t['id'], t['group'], 'L', t['L'], 'best', t['best_len'],
                  'cpu', t['cpu_s'], 'win' if t['saved'] else '', t.get('error') or '')
    elif args.cmd == 'narrow':
        puzzles = frontier.load_puzzles(ROOT / 'data' / 'puzzles.csv')
        base = frontier.read_bank(ROOT / 'submissions' / 'local-verified-124138' / 'candidate.csv', puzzles)
        pool = json.loads((ROOT / 'data' / 'wb_r69' / 'pool.json').read_bytes())
        ids = [x if x.startswith('scored_') else f'scored_{int(x):04d}'
               for x in args.ids.split(',') if x]
        pos = [int(x) for x in args.positions.split(',')]
        res = []
        for pid in ids:
            r = narrow_test(puzzles[pid], base[pid], pool.get(pid, []), (pos[0], pos[1]))
            res.append(r)
            print(json.dumps({k: r[k] for k in ('id', 'L', 'positions', 'C', 'K',
                                                'one_step_counts', 'ok')}, ensure_ascii=False))
            for m in r.get('matches', []):
                print('  match', json.dumps(m, ensure_ascii=False))
        if args.out:
            Path(args.out).write_text(json.dumps(res, indent=1, ensure_ascii=False),
                                      encoding='utf-8')


if __name__ == '__main__':
    main()
