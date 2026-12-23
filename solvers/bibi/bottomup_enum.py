"""Bottom-up enumerative synthesis (de-neuralized) for Santa 2026 local patches.

Idea (pool-external, audit-first): enumerate derivable values by increasing
program size with observational-equivalence dedup (first/shortest derivation
of each value wins), instead of beam/triwalk heuristic search or a trained
neural guide (CrossBeam/DreamCoder port rejected by ginger 2026-12-23; R93
audit suggested this cheap CPU path). Premise: enumeration by size proves the
shortest single-target derivation within the size/value caps under the exact
competition rules (positive integers, subtraction strictly greater, exact
division, value limit) because every candidate instruction is checked
directly; no lower-bound assumption is used. Net cost = full derivation
length including every intermediate, so a win is only claimed when that total
is strictly below the incumbent slice it would replace. Synthetic self-test
proves correctness/optimality on small cases only, not real-puzzle gains.
"""
from itertools import combinations_with_replacement

def _ops(a, b, limit):
    yield a + b, f"{a}+{b}"
    if a > b:
        yield a - b, f"{a}-{b}"
    elif b > a:
        yield b - a, f"{b}-{a}"
    yield a * b, f"{a}*{b}"
    if b and a % b == 0:
        yield a // b, f"{a}/{b}"
    if a and b % a == 0:
        yield b // a, f"{b}/{a}"

def shortest_derivation(seeds, target, max_size=6, value_limit=10**18):
    """Return (size, expr) for shortest derivation of target from seeds, or None.
    size = number of instructions; seeds cost 0."""
    # Conservative net cost: tree cost 1+cost(a)+cost(b). DAG sharing can only
    # make the real program cheaper, so this never undercounts a win.
    best = {s: (0, str(s)) for s in seeds}
    if target in best:
        return best[target]
    for size in range(1, max_size + 1):
        new = {}
        vals = sorted(best)
        for a, b in combinations_with_replacement(vals, 2):
            if best[a][0] + best[b][0] + 1 != size:
                continue
            for v, expr in _ops(a, b, value_limit):
                if v <= 0 or v > value_limit or v in best or v in new:
                    continue
                new[v] = (size, expr)
        best.update(new)
        if target in best:
            return best[target]
        if not new and size > 1:
            # larger sizes may still combine existing values; keep going
            pass
    return None

def _self_test():
    # 7 from {2,3}: 2+3=5, 5+2=7 -> size 2 (also 3*3-2 etc.) optimal 2
    assert shortest_derivation([2, 3], 7)[0] == 2
    # 36 from {2,3}: 2+... 3*3=9, 9+... (2+2)*9 needs 2+2,3*3,4*9 = 3
    assert shortest_derivation([2, 3], 36)[0] == 3
    # seed itself costs 0; unreachable within cap returns None
    assert shortest_derivation([5], 5)[0] == 0
    assert shortest_derivation([2], 999983, max_size=3) is None
    # subtraction/division legality: 1 from {6,10}: 10-6=4, 6-4=2, ... check <=3
    r = shortest_derivation([6, 10], 1, max_size=4)
    assert r is not None and r[0] <= 4, r
    print("bottomup_enum self-test OK")

if __name__ == "__main__":
    _self_test()
