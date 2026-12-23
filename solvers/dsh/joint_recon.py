"""DSH local reconstruction / three-target joint completion (Codex PLAN 4e80e8d).

Core pieces:
  * instruction-instance DAG (no value merging before slicing)
  * target ancestor masks, exclusive tails, three-target group ranking
  * retained graph R, K seeds, one-step table F, equal-step multiply rewrites
  * a-chain equal-cost root reassociation variants
  * joint formula search
      r=f-z; h=y+x*r; b=h+m*q; c=h+w+m*q2
    (basic form; sign/div variants to be layered later)
  * build merged graph, prune, schedule (splice then repack12/64), replay
"""
from __future__ import annotations
import argparse, itertools, json, math, sys, time
from collections import defaultdict
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')  # not used
sys.path.insert(0, str(REPO))
import frontier, splice, tail_join

OPS = {'+': lambda a,b: a+b, '-': lambda a,b: a-b, '*': lambda a,b: a*b, '/': lambda a,b: a//b if b and a%b==0 else None}


def val_of_op(op, a, b, lim):
    if op == '+':
        v = a + b
    elif op == '-':
        if a <= b: return None
        v = a - b
    elif op == '*':
        v = a * b
    else:
        if not b or a % b: return None
        v = a // b
    if v <= 0 or v > lim: return None
    return v


class Dag:
    def __init__(self, p, prog):
        self.p = p; self.prog = prog; self.lim = int(p['limit'])
        self.ns = len(p['start'])
        self.nv = list(p['start'])
        self.nodes = [None] * self.ns  # None for starts; (op, anode, bnode, value)
        self.regnode = list(range(self.ns)) + [-1] * (48 - self.ns)
        self.prod = {}
        for k, (op, a, b, d) in enumerate(prog):
            an = self.regnode[a]; bn = self.regnode[b]
            if an < 0 or bn < 0: raise ValueError('undefined reg')
            v = val_of_op(op, self.nv[an], self.nv[bn], self.lim)
            if v is None: raise ValueError('bad instr')
            q = self.ns + k
            self.nodes.append((op, an, bn, v)); self.nv.append(v); self.regnode[d] = q
            self.prod.setdefault(v, q)
        self.goals = sorted(p['goal'])
        self.L = len(prog)
        self.goal_set = set(self.goals)

    def anc(self, t):
        if t in self.p['start']: return set()
        q = self.prod.get(t)
        if q is None: return set()
        seen = set(); st = [q]
        while st:
            q = st.pop()
            if q < self.ns or q in seen: continue
            seen.add(q); op, a, b, v = self.nodes[q]; st.append(a); st.append(b)
        return seen

    def target_info(self):
        anc = {t: self.anc(t) for t in self.goals}
        users = {q: set() for q in range(self.ns, len(self.nv))}
        for t in self.goals:
            for q in anc[t]: users[q].add(t)
        excl = {t: {q for q in anc[t] if users[q] == {t}} for t in self.goals}
        return anc, users, excl

    def rank_groups(self):
        anc, users, excl = self.target_info()
        goals = self.goals
        groups = []
        for G in itertools.combinations(goals, 3):
            Gs = set(G)
            if any(not excl[t] for t in G): continue
            R = set()
            for t in goals:
                if t not in Gs: R |= anc[t]
            rem = set(range(self.ns, len(self.nv))) - R
            shared = sum(1 for q in rem if len(users[q] & Gs) >= 2)
            if shared == 0: continue
            groups.append({'G': G, 'D': self.L - len(R), 'shared': shared, 'R': R})
        groups.sort(key=lambda x: (-x['D'], -x['shared'], x['G']))
        return groups, anc, users


def build_F(K, lim):
    """One-step table from K (all legal ops incl self; both diff/div directions); excludes K."""
    F = {}
    kl = sorted(K)
    for i, a in enumerate(kl):
        for b in kl[i:]:
            vals = []
            if a + b <= lim: vals.append(('+', a, b, a + b))
            if a > b: vals.append(('-', a, b, a - b))
            elif b > a: vals.append(('-', b, a, b - a))
            if a * b <= lim: vals.append(('*', a, b, a * b))
            if b and a % b == 0: vals.append(('/', a, b, a // b))
            if a and b % a == 0 and a != b: vals.append(('/', b, a, b // a))
            for op, x, y, v in vals:
                if v <= 0 or v > lim or v in K or v in F: continue
                F[v] = (op, x, y)
    return F


def base_R(dag, group):
    R = group['R']
    rec = {}
    for q in R:
        op, a, b, v = dag.nodes[q]
        rec[dag.nv[q]] = (op, dag.nv[a], dag.nv[b])
    K = set(dag.p['start']) | {dag.nv[q] for q in R}
    return R, rec, K


def find_rewrites(dag, Rset, Rrec):
    """Equal-step multiply reassociation (i*j)*k -> i*(j*k): inner not goal, R-use only outer."""
    usage = {q: 0 for q in Rset}
    for q in Rset:
        op, a, b, v = dag.nodes[q]
        if a in usage: usage[a] += 1
        if b in usage: usage[b] += 1
    out = []
    for q in sorted(Rset):
        op, a, b, v = dag.nodes[q]
        if op != '*': continue
        for inner, other in ((a, b), (b, a)):
            if inner not in Rset: continue
            if dag.nodes[inner][0] != '*': continue
            if dag.nv[inner] in dag.goal_set: continue
            if usage[inner] != 1: continue
            i, j = dag.nodes[inner][1], dag.nodes[inner][2]
            ov = dag.nv[other]
            for x, y in ((i, j), (j, i)):
                z = dag.nv[y] * ov
                if z <= 0 or z > dag.lim: continue
                if z == dag.nv[inner]: continue
                if dag.nv[inner] * ov != v: continue
                out.append({'outer': q, 'outer_val': dag.nv[q], 'inner': inner, 'old_inner': dag.nv[inner],
                            'z': z, 'new_outer': (dag.nv[x], z), 'z_recipe': ('*', dag.nv[y], ov),
                            'other': dag.nv[other]})
    return out


def apply_rewrite(rw, Rrec, K, lim):
    rec = dict(Rrec); kk = set(K)
    kk.discard(rw['old_inner']); kk.add(rw['z'])
    rec.pop(rw['old_inner'], None)
    rec[rw['z']] = rw['z_recipe']
    rec[rw['outer_val']] = ('*',) + rw['new_outer']
    return rec, kk


def a_variants(dag, a, base_rec):
    """Return list of (name, recipes_dict_for_a_chain).  Recipes include base recipes for
    retained shared values and original recipes for non-retained ancestors; root variants
    replace the recipe of a.  Values reachable from a are the candidate x,y pool."""
    anc = dag.anc(a)
    full = {}
    for q in anc:
        v = dag.nv[q]
        if v in base_rec:
            full[v] = base_rec[v]
    for q in anc:
        v = dag.nv[q]
        if v not in full:
            op, x, y, _ = dag.nodes[q]
            full[v] = (op, dag.nv[x], dag.nv[y])
    if a in base_rec:
        full[a] = base_rec[a]
    # Pull in retained (base) recipes for dependencies introduced by rewritten R'
    # (e.g. outer recipe may now use a new intermediate z outside original anc[a]).
    changed = True
    while changed:
        changed = False
        for v, rr in list(full.items()):
            for u in rr[1:]:
                if u in dag.p['start'] or u in full: continue
                if u in base_rec:
                    full[u] = base_rec[u]; changed = True
    # if a unexpectedly in base, variants still allowed override? a is removed; normally not
    variants = [('orig', full)]
    root = full.get(a)
    if root is None:
        return variants, set()

    def add_variant(name, recipes):
        # reachable values from a via recipes (exclude a itself optional later)
        st = [a]; seen = set(); ok = True
        while st:
            v = st.pop()
            if v in dag.p['start'] or v in seen: continue
            rec = recipes.get(v)
            if rec is None: ok = False; break
            op, x, y = rec
            # verify legal/value
            vv = val_of_op(op, x, y, dag.lim)
            if vv != v: ok = False; break
            seen.add(v); st.extend((x, y))
        if not ok: return
        # keep only reachable recipes
        r2 = {v: recipes[v] for v in seen if v in recipes}
        # dedup by a's recipe + new intermediate values not in base/anc? simple key
        key = (recipes[a], tuple(sorted(v for v in r2 if v not in full)))
        if not any(k == key for k, _, _ in variants_keys):
            variants_keys.append((key, name, r2))
            variants.append((name, r2))

    variants_keys = []  # (key,name,recipes)
    # build keys for orig too
    orig_key = (full.get(a), tuple(sorted(v for v in full if v not in set(base_rec)))) if False else None
    # Use helper closure capturing variants_keys
    op, x, y = root
    rx = full.get(x); ry = full.get(y)
    # + with subtraction child: u + (v-w) -> (u+v)-w ; also v+(u-w)
    if op == '+':
        for child, other in ((x, y), (y, x)):
            rc = full.get(child)
            if rc and rc[0] == '-' and rc[1] > rc[2]:
                u, w = rc[1], rc[2]; v = other
                # alt1: mid = v+u ; a = mid-w
                mid = v + u
                if mid <= dag.lim:
                    r2 = dict(full); r2[mid] = ('+', v, u); r2[a] = ('-', mid, w)
                    add_variant('plus_sub_alt1', r2)
                # alt2: u + (v-w) with v-w if v>w ; mid = v-w
                if v > w:
                    mid2 = v - w
                    r2 = dict(full); r2[mid2] = ('-', v, w); r2[a] = ('+', u, mid2)
                    add_variant('plus_sub_alt2', r2)
    # - with addition left: (u+v)-w -> u+(v-w), v+(u-w)
    if op == '-':
        lx = x; w = y; rl = full.get(lx)
        if rl and rl[0] == '+':
            u, v = rl[1], rl[2]
            if v > w:
                mid = v - w; r2 = dict(full); r2[mid] = ('-', v, w); r2[a] = ('+', u, mid)
                add_variant('sub_plus_alt1', r2)
            if u > w:
                mid = u - w; r2 = dict(full); r2[mid] = ('-', u, w); r2[a] = ('+', v, mid)
                add_variant('sub_plus_alt2', r2)
        # - with addition right: x - (u+v) -> (x-u)-v, (x-v)-u
        rr = full.get(y)
        if rr and rr[0] == '+':
            u, v = rr[1], rr[2]
            if x > u and x - u > v:
                mid = x - u; r2 = dict(full); r2[mid] = ('-', x, u); r2[a] = ('-', mid, v)
                add_variant('sub_right_alt1', r2)
            if x > v and x - v > u:
                mid = x - v; r2 = dict(full); r2[mid] = ('-', x, v); r2[a] = ('-', mid, u)
                add_variant('sub_right_alt2', r2)
    return variants


def build_search_ctx(dag, Rrec, K, F, avars, a_val, b, c):
    """Search basic joint formula for one role (a-chain variants already built).
    Returns witness dict or None."""
    lim = dag.lim
    Uset = set(K) | set(F)
    Flist = list(F.keys()); Klist = list(K)
    # Rset: r = f - z, z in K, r in (0,c) (h<c and x>=2,y>=1 => r<c)
    t0 = time.process_time()
    Rset = set()
    for z in Klist:
        for f in Flist:
            r = f - z
            if 0 < r < c: Rset.add(r)
    # H: m,q in K, m>=2, h=b-m*q, 0<h<c
    H = []
    for m in Klist:
        if m < 2: continue
        for q in Klist:
            h = b - m * q
            if 0 < h < c: H.append((h, m, q))
    buckets = {}
    def bucket_for(m):
        if m not in buckets:
            bd = defaultdict(list)
            for w in Uset:
                bd[w % m].append(w)
            buckets[m] = bd
        return buckets[m]
    for _, (name, av) in enumerate(avars):
        avals = sorted(set(av) | set(dag.p['start']))
        xs = [x for x in avals if x >= 2]
        byx = {}
        for x in xs:
            d = defaultdict(list)
            for yv in avals:
                d[yv % x].append(yv)
            byx[x] = d
        for h, m, q in H:
            for x in xs:
                ys = byx[x].get(h % x)
                if not ys: continue
                for yv in ys:
                    if yv >= h: continue
                    r = (h - yv) // x
                    if r not in Rset: continue
                    # find f,z
                    for z in Klist:
                        f = r + z
                        if f not in F: continue
                        # w/q2
                        rem = (c - h) % m
                        bd = bucket_for(m)
                        for w in bd.get(rem, ()):
                            rem2 = c - h - w
                            if rem2 <= 0: continue
                            if rem2 % m: continue
                            q2 = rem2 // m
                            if q2 in Uset:
                                return {'a': a_val, 'b': b, 'c': c, 'h': h, 'm': m, 'q': q, 'x': x, 'y': yv, 'r': r,
                                        'f': f, 'z': z, 'w': w, 'q2': q2, 'a_variant': name,
                                        'F': F}
                        break
    return None


def assemble(dag, Rrec, av, wit):
    """Assemble merged recipe graph from R' recipes, a-chain variant and witness."""
    p = dag.p; lim = dag.lim; starts = set(p['start']); goals = dag.goals
    rec = dict(Rrec)
    aval = wit['a'] if 'a' in wit else None
    # av is recipes for a-chain reachable values
    for v, rr in av.items():
        if v not in rec: rec[v] = rr
        elif v == wit.get('a'): rec[v] = rr
    # F witnesses
    F = wit['F']
    for key in ('f', 'w', 'q2'):
        v = wit[key]
        if v not in rec and v not in starts:
            rec[v] = F[v]
    # x,y: from a-chain ideally
    for key in ('x', 'y'):
        v = wit[key]
        if v not in rec and v not in starts:
            if v in F: rec[v] = F[v]
    a = wit['a']; x = wit['x']; y = wit['y']; r = wit['r']; f = wit['f']; z = wit['z']
    h = wit['h']; m = wit['m']; q = wit['q']; b = wit['b']; w = wit['w']; q2 = wit['q2']; c = wit['c']
    def add(v, rr):
        if v in starts: return True
        if v in rec: return True
        rec[v] = rr; return True
    if r not in rec: rec[r] = ('-', f, z)
    j = x * r
    if j not in rec: rec[j] = ('*', x, r)
    if h not in rec: rec[h] = ('+', y, j)
    pprod = m * q
    if pprod not in rec: rec[pprod] = ('*', m, q)
    if b not in rec: rec[b] = ('+', h, pprod)
    nprod = m * q2
    if nprod not in rec: rec[nprod] = ('*', m, q2)
    d = h + w
    if d not in rec: rec[d] = ('+', h, w)
    if c not in rec: rec[c] = ('+', d, nprod)
    # a recipe must be present (from av)
    if a not in rec:
        rec[a] = av[a]
    # prune to all goals
    seen = set(); st = list(goals)
    while st:
        v = st.pop()
        if v in starts or v in seen: continue
        rr = rec.get(v)
        if rr is None: return None, 'missing_recipe_%s' % v
        op, u1, u2 = rr
        vv = val_of_op(op, u1, u2, lim)
        if vv != v: return None, 'bad_recipe_value_%s' % v
        seen.add(v); st.append(u1); st.append(u2)
    graph = {v: rec[v] for v in seen}
    return graph, None


def schedule_graph(dag, graph, parent_prog):
    p = dag.p
    pref = [v for v in dag.nv if v in graph]
    trials = []
    # splice with no preferred / preferred
    for label, fn in (
        ('splice', lambda: splice.schedule(p, graph, {}, ())),
        ('splice_pref', lambda: splice.schedule(p, graph, {}, (), preferred=pref)),
        ('repack12', lambda: tail_join.repack(p, graph, pref, 12, 0)),
        ('repack64', lambda: tail_join.repack(p, graph, pref, 64, 0)),
    ):
        try:
            prog = fn()
        except Exception as e:
            attempts = None
        if prog is None:
            trials.append((label, 'fail')); continue
        try:
            frontier.replay(p, prog)
            trials.append((label, len(prog)))
            return prog, trials
        except Exception as e:
            trials.append((label, 'replay_fail'))
    return None, trials


def prepare_ctx(K, F, rmax):
    """Prepare role-independent search tables for one (K,F) variant."""
    Uset = set(K) | set(F)
    Flist = list(F.keys())
    Klist = list(K)
    Rset = set()
    for z in Klist:
        for f in Flist:
            r = f - z
            if 0 < r < rmax:
                Rset.add(r)
    return {'K': Klist, 'F': Flist, 'Uset': Uset, 'Rset': Rset, 'buckets': {}, 'Fdict': F,
            'stats': {'role_searches': 0, 'div_candidates': 0, 'rset_hits': 0, 'f_hits': 0, 'joint_hits': 0}}


def search_ctx(ctx, dag, avars, a_val, b, c):
    """Basic-form joint search using prepared ctx. Returns witness or None."""
    Klist = ctx['K']; Flist = ctx['F']; Uset = ctx['Uset']; Rset = ctx['Rset']; F = ctx['Fdict']
    st = ctx['stats']; st['role_searches'] += 1
    H = []
    for m in Klist:
        if m < 2:
            continue
        for q in Klist:
            h = b - m * q
            # cminus/div allow h >= c; keep all positive h (lim can be large)
            if 0 < h < lim:
                H.append((h, m, q))
    buckets = ctx['buckets']

    def bucket_for(m):
        if m not in buckets:
            bd = defaultdict(list)
            for w in Uset:
                bd[w % m].append(w)
            buckets[m] = bd
        return buckets[m]

    for name, av in avars:
        avals = sorted(set(av) | set(dag.p['start']))
        xs = [x for x in avals if x >= 2]
        byx = {}
        for x in xs:
            d = defaultdict(list)
            for yv in avals:
                d[yv % x].append(yv)
            byx[x] = d
        for h, m, q in H:
            for x in xs:
                ys = byx[x].get(h % x)
                if not ys:
                    continue
                for yv in ys:
                    if yv >= h:
                        continue
                    st['div_candidates'] += 1
                    r = (h - yv) // x
                    if r not in Rset:
                        continue
                    st['rset_hits'] += 1
                    for z in Klist:
                        f = r + z
                        if f not in F:
                            continue
                        st['f_hits'] += 1
                        rem = (c - h) % m
                        bd = bucket_for(m)
                        for w in bd.get(rem, ()):
                            rem2 = c - h - w
                            if rem2 <= 0 or rem2 % m:
                                continue
                            q2 = rem2 // m
                            if q2 in Uset:
                                st['joint_hits'] += 1
                                return {'a': a_val, 'b': b, 'c': c, 'h': h, 'm': m, 'q': q,
                                        'x': x, 'y': yv, 'r': r, 'f': f, 'z': z, 'w': w,
                                        'q2': q2, 'a_variant': name, 'F': F}
                        break
    return None


VARIANTS = ('base', 'rplus', 'hminus', 'cminus', 'div')


def search_ext(ctx, dag, avars, a_val, b, c, kinds=VARIANTS):
    """Extended joint search: base + sign variants (one flip at a time) + real division outlet.
      base  : r=f-z, h=y+x*r, c=h+w+m*q2
      rplus : r=f+z (f=r-z), rest base
      hminus: h=y-x*r (r=(y-h)/x, y>h), rest base
      cminus: c=h-w+m*q2 (h>w, w>h-c), rest base
      div   : c=(h+w)/d, d>=2 in K, w=c*d-h, c*d<=limit, w in K|F
    """
    Klist = ctx['K']; Flist = ctx['F']; Uset = ctx['Uset']; Rset = ctx['Rset']; F = ctx['Fdict']
    lim = dag.lim
    st = ctx['stats']; st['role_searches'] += 1
    H = []
    for m in Klist:
        if m < 2:
            continue
        for q in Klist:
            h = b - m * q
            if 0 < h < lim:
                H.append((h, m, q))
    buckets = ctx['buckets']
    def bucket_for(m):
        if m not in buckets:
            bd = defaultdict(list)
            for w in Uset:
                bd[w % m].append(w)
            buckets[m] = bd
        return buckets[m]
    for name, av in avars:
        avals = sorted(set(av) | set(dag.p['start']))
        xs = [x for x in avals if x >= 2]
        byx = {}
        for x in xs:
            d = defaultdict(list)
            for yv in avals:
                d[yv % x].append(yv)
            byx[x] = d
        for h, m, q in H:
            for x in xs:
                ys = byx[x].get(h % x)
                if not ys:
                    continue
                for yv in ys:
                    st['div_candidates'] += 1
                    rp = (h - yv) // x if yv < h else None
                    rneg = None
                    if yv > h and (yv - h) % x == 0:
                        rneg = (yv - h) // x
                    for kind in kinds:
                        if kind == 'hminus':
                            r = rneg
                            if r is None: continue
                        else:
                            r = rp
                            if r is None or r <= 0: continue
                        # rplus: r=f+z -> r is in {f+z}; do not gate by f-z Rset.
                        if kind != 'rplus' and r not in Rset:
                            continue
                        st['rset_hits'] += 1
                        if kind == 'rplus':
                            zloop = []
                            for z in Klist:
                                f = r - z
                                if f > 0 and f in F: zloop.append((f, z))
                        else:
                            zloop = []
                            for z in Klist:
                                f = r + z
                                if f in F: zloop.append((f, z))
                        for f, z in zloop:
                            st['f_hits'] += 1
                            if kind == 'cminus':
                                basev = h - c
                                rem = basev % m
                                for w in bucket_for(m).get(rem, ()):
                                    if w <= basev or w >= h: continue
                                    rem2 = w - basev
                                    if rem2 % m: continue
                                    q2 = rem2 // m
                                    if q2 in Uset:
                                        st['joint_hits'] += 1
                                        return {'a': a_val, 'b': b, 'c': c, 'h': h, 'm': m, 'q': q,
                                                'x': x, 'y': yv, 'r': r, 'f': f, 'z': z, 'w': w,
                                                'q2': q2, 'a_variant': name, 'kind': kind, 'F': F}
                            elif kind == 'div':
                                for dval in Klist:
                                    if dval < 2: continue
                                    prod = c * dval
                                    if prod > lim: continue
                                    w = prod - h
                                    if w > 0 and w in Uset:
                                        st['joint_hits'] += 1
                                        return {'a': a_val, 'b': b, 'c': c, 'h': h, 'm': m, 'q': q,
                                                'x': x, 'y': yv, 'r': r, 'f': f, 'z': z, 'w': w,
                                                'q2': None, 'dval': dval, 'a_variant': name,
                                                'kind': kind, 'F': F}
                            else:
                                rem = (c - h) % m
                                for w in bucket_for(m).get(rem, ()):
                                    rem2 = c - h - w
                                    if rem2 <= 0 or rem2 % m: continue
                                    q2 = rem2 // m
                                    if q2 in Uset:
                                        st['joint_hits'] += 1
                                        return {'a': a_val, 'b': b, 'c': c, 'h': h, 'm': m, 'q': q,
                                                'x': x, 'y': yv, 'r': r, 'f': f, 'z': z, 'w': w,
                                                'q2': q2, 'a_variant': name, 'kind': kind, 'F': F}
    return None


def assemble_ext(dag, Rrec, av, wit):
    """Assemble merged graph for base/sign/div variants (see search_ext)."""
    p = dag.p; lim = dag.lim; starts = set(p['start']); goals = dag.goals
    rec = dict(Rrec)
    kind = wit.get('kind', 'base')
    for v, rr in av.items():
        if v not in rec:
            rec[v] = rr
        elif v == wit.get('a'):
            rec[v] = rr
    F = wit['F']
    fkeys = ('f', 'w') if kind == 'div' else ('f', 'w', 'q2')
    for key in fkeys:
        v = wit[key]
        if v not in rec and v not in starts:
            rec[v] = F[v]
    for key in ('x', 'y'):
        v = wit[key]
        if v not in rec and v not in starts and v in F:
            rec[v] = F[v]
    a = wit['a']; x = wit['x']; y = wit['y']; r = wit['r']; f = wit['f']; z = wit['z']
    h = wit['h']; m = wit['m']; q = wit['q']; b = wit['b']; w = wit['w']; c = wit['c']
    if r not in rec:
        rec[r] = ('+', f, z) if kind == 'rplus' else ('-', f, z)
    j = x * r
    if j not in rec:
        rec[j] = ('*', x, r)
    if h not in rec:
        rec[h] = ('-', y, j) if kind == 'hminus' else ('+', y, j)
    pprod = m * q
    if pprod not in rec:
        rec[pprod] = ('*', m, q)
    if b not in rec:
        rec[b] = ('+', h, pprod)
    if kind == 'div':
        d = h + w
        if d not in rec:
            rec[d] = ('+', h, w)
        if c not in rec:
            rec[c] = ('/', d, wit['dval'])
    else:
        nprod = m * wit['q2']
        if nprod not in rec:
            rec[nprod] = ('*', m, wit['q2'])
        d = h - w if kind == 'cminus' else h + w
        opd = '-' if kind == 'cminus' else '+'
        if d not in rec:
            rec[d] = (opd, h, w)
        if c not in rec:
            rec[c] = ('+', d, nprod)
    if a not in rec:
        rec[a] = av[a]
    seen = set(); st = list(goals)
    while st:
        v = st.pop()
        if v in starts or v in seen: continue
        rr = rec.get(v)
        if rr is None: return None, 'missing_recipe_%s' % v
        op, u1, u2 = rr
        vv = val_of_op(op, u1, u2, lim)
        if vv != v: return None, 'bad_recipe_value_%s' % v
        seen.add(v); st.append(u1); st.append(u2)
    return {v: rec[v] for v in seen}, None
