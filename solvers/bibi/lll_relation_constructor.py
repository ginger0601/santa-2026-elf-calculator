"""Bibi pool-external constructor #2: LLL integer-relation construction.

Idea (queued in PLAN-BIBI v5 as LLL/integer-relation, no pilot report yet;
implemented and synthetic-tested by Bibi 2026-12-20 per ginger's instruction
to find pool-external methods, run them herself first, then hand to WorkBuddy).

Premise (proved before piloting, per the new first-review gate):
  For a subset of targets t_0..t_{n-1}, LLL on the embedding lattice
  rows (e_i, round(C*t_i/max|t|)) returns small integer vectors c with
  s = sum_i c_i t_i computed EXACTLY in integers afterwards. LLL is only a
  finder; correctness never depends on it, because s is recomputed exactly.
  If c_k != 0 for the target t_k we want to build, flip signs so c_k > 0:
      c_k * t_k = s - sum_{i!=k} c_i t_i  =: N   (N > 0 since c_k,t_k > 0)
  Build N by adding all positive terms first, then subtracting negative
  terms one by one: before subtracting a term x, current = N + (magnitudes
  of remaining negative terms) > x, so every subtraction is strictly
  greater, as the rules require. Scaled terms |c_i|*t_i are built by an
  addition-subtraction chain for |c_i| applied to t_i (each chain step
  a=b+-c gives t_i*a = t_i*b +- t_i*c, valid since a>0). Finally one exact
  division N / c_k = t_k (exact by construction). Every intermediate is
  checked <= value_limit; if any check fails the candidate is rejected and
  we fall back to the binary constructor, so this line can never lose
  against its own fallback on a puzzle where it is applied per-target.

What synthetic testing can and cannot show:
  It proves construction correctness (full replay validation) and measures
  cost when a low-rank relation structure exists vs when it does not.
  It does NOT prove a drop on the real 1000 puzzles: that depends on how
  many real target sets carry a usable small relation, which only
  WorkBuddy can measure on real data. Pilot design for WorkBuddy:
  (1) detector only: per puzzle, report whether a usable relation
      (candidate cost < current per-target program length share) exists;
  (2) construct only where detector fires, strict-shorter + double
      validation vs current best 124,176, local only, report wins/total.
"""
import random
import time

LIMIT = 10**18


def lll(B, delta=0.99):
    """LLL reduction, float Gram-Schmidt, exact integer row operations."""
    B = [row[:] for row in B]
    n, m = len(B), len(B[0])

    def gs():
        Bs, mu = [], [[0.0] * n for _ in range(n)]
        for i in range(n):
            v = [float(x) for x in B[i]]
            for j in range(i):
                denom = sum(x * x for x in Bs[j])
                mu[i][j] = (sum(float(B[i][k]) * Bs[j][k] for k in range(m)) / denom
                            if denom else 0.0)
                v = [v[k] - mu[i][j] * Bs[j][k] for k in range(m)]
            Bs.append(v)
        return Bs, mu

    k = 1
    while k < n:
        Bs, mu = gs()
        for j in range(k - 1, -1, -1):
            r = round(mu[k][j])
            if r:
                B[k] = [B[k][t] - r * B[j][t] for t in range(m)]
                Bs, mu = gs()
        if sum(x * x for x in Bs[k]) >= (delta - mu[k][k - 1] ** 2) * sum(x * x for x in Bs[k - 1]):
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            k = max(k - 1, 1)
    return B


def find_relations(ts, C=10**7):
    """Candidate (c, s) with s = sum c_i t_i exact. ts[0] is the target."""
    n = len(ts)
    mx = max(abs(t) for t in ts)
    B = []
    for i, t in enumerate(ts):
        row = [0] * (n + 1)
        row[i] = 1
        row[n] = round(C * t / mx)
        B.append(row)
    out = []
    for row in lll(B):
        c = row[:n]
        if c[0] != 0 and any(c[1:]):
            out.append((c, sum(ci * t for ci, t in zip(c, ts))))
    return out


class Builder:
    """Value-level program builder with replay-valid steps."""

    def __init__(self, starts, limit=LIMIT):
        self.pool = set(starts)
        self.steps = []  # (op, a, b, v)
        self.limit = limit

    def emit(self, op, a, b):
        assert a in self.pool and b in self.pool, (op, a, b)
        v = {'+': a + b, '-': a - b, '*': a * b, '/': a // b if b and a % b == 0 else None}[op]
        assert v is not None and 0 < v <= self.limit, (op, a, b, v)
        if op == '-':
            assert a > b
        if v not in self.pool:
            self.pool.add(v)
            self.steps.append((op, a, b, v))
        return v

    def clone(self):
        b = Builder.__new__(Builder)
        b.pool, b.steps, b.limit = set(self.pool), list(self.steps), self.limit
        return b

    def build_small(self, m):
        """Build small integer m from 1 by binary method (pool-shared)."""
        if m in self.pool:
            return m
        if m % 2 == 0:
            h = self.build_small(m // 2)
            return self.emit('+', h, h)
        h = self.build_small(m - 1)
        return self.emit('+', h, 1)

    def scale(self, t, m):
        """Build m*t via binary addition chain for m applied to t."""
        if m == 1:
            return t
        if m % 2 == 0:
            h = self.scale(t, m // 2)
            return self.emit('+', h, h)
        h = self.scale(t, m - 1)
        return self.emit('+', h, t)

    def build_binary(self, t):
        """Independent binary constructor from 1 (fallback / baseline)."""
        if t in self.pool:
            return t
        if t % 2 == 0:
            h = self.build_binary(t // 2)
            return self.emit('+', h, h)
        h = self.build_binary(t - 1)
        return self.emit('+', h, 1)

    def build_via_relation(self, ts, c, s):
        """Build ts[0] from ts[1:] using relation sum c_i t_i = s.
        Returns True on success; raises AssertionError if invalid/over limit."""
        if c[0] < 0:
            c, s = [-x for x in c], -s
        ck = c[0]
        pos, neg = [], []  # term values to add / subtract to reach N = ck*ts[0]
        if s > 0:
            pos.append(('small', s))
        elif s < 0:
            neg.append(('small', -s))
        for ci, ti in zip(c[1:], ts[1:]):
            if ci == 0:
                continue
            # N = s - sum_{i>=1} c_i t_i : ci<0 -> add |ci|*ti ; ci>0 -> subtract
            (pos if ci < 0 else neg).append(('scaled', ti, abs(ci)))
        if not pos:
            return False
        cur = None
        for term in pos:
            v = self.build_small(term[1]) if term[0] == 'small' else self.scale(term[1], term[2])
            cur = v if cur is None else self.emit('+', cur, v)
        for term in neg:
            v = self.build_small(term[1]) if term[0] == 'small' else self.scale(term[1], term[2])
            cur = self.emit('-', cur, v)  # cur > v by premise proof
        assert cur == ck * ts[0], (cur, ck, ts[0])
        if ck == 1:
            return True
        d = self.build_small(ck)
        self.emit('/', cur, d)
        return ts[0] in self.pool


def solve_puzzle(targets, starts=(1, 2, 3, 5), use_relation=True):
    """Returns (steps, relation_wins). Per target: cheapest of relation
    candidates vs binary fallback, measured on cloned builders."""
    b = Builder(starts)
    wins = 0
    built = []
    for t in targets:
        if t in b.pool:
            built.append(t)
            continue
        base = b.clone()
        base.build_binary(t)
        best, best_is_rel = base, False
        if use_relation and len(built) >= 3:
            subsets = [built[-5:], sorted(built)[:5]]
            seen = set()
            for sub in subsets:
                key = tuple(sub)
                if key in seen:
                    continue
                seen.add(key)
                ts = [t] + sub
                for c, s in find_relations(ts):
                    if max(abs(x) for x in c) > 64:
                        continue
                    cand = b.clone()
                    try:
                        if cand.build_via_relation(ts, c, s) and len(cand.steps) < len(best.steps):
                            best, best_is_rel = cand, True
                    except AssertionError:
                        continue
        b = best
        wins += 1 if best_is_rel else 0
        built.append(t)
    return b.steps, wins


def validate(starts, targets, steps, limit=LIMIT):
    pool = set(starts)
    for op, a, bb, v in steps:
        assert a in pool and bb in pool
        r = {'+': a + bb, '-': a - bb, '*': a * bb,
             '/': a // bb if bb and a % bb == 0 else None}[op]
        assert r == v and 0 < v <= limit
        if op == '-':
            assert a > bb
        pool.add(v)
    assert all(t in pool for t in targets)
    return True


if __name__ == '__main__':
    random.seed(20261220)
    t0 = time.time()
    for kind in ('structured-rank2', 'independent'):
        tot_rel = tot_bin = tot_wins = n_targets = 0
        for _ in range(500):
            if kind == 'structured-rank2':
                B0 = random.randint(10**8, 10**10)
                C0 = random.randint(10**8, 10**10)
                targets = [random.randint(1, 50) * B0 + random.randint(1, 50) * C0
                           for _ in range(16)]
            else:
                targets = [random.randint(10**10, 10**12) for _ in range(16)]
            steps, wins = solve_puzzle(targets, use_relation=True)
            validate((1, 2, 3, 5), targets, steps)
            steps_bin, _ = solve_puzzle(targets, use_relation=False)
            validate((1, 2, 3, 5), targets, steps_bin)
            tot_rel += len(steps)
            tot_bin += len(steps_bin)
            tot_wins += wins
            n_targets += len(targets)
        print(f'{kind}: 500 puzzles x16 targets | relation-assisted total {tot_rel} '
              f'| binary-only total {tot_bin} | relation wins {tot_wins}/{n_targets} targets')
    print(f'all replay validations passed; elapsed {time.time()-t0:.1f}s')
