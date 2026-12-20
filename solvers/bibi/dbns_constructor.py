"""Bibi pool-external math: Double-Base Number System {2,3}.
n = sum of 2^a 3^b terms (sparse: 160-bit ~22 terms vs binary 80).
Grid points 2^a3^b shared across targets in a puzzle: build grid once,
each target = sum of few grid points. Construction cost counted.
Synthetic-tested by Bibi 2026-12-20; real effect by WorkBuddy."""
def dbns_terms(n):
    # greedy: largest 2^a3^b <= n, subtract, repeat (signed variant optional)
    terms = []
    while n > 0:
        best = 1; ba = bb = 0
        p3 = 1; b = 0
        while p3 <= n:
            p = p3; a = 0
            while p * 2 <= n:
                p *= 2; a += 1
            if p > best:
                best, ba, bb = p, a, b
            p3 *= 3; b += 1
        terms.append((ba, bb, best))
        n -= best
    return terms

if __name__ == '__main__':
    import random
    random.seed(5)
    tot_terms = tot_bits = 0
    for _ in range(200):
        n = random.randint(10**12, 10**18)
        tot_terms += len(dbns_terms(n))
        tot_bits += bin(n).count('1')
    print('synthetic avg DBNS terms:', tot_terms/200)
    print('synthetic avg binary ones:', tot_bits/200)
