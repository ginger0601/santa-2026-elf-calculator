"""Enumerative window superoptimization (live-out constrained), Santa 2026 local patch.

Premise (checked under contest rules): a window replacement is valid iff,
starting from the exact live-in value set, every instruction is legal
(+ - * / ; subtraction strictly positive, division exact, result <= limit,
positive integers) and the replacement produces every required live-out
value plus every target value that was only covered inside the window.
No lower-bound assumption is used: BFS by increasing length over value
sets proves minimality within the searched value universe (live-in values
plus values reachable in <=k-1 steps, capped). Net cost = replacement
length vs original window length, all instructions counted.

Method lineage: Massalin enumerative superoptimization; GreenThumb/LENS
context-aware window decomposition (Phothilimthana et al., ASPLOS'16,
UCB/EECS-2016-8). Self-implemented, no third-party code.
"""
from collections import deque
from itertools import combinations

def legal_results(vals, limit):
    """All (result, op, a, b) one legal instruction from value set vals."""
    vs = sorted(vals)
    out = {}
    for a in vs:
        for b in vs:
            cands = [(a + b, '+', a, b), (a * b, '*', a, b)]
            if a > b:
                cands.append((a - b, '-', a, b))
            if b != 0 and a % b == 0:
                cands.append((a // b, '/', a, b))
            for r, op, x, y in cands:
                if 0 < r <= limit and r not in vals and r not in out:
                    out[r] = (op, x, y)
    return out

def shortest_window(live_in, required, limit, max_len):
    """BFS: shortest instruction list whose produced values cover `required`.
    Returns (instructions, covered_required) or None if > max_len."""
    required = set(required) - set(live_in)
    if not required:
        return [], set()
    # state = frozenset of available values (live_in + produced)
    start = frozenset(live_in)
    seen = {start}
    q = deque([(start, [])])
    while q:
        vals, prog = q.popleft()
        if len(prog) >= max_len:
            continue
        for r, (op, a, b) in legal_results(vals, limit).items():
            nprog = prog + [(op, a, b, r)]
            nvals = vals | {r}
            if required <= nvals:
                return nprog, required
            if nvals not in seen:
                seen.add(nvals)
                q.append((nvals, nprog))
    return None

def try_window(live_in, window_len, required, limit):
    """Return replacement strictly shorter than window_len, else None."""
    res = shortest_window(live_in, required, limit, window_len - 1)
    return res[0] if res else None

def replay(live_in, prog, limit):
    vals = set(live_in)
    for op, a, b, r in prog:
        assert a in vals and b in vals, "operand not available"
        exp = {'+': a + b, '-': a - b, '*': a * b, '/': a // b if b and a % b == 0 else None}[op]
        assert exp == r and 0 < r <= limit, "illegal instruction"
        if op == '-':
            assert a > b
        vals.add(r)
    return vals

if __name__ == "__main__":
    # Synthetic self-test 1: redundant window compresses.
    # live_in {2,3}, original window (5 steps): 5,6,11,30,31 -> required {31}
    # shortest: 2+3=5? 31 = 5*6+1 needs 1; try 3*3=9,9+... BFS finds optimum.
    prog = try_window({2, 3}, window_len=5, required={31}, limit=10**6)
    assert prog is not None and len(prog) < 5, prog
    assert 31 in replay({2, 3}, prog, 10**6)
    print("test1 window 5 ->", len(prog), prog)
    # Test 2: already-optimal window not falsely compressed.
    # required {5,6} from {2,3}: needs exactly 2 steps (2+3, 2*3); window_len=2
    assert try_window({2, 3}, window_len=2, required={5, 6}, limit=10**6) is None
    print("test2 optimal window correctly not compressed")
    # Test 3: live-out + in-window-only target both preserved.
    prog = try_window({4, 7}, window_len=6, required={28, 11, 39}, limit=10**6)
    assert prog is not None and len(prog) < 6
    vals = replay({4, 7}, prog, 10**6)
    assert {28, 11, 39} <= vals
    print("test3 window 6 ->", len(prog), prog)
    # Test 4: legality - division/subtraction constraints enforced in replay.
    prog = try_window({6, 4}, window_len=4, required={3, 10}, limit=10**6)
    assert prog is not None
    assert {3, 10} <= replay({6, 4}, prog, 10**6)
    print("test4", prog)
    print("ALL SYNTHETIC TESTS PASS (correctness only; no real-puzzle gain claimed)")
