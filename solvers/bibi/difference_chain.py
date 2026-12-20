"""Bibi innovation: sorted-target difference chain.
Sort targets; construct first target + all gaps g_i=t_{i+1}-t_i.
Gaps are typically much smaller than targets, and gap values repeat/share
substructure. Total values = chain(first) U chain(gaps) + (t-1) adds.
Compare vs binary-union on synthetic clustered targets.
Premise: only wins when targets cluster (small gaps); audit gap
distribution on real puzzles first. Bibi 2026-12-21."""
def binary_vals(n):
    vals={1}; cur=1
    for bit in bin(n)[3:]:
        cur*=2; vals.add(cur)
        if bit=='1': cur+=1; vals.add(cur)
    return vals
def binary_union(targets):
    v=set()
    for t in targets: v|=binary_vals(t)
    return v
def difference_chain(targets):
    ts=sorted(set(targets))
    v=binary_vals(ts[0])
    for a,b in zip(ts,ts[1:]):
        if b-a>1: v|=binary_vals(b-a)
    return v, len(ts)-1
if __name__=='__main__':
    import random
    random.seed(7)
    for label, gen in [
        ('clustered', lambda: [10**14+random.randint(0,10**10) for _ in range(16)]),
        ('spread', lambda: [random.randint(10**10,10**15) for _ in range(16)]),
    ]:
        tb=td=0
        for _ in range(200):
            t=gen(); tb+=len(binary_union(t))
            v,adds=difference_chain(t); td+=len(v)+adds
        print(label,'binary-union',tb,'difference-chain',td)
