"""Internal-cut cross-target reconstruction (Codex PLAN 7df7a07).

Cut: target Q's last step Q = op(t, other), where t is a non-start operand not used
by other targets.  Set aside Q last step and t's exclusive chain (cost c, first
round c=6); retain R = all other derivations.  K = starts + R values.
Rebuild t in 5 steps:
    base:        t = m*(u+v) - (h + c*d)
    leftdiff:    t = m*(u-v) - (h + c*d)       (u>v)
    rightoff:    t = m*(u+v) - (h - c*d)  or  - (c*d - h)
    signflip:    t = m*(u+v) + (h + c*d)  or  (h + c*d) - m*(u+v)
    divout:      t = m*(u+v)//(h + c*d)   or  (h + c*d)//(m*(u+v))
  A: h in K.  B: h in K plus new z from one equal-step multiply reassociation of
  another target P's chain in R (e only used once by o in R + Q last step).
"""
from __future__ import annotations
import argparse, itertools, json, sys, time, hashlib
from collections import defaultdict
from bisect import bisect_left, bisect_right
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontier, splice, tail_join, joint_recon as J

STAGES = ('base', 'leftdiff', 'rightoff', 'signflip', 'divout')


def scan_cuts(dag):
    ns = dag.ns; L = dag.L; nv = dag.nv; nodes = dag.nodes; goals = dag.goals; prod = dag.prod
    def anc_of(g):
        q = prod.get(g)
        if q is None: return set()
        seen = set(); st = [q]
        while st:
            x = st.pop()
            if x < ns or x in seen: continue
            seen.add(x); op, a, b, v = nodes[x]; st += [a, b]
        return seen
    anc = {g: anc_of(g) for g in goals}
    users = {q: set() for q in range(ns, ns + L)}
    for g in goals:
        for q in anc[g]: users[q].add(g)
    out = []; seen = set()
    for Q in goals:
        ql = prod[Q]
        if users[ql] != {Q}:
            continue
        op, oa, ob, qv = nodes[ql]
        for ti in (oa, ob):
            if ti < ns or users.get(ti, set()) != {Q}:
                continue
            if (Q, ti) in seen: continue
            seen.add((Q, ti))
            Rall = set()
            for g in goals:
                st = [prod[g]]
                while st:
                    q = st.pop()
                    if q == ti: continue
                    if q < ns or q in Rall: continue
                    Rall.add(q); o2, a2, b2, v2 = nodes[q]; st += [a2, b2]
            if ql not in Rall: continue
            R = Rall - {ql}
            c = L - 1 - len(R)
            if c < 6: continue
            rec = {nv[q]: (nodes[q][0], nv[nodes[q][1]], nv[nodes[q][2]]) for q in R}
            K = set(nv[:ns]) | {nv[q] for q in R}
            out.append({'Q': Q, 't': nv[ti], 'tnode': ti, 'qlast': ql, 'qlast_op': op,
                        'qlast_other': nv[ob] if oa == ti else nv[oa], 'c': c,
                        'R': frozenset(R), 'rec': rec, 'K': K, 'anc': anc, 'users': users})
    out.sort(key=lambda x: (-x['c'], x['Q'], x['t']))
    return out


def directed_ops(a, b, lim):
    """Keep operand order with the result, including subtraction and division."""
    for op, u, v in (('+', a, b), ('*', a, b), ('-', a, b), ('-', b, a),
                     ('/', a, b), ('/', b, a)):
        value = J.val_of_op(op, u, v, lim)
        if value is not None:
            yield (op, u, v), value


def z_options(dag, cut, goal_set):
    """Return dict z -> list of rewrite options for this cut (B only)."""
    ns = dag.ns; nv = dag.nv; nodes = dag.nodes; lim = dag.lim
    R = cut['R']; Q = cut['Q']; ql = cut['qlast']; oa, ob = nodes[ql][1], nodes[ql][2]
    users = cut['users']; K = cut['K']
    zmap = defaultdict(list); zset = set()
    for o in sorted(R):
        us = users.get(o, set())
        if len(us) != 1: continue
        P = next(iter(us))
        if P == Q: continue
        op, a, b, ov = nodes[o]
        if ov in goal_set and o != dag.prod.get(P):
            continue
        for e, kn in ((a, b), (b, a)):
            if e < ns or nv[e] in goal_set: continue
            cnt = 0
            for q in R:
                _, x, y, _ = nodes[q]
                if x == e: cnt += 1
                if y == e: cnt += 1
            if oa == e: cnt += 1
            if ob == e: cnt += 1
            if cnt != 1: continue
            i, j = nodes[e][1], nodes[e][2]
            leaves = [nv[i], nv[j], nv[kn]]
            for pi, (u, v) in enumerate(((leaves[0], leaves[1]), (leaves[0], leaves[2]), (leaves[1], leaves[2]))):
                rem = leaves[2] if pi == 0 else (leaves[1] if pi == 1 else leaves[0])
                for zr, z in directed_ops(u, v, lim):
                    if z in K: continue
                    for outer, zz in directed_ops(z, rem, lim):
                        if zz == ov:
                            zmap[z].append({'P': P, 'o': o, 'old_e': nv[e], 'e_node': e,
                                            'z': z, 'z_recipe': zr, 'o_new_recipe': outer})
                            zset.add(z)
    # dedupe options (same old_e,o,z, recipes)
    for z in list(zmap):
        seen = set(); out = []
        for o in zmap[z]:
            key = (o['P'], o['o'], o['old_e'], o['z'], o['z_recipe'], o['o_new_recipe'])
            if key in seen: continue
            seen.add(key); out.append(o)
        zmap[z] = out
    return zmap, zset


def rewrite_base(cut, option, dag):
    """Apply one equal-step rewrite to R recipes; return (rec, K, option) or None."""
    rec = dict(cut['rec']); K = set(cut['K'])
    e = option['old_e']; ov = dag.nv[option['o']]
    # remove old e recipe; set z recipe; change o recipe
    rec.pop(e, None); rec[option['z']] = option['z_recipe']
    rec[ov] = option['o_new_recipe']
    K.discard(e); K.add(option['z'])
    return rec, K, option


# ---- value tables for a cut ----
class Tables:
    def __init__(self, dag, K, rec, H_z=None, with_z=False):
        self.dag = dag; self.lim = dag.lim
        self.K = K; self.Klist = sorted(K); self.rec = rec
        self.S_sum = defaultdict(list); self.S_diff = defaultdict(list); self.M = defaultdict(list)
        for i, u in enumerate(self.Klist):
            for v in self.Klist[i:]:
                if u + v <= dag.lim:
                    self.S_sum[u + v].append((u, v))
                if u > v and u - v > 0:
                    self.S_diff[u - v].append((u, v))
                elif v > u:
                    self.S_diff[v - u].append((v, u))
                if u * v <= dag.lim:
                    self.M[u * v].append((u, v))
        self.S_sum_list = sorted(self.S_sum)
        self.S_diff_list = sorted(self.S_diff)
        self.tab_basic = defaultdict(list)  # r -> list of (h,p,is_z)
        self.tab_roff = defaultdict(list)   # r -> list of (h,p,is_z, kr) ; kr='h-p'/'p-h'
        for h in self.Klist:
            for p in self.M:
                if h + p <= dag.lim:
                    self.tab_basic[h + p].append((h, p, False))
                if h > p: self.tab_roff[h - p].append((h, p, False, 'h-p'))
                elif p > h: self.tab_roff[p - h].append((h, p, False, 'p-h'))
        if with_z and H_z:
            self.zmap = {}
            for z, opts in H_z.items():
                self.zmap[z] = opts
                for p in self.M:
                    if z + p <= dag.lim:
                        self.tab_basic[z + p].append((z, p, True))
                    if z > p: self.tab_roff[z - p].append((z, p, True, 'h-p'))
                    elif p > z: self.tab_roff[p - z].append((z, p, True, 'p-h'))
        else:
            self.zmap = {}

    @staticmethod
    def pick(wlist, exclude=None):
        if not wlist: return None
        if exclude is None: return wlist[0]
        for w in wlist:
            if exclude not in w: return w
        return None


def candidates_for_stage(tabs, cut, stage, mode, deadline=None, stats=None):
    """Yield witness dicts for one cut+stage using bisect-restricted sorted S lists."""
    dag = tabs.dag; lim = dag.lim; t = cut['t']; Klist = tabs.Klist
    if stage in ('base', 'rightoff'):
        Smap = tabs.S_sum; Slist = tabs.S_sum_list
    elif stage == 'leftdiff':
        Smap = tabs.S_diff; Slist = tabs.S_diff_list
    elif stage in ('signflip', 'divout'):
        Smap = tabs.S_sum; Slist = tabs.S_sum_list
    else:
        raise ValueError(stage)
    # signflip: scan all s <= lim/m once and test both signs; divout same
    for m in Klist:
        if m < 2: continue
        if stage in ('base', 'leftdiff', 'rightoff'):
            lo = bisect_right(Slist, t // m)       # m*s > t
            hi = bisect_right(Slist, lim // m)     # m*s <= lim
            for s in Slist[lo:hi]:
                lv = m * s; r = lv - t
                tab = tabs.tab_roff if stage == 'rightoff' else tabs.tab_basic
                if r <= 0 or r not in tab:
                    continue
                for ent in tab[r]:
                    yield {'stage': stage, 'm': m, 's': s, 'l': lv, 'r': r,
                           'h': ent[0], 'p': ent[1], 'h_is_z': ent[2],
                           'right_kind': ent[3] if stage == 'rightoff' else 'plus'}
        elif stage == 'signflip':
            # plus: r=t-l>0 -> l<t ; rminus: r=t+l<=lim
            hi1 = bisect_left(Slist, (t + m - 1) // m)
            for s in Slist[:hi1]:
                if deadline is not None and time.process_time() > deadline: return
                lv = m * s; r1 = t - lv
                if r1 > 0 and r1 in tabs.tab_basic:
                    for h, p, isz in tabs.tab_basic[r1]:
                        yield {'stage': 'signflip_plus', 'm': m, 's': s, 'l': lv, 'r': r1,
                               'h': h, 'p': p, 'h_is_z': isz, 'right_kind': 'plus'}
            hi2 = bisect_right(Slist, (lim - t) // m) if lim > t else 0
            for s in Slist[:hi2]:
                if deadline is not None and time.process_time() > deadline: return
                lv = m * s; r2 = t + lv
                if r2 <= lim and r2 in tabs.tab_basic:
                    for h, p, isz in tabs.tab_basic[r2]:
                        yield {'stage': 'signflip_rminus', 'm': m, 's': s, 'l': lv, 'r': r2,
                               'h': h, 'p': p, 'h_is_z': isz, 'right_kind': 'plus'}
        elif stage == 'divout':
            hi = bisect_right(Slist, lim // m)
            hi_l = hi
            for s in Slist[:hi_l]:
                if deadline is not None and time.process_time() > deadline: return
                lv = m * s
                if t > 0 and lv >= t and lv % t == 0:
                    r = lv // t
                    if r in tabs.tab_basic:
                        for h, p, isz in tabs.tab_basic[r]:
                            yield {'stage': 'divout_l_over_r', 'm': m, 's': s, 'l': lv, 'r': r,
                                   'h': h, 'p': p, 'h_is_z': isz, 'right_kind': 'plus'}
                r2 = t * lv
                if r2 <= lim and r2 in tabs.tab_basic:
                    for h, p, isz in tabs.tab_basic[r2]:
                        yield {'stage': 'divout_r_over_l', 'm': m, 's': s, 'l': lv, 'r': r2,
                               'h': h, 'p': p, 'h_is_z': isz, 'right_kind': 'plus'}


def witnesses(dag, cut, tabs, wit, mode):
    """Try every source of the three table entries, even after an unschedulable graph."""
    sums = tabs.S_diff if wit['stage'] == 'leftdiff' else tabs.S_sum
    options = tabs.zmap.get(wit['h'], ()) if wit['h_is_z'] else (None,)
    for opt in options:
        if opt is not None:
            if mode != 'B' or wit['m'] == opt['old_e']:
                continue
            rec, _, _ = rewrite_base(cut, opt, dag)
            opt = dict(opt, rec=rec)
        for uv, cd in itertools.product(sums[wit['s']], tabs.M[wit['p']]):
            if opt and opt['old_e'] in uv + cd:
                continue
            yield opt, dict(wit, uv=uv, cd=cd)


def depends(graph, root, value):
    seen = set()
    stack = [root]
    while stack:
        v = stack.pop()
        if v == value:
            return True
        if v in graph and v not in seen:
            seen.add(v)
            stack.extend(graph[v][1:])
    return False


def assemble_cut(dag, cut, tabs, wit, mode, opt=None):
    """Assemble merged graph for a witness. opt needed if h_is_z/opt rewrite."""
    p = dag.p; starts = set(p['start']); lim = dag.lim; t = cut['t']; Q = cut['Q']
    if opt is not None:
        rec = dict(opt['rec']); e_old = opt['old_e']; zval = opt['z']
    else:
        rec = dict(cut['rec']); e_old = None; zval = None
    # witnesses for u,v / c,d
    Smap = tabs.S_sum if wit['stage'] in ('base', 'rightoff', 'signflip_plus', 'signflip_rminus', 'divout_l_over_r', 'divout_r_over_l') else tabs.S_diff
    s = wit['s']; lv = wit['l']; pv = wit['p']; r = wit['r']; h = wit['h']; m = wit['m']
    uv = wit.get("uv") or Tables.pick(Smap.get(s), exclude=e_old if (opt is not None and wit['h_is_z']) else None)
    if uv is None: return None, 'no_uv_witness'
    u, v = uv
    # M witness
    cd = wit.get("cd") or Tables.pick(tabs.M.get(pv), exclude=e_old if (opt is not None and wit['h_is_z']) else None)
    if cd is None: return None, 'no_cd_witness'
    c, d = cd
    def add(val, rr):
        if val in starts: return True
        if val in rec: return True
        rec[val] = rr; return True
    s_recipe = ('+', u, v) if wit['stage'] not in ('leftdiff',) else ('-', u, v)
    add(s, s_recipe)
    add(lv, ('*', m, s))
    add(pv, ('*', c, d))
    if wit['stage'] == 'rightoff':
        if wit.get('right_kind') == 'h-p':
            add(r, ('-', h, pv))
        else:
            add(r, ('-', pv, h))
    else:
        add(r, ('+', h, pv))
    st = wit['stage']
    if st in ('base', 'leftdiff', 'rightoff'):
        add(t, ('-', lv, r))
    elif st == 'signflip_plus':
        add(t, ('+', lv, r))
    elif st == 'signflip_rminus':
        add(t, ('-', r, lv))
    elif st == 'divout_l_over_r':
        add(t, ('/', lv, r))
    elif st == 'divout_r_over_l':
        add(t, ('/', r, lv))
    else:
        return None, 'bad_stage'
    # Q last step: original op with t and other (values)
    qop = cut['qlast_op']; qo = cut['qlast_other']
    # Need operand order for noncommutative op: recover from original qlast
    ql = cut['qlast']; nv = dag.nv; nodes = dag.nodes
    _, oa, ob, _ = nodes[ql]
    av, bv = nv[oa], nv[ob]
    add(Q, (qop, av, bv))
    # validate all recipes reachable from goals
    seen = set(); stack = list(dag.goals)
    while stack:
        v = stack.pop()
        if v in starts or v in seen: continue
        rr = rec.get(v)
        if rr is None: return None, 'missing_recipe_%s' % v
        op, x, y = rr
        vv = J.val_of_op(op, x, y, lim)
        if vv != v: return None, 'bad_recipe_value_%s' % v
        seen.add(v); stack.append(x); stack.append(y)
    # Membership in "seen" alone also accepts circular recipes.
    done = set(starts)
    graph = {}
    while not seen <= done:
        before = len(done)
        for v in sorted(seen - done):
            _, a, b = rec[v]
            if a in done and b in done:
                graph[v] = rec[v]
                done.add(v)
        if len(done) == before:
            return None, 'cycle'
    if opt and not all(depends(graph, root, zval) for root in (opt['P'], Q)):
        return None, 'not_shared'
    return graph, None


def schedule_and_replay(dag, graph, parent_prog):
    return J.schedule_graph(dag, graph, parent_prog)
