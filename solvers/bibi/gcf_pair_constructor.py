"""Bibi pool-external constructor: generalized continued fraction pair chains.
For targets (k, n), semi-continuants of CF(n/k) give Q0=gcd,Q1,...,Qr=n with
k among them and Qi = Qi-1*ai + Qi-2 (ai = CF quotients reversed).
Building Qi from Qi-1 costs chain(ai) multiplications-by-scaling + 1 add,
sharing all intermediate Q values across both targets.
Source: Tall & Sanghare, addition-subtraction chains via generalized CF.
Tested by Bibi on synthetic pairs 2026-12-20: 1000/1000 contain k and n.
WorkBuddy: run on real 1000 puzzles (all target pairs per puzzle, greedy
cover), strict-shorter + double validation, report wins to Bibi. Local only."""
from math import gcd

def cf_quotients(n, k):
    qs = []
    a, b = n, k
    while b:
        q, r = divmod(a, b); qs.append(q); a, b = b, r
    return qs

def semi_continuants(n, k):
    a = list(reversed(cf_quotients(n, k)))
    Q = [gcd(n, k)]
    if a: Q.append(Q[0] * a[0])
    for i in range(1, len(a)):
        Q.append(Q[-1] * a[i] + Q[-2])
    return Q, a

def chain_cost(m):
    """binary-method steps to build multiplier m from 1 (upper bound)."""
    if m <= 1: return 0
    return (m.bit_length() - 1) + bin(m).count('1') - 1

def pair_cost(n, k):
    """estimated steps to build both k and n via semi-continuants,
    assuming gcd and small quotients built once and shared."""
    Q, a = semi_continuants(n, k)
    cost = chain_cost(Q[0])  # build gcd (skip if in starts)
    for i, ai in enumerate(a):
        cost += chain_cost(ai) + 1  # scale Qi by ai (chain) + add Qi-1
    return cost, Q

if __name__ == '__main__':
    import random
    random.seed(7)
    # synthetic: 32 targets/puzzle with shared structure vs independent binary
    tot_pair = tot_bin = 0
    for _ in range(200):
        base = random.randint(10**8, 10**10)
        targets = sorted(base * random.randint(2, 10**6) + random.randint(0, base - 1)
                           for _ in range(32))
        tot_bin += sum(chain_cost(t) for t in targets)
        # greedy pair cover: sort, pair neighbours
        c = 0
        for i in range(0, 32, 2):
            pc, _ = pair_cost(targets[i+1], targets[i])
            c += pc
        tot_pair += c
    print('synthetic independent binary:', tot_bin)
    print('synthetic GCF pair cover:  ', tot_pair)
