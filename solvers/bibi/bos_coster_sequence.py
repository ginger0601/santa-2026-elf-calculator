"""Bibi pool-external: Bos-Coster / Yao addition-sequence heuristic.
Addition sequence for targets r1..rt: chain containing all targets.
Yao: optimal length ~ log r + t/loglog r. Bos-Coster heuristic:
repeatedly take the two largest remaining values a>=b, record a-b (or a//2
if a even and close), reduce until all small, then reverse-build.
Local use: target-subset tail replacement, not whole-puzzle rebuild.
Source: Gordon 1997 survey of fast exponentiation, sec 1.3.
Synthetic-tested by Bibi 2026-12-20; real effect by WorkBuddy."""
def bos_coster(targets):
    vals = sorted(set(t for t in targets if t > 1))
    steps = []  # (result, a, b, op) reverse construction
    cur = list(vals)
    guard = 0
    while cur and max(cur) > 2 and guard < 10000:
        guard += 1
        cur.sort()
        a = cur[-1]
        if a % 2 == 0:
            half = a // 2
            steps.append((a, half, half, '+'))
            cur[-1] = half
        else:
            b = cur[-2] if len(cur) > 1 else 1
            d = a - b
            if d >= 1 and d != a:
                steps.append((a, b, d, '+'))
                cur[-1] = d
            else:
                steps.append((a, a - 1, 1, '+'))
                cur[-1] = a - 1
        cur = sorted(set(x for x in cur if x > 1))
    # forward: values needed
    needed = set(vals) | {1, 2}
    for r, x, y, _ in steps:
        needed.add(r); needed.add(x); needed.add(y)
    return sorted(needed), steps

def binary_union(targets):
    vals = {1}
    for t in targets:
        cur = 1
        for bit in bin(t)[3:]:
            cur *= 2; vals.add(cur)
            if bit == '1':
                cur += 1; vals.add(cur)
    return sorted(vals)

if __name__ == '__main__':
    import random
    random.seed(3)
    tb = tc = 0
    for _ in range(200):
        targets = [random.randint(10**10, 10**15) for _ in range(16)]
        tb += len(binary_union(targets))
        tc += len(bos_coster(targets)[0])
    print('synthetic binary-union values:', tb)
    print('synthetic bos-coster values:  ', tc)
