"""Cross-chain arithmetic joins for daily candidates.

The CPU path replays a small proof against a local equal-length parent.
GPU discovery extends Ross Wade's gpu_mitm2 (CC0, external dependency)
with a partitioned join of two three-instruction expressions. No submission.
"""
import argparse
import csv
import json
from collections import defaultdict
from itertools import product
from pathlib import Path

from cross_chain import ordered_retry
from frontier import digest, load_puzzles, read_bank, replay, peak_live, write_bank
from rewrite import deletion_masks, new_helpers, rescued, realize, triples
from splice import dependencies, recipes, schedule


def windows(puzzle, graph):
    # A bit that occurs in two goal cones may not be charged to either one.
    bits, anc = dependencies(graph)
    used = shared = 0
    for t in puzzle["goal"]:
        shared |= used & anc[t]
        used |= anc[t]
    for t in sorted(puzzle["goal"]):
        exclusive = anc[t] & ~shared
        if exclusive.bit_count() < 7:
            continue
        keep = {v for v in graph if not bits[v] & exclusive}
        yield t, keep | set(puzzle["start"]), exclusive.bit_count()


def swaps(puzzle, keep, goals):
    """Generate one-for-one replacements using parallel deletion masks."""
    starts = set(puzzle["start"])
    optional = sorted(keep - starts - goals)
    reach, allowed, uses = deletion_masks(starts, keep, optional)
    _, choices = new_helpers(keep, puzzle["limit"])
    for h, pairs in choices.items():
        mask = rescued(h, pairs, goals, reach, allowed, uses, minimum=1)
        while mask:
            bit = mask & -mask
            yield h, optional[bit.bit_length()-1]
            mask -= bit


def variants(puzzle, keep, target, depth):
    # Only the finally selected swaps are actually charged. Compatibility
    # and reachability are checked together before register allocation.
    table = defaultdict(list)
    if depth:
        goals = puzzle["goal"] - {target}
        first = list(swaps(puzzle, keep, goals))
        for h, old in first:
            if h != target:
                table[h].append(({h}, {old}))
        if depth >= 2:
            direct = set(table)
            for h, old in first:
                if h == target:
                    continue
                for v, y in swaps(puzzle, keep - {old} | {h}, goals):
                    if v != target and v not in keep and v not in direct:
                        table[v].append(({v}, {old}) if y == h else ({h,v}, {old,y}))
    return table


def repack(puzzle, graph, preferred, width=120, seed=0):
    """Find a topological order under 48 live registers, counting dead writes."""
    import random
    rng = random.Random(seed)
    inputs = list(dict.fromkeys(puzzle["start"]))
    values = list(graph)
    rank = {v: i for i, v in enumerate(preferred)}
    later = len(preferred)
    masks = {v: 1 << i for i, v in enumerate(values)}
    needs = [masks.get(x, 0) | masks.get(y, 0) for _,x,y in graph.values()]
    users = dict.fromkeys(inputs + values, 0)
    for v, (_, x, y) in graph.items():
        users[x] |= masks[v]
        users[y] |= masks[v]
    remaining_uses = [(users[x], users[y] if x != y else 0) for _, x, y in graph.values()]
    emits = [int(users[v] != 0) for v in values]
    children = []
    for v in values:
        u = users[v]
        group = []
        while u:
            bit = u & -u
            group.append((bit, needs[bit.bit_length()-1]))
            u -= bit
        children.append(group)
    priorities = [rank.get(v, later) for v in values]
    ready = sum(1 << i for i, required in enumerate(needs) if not required)
    beam = [(0, ready, sum(bool(users[v]) for v in inputs), 0.0, ())]
    for level in range(len(values)):
        options = {}
        for done, choices, live, penalty, order in beam:
            available = choices
            while available:
                bit = available & -available
                available -= bit
                i = bit.bit_length() - 1
                taken = done | bit
                if taken in options:
                    continue
                a, b = remaining_uses[i]
                freed = int((a & ~taken) == 0) + int(b != 0 and (b & ~taken) == 0)
                if live - freed + 1 > 48:
                    continue
                current = live - freed + emits[i]
                new = choices ^ bit
                for child, req in children[i]:
                    if not req & ~taken:
                        new |= child
                cost = 0.94*penalty + 0.04*max(0, priorities[i] - level) + 0.1*current
                score = current + cost - 0.15*new.bit_count() + rng.random()*0.65
                options[taken] = (score, new, current, cost, order, values[i])
        if not options:
            return None
        picks = sorted(options, key=lambda d:options[d][0])[:width]
        beam = []
        for done in picks:
            _, new, live, cost, order, value = options[done]
            beam.append((done,new,live,cost,order+(value,)))
    return schedule(puzzle, graph, {}, (), preferred=beam[0][-1])


def rebuild(puzzle, graph, keep, nodes, order, width):
    # Fast path for low register pressure, then prefer the parent recipes
    # and pick alternative formulas only where a parent operand disappeared.
    for preferred in (graph, {}):
        can, program = realize(puzzle, nodes, preferred)
        if not can:
            return None
        if program:
            return program
    program = ordered_retry(puzzle, nodes, list(graph))
    if program:
        return program
    ready = set(puzzle["start"])
    picked = {}
    for v,(op,x,y) in graph.items():
        if v in keep and v in nodes and x in ready and y in ready:
            picked[v] = (op,x,y)
            ready.add(v)
    edges = list(triples(nodes))
    # Use the recovered arithmetic path to break ties in the closure.
    priority = {v:i for i,v in enumerate(order)}
    edges.sort(key=lambda e: (priority.get(e[0], -1), e[0]))
    while not puzzle["goal"] <= ready:
        size = len(ready)
        for v, op, x, y in edges:
            if v not in ready and x in ready and y in ready:
                picked[v] = op,x,y
                ready.add(v)
        if len(ready) == size:
            return None
    for seed in range(3):
        program = repack(puzzle, picked, list(graph), width, seed)
        if program:
            return program


def certify(puzzle, parent, target, keep, added, removed, outputs, width):
    graph = recipes(puzzle, parent)
    if target not in outputs or set(removed) - keep:
        return None
    nodes = (keep | set(added) | set(outputs)) - set(removed)
    if not puzzle["goal"] <= nodes or not set(puzzle["start"]) <= nodes:
        return None
    if any(type(x) is not int or not 1 <= x <= puzzle["limit"] for x in nodes):
        return None
    if len(nodes - set(puzzle["start"])) >= len(parent):
        return None
    trial = rebuild(puzzle, graph, keep, nodes, outputs, width)
    if trial is not None:
        replay(puzzle, trial)
        if len(trial) < len(parent):
            return trial


# The high half is hashed in shards. Probe both T-v and T+v. A GPU match
# is only a proposal and may depend on mutually incompatible swaps.
KERNEL = r"""
extern "C" __global__ void six3(u64 T, const u64 *aa, long long na, const u64 *bb, long long nb,
         u64 L,u64* keys,u64 mask,int diag,int mode,int part,int allparts,
         long long lo,long long hi,unsigned* cnt,u64 *res){
    long long n=lo+blockIdx.x*(long long)blockDim.x+threadIdx.x;
    if(n>=hi||cnt[2])return;
    long long i=n/nb, j=n-i*nb;
    if(diag&&i>j)return;
    u64 a=aa[i], b=bb[j];
    if(!a||!b)return;
    u64 c=a+b,d=a>=b?a-b:b-a;
    #pragma unroll
    for(int op=0;op<5;++op){
        u64 v=op==0?c:op==1?d:op==2?app(2,a,b,L):op==3?app(3,a,b,L):app(3,b,a,L);
        if(!v||v>L)continue;
        if(mode==0){
           if(v<(T+1)/2||((mix64(v)>>40)&(allparts-1))!=part)continue;
           bool fresh=false;
           if(ht_insert(keys,mask,v,&fresh)<0) atomicAdd(cnt+1,1U);
           else if(fresh)atomicAdd(cnt,1U);
        }else{
           if(v>T/2 && v>L-T)continue;
           #pragma unroll
           for(int p=0;p<2;++p){
              u64 w=p==0?T-v:T+v;
              if((p==0 && v>T/2)||w>L||((mix64(w)>>40)&(allparts-1))!=part)continue;
              if(ht_find(keys,mask,w)>=0 && atomicCAS(cnt+2,0U,1U)==0){
                res[0]=v;res[1]=w;res[2]=p;
              }
           }
        }
    }
}
"""


def gpu_paths(pool, target, limit, parts):
    import cupy as cp
    import numpy as np
    import gpu_mitm2 as gm

    module = cp.RawModule(code=gm.CUDA_SRC+"\n"+KERNEL, options=("-std=c++14",))
    kernel = module.get_function("six3")
    solver = gm.GPUMITM2()
    solver.build(sorted(pool), limit)
    cap = 1 << 27
    keys = cp.empty(cap, dtype=cp.uint64)
    counts = cp.zeros(3, dtype=cp.uint32)
    answer = cp.zeros(3, dtype=cp.uint64)
    shapes = [(solver.r2list,solver.nr2,solver.pool,solver.m),
              (solver.r1list,solver.nr1,solver.r1list,solver.nr1)]
    for shard in range(parts):
        keys.fill(0)
        counts.fill(0)
        for mode in (0, 1):
            for diag, (a,na,b,nb) in enumerate(shapes):
                for lo in range(0, na*nb, 18000000):
                    hi = min(na*nb, lo+18000000)
                    kernel(((hi-lo+255)//256,), (256,), (
                        np.uint64(target), a, np.int64(na), b, np.int64(nb), solver.Lu,
                        keys, np.uint64(cap-1), np.int32(diag), np.int32(mode),
                        np.int32(shard), np.int32(parts), np.int64(lo), np.int64(hi),
                        counts, answer))
                    _, overflow, hit = counts.get()
                    if overflow:
                        raise RuntimeError("GPU shard full. Increase --parts.")
                    if not hit:
                        continue
                    x, y, subtract = map(int, answer.get())
                    counts[2] = 0
                    if (y-x if subtract else y+x) != target:
                        raise ValueError("Inconsistent GPU join")
                    paths = [solver.solve(v, maxc=3)[1] for v in (x,y)]
                    if all(paths):
                        yield paths[0] + paths[1] + [(target,"-" if subtract else "+",y,x)]


def search(puzzle, parent, target, keep, depth, parts, width):
    table = variants(puzzle, keep, target, depth)
    for steps in gpu_paths(keep | table.keys(), target, puzzle["limit"], parts):
        outputs = [v for v,_,_,_ in steps]
        needed = {a for _,_,x,y in steps for a in (x,y)} - keep - set(outputs)
        for moves in product(*(table[v] for v in sorted(needed))):
            added = set().union(*(x for x,y in moves))
            removed = set().union(*(y for x,y in moves))
            if removed & (needed | set(outputs)):
                continue
            trial = certify(puzzle,parent,target,keep,added,removed,outputs,width)
            if trial:
                return trial, dict(target=target, added=sorted(added), removed=sorted(removed),
                                   outputs=outputs, steps=steps)
    return None, None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("base", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--parent", action="append", type=Path, default=[],
                   help="Additional equal-cost parents in sparse CSVs")
    p.add_argument("--pool", action="append", type=Path, default=[], help="JSON {id: [program, ...]}")
    p.add_argument("--puzzles", type=Path, default=Path("data/puzzles.csv"))
    p.add_argument("--depth", type=int, choices=[0,1,2], default=2)
    p.add_argument("--parts", type=int, default=32)
    p.add_argument("--width", type=int, default=12)
    p.add_argument("--ids", nargs="+")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--gpu", action="store_true", help="Search all tails with cost >= 8")
    mode.add_argument("--proof", type=Path, help="Replay a local witness JSON on CPU")
    args = p.parse_args()
    if args.width <= 0 or args.parts <= 0 or args.parts & (args.parts-1):
        p.error("Use a positive width and a power of two for parts")
    puzzles = load_puzzles(args.puzzles)
    bank = read_bank(args.base,puzzles)
    parents = {k:[v] for k,v in bank.items()}
    for path in args.parent:
        for key,r in read_bank(path,puzzles,partial=True).items():
            parents[key].append(r)
    for path in args.pool:
        for key,group in json.loads(path.read_bytes()).items():
            parents[key].extend(group)
    proofs = json.loads(args.proof.read_bytes()) if args.proof else {}
    ids = args.ids or sorted(proofs or bank)
    if not set(ids) <= bank.keys() or len(ids) != len(set(ids)):
        p.error("Unknown or duplicate ID")
    args.out.mkdir(parents=True,exist_ok=False)
    log = dict(base=digest(args.base), paths={str(x):digest(x) for x in args.parent+args.pool},
               depth=args.depth, parts=args.parts, width=args.width)
    patch, certs = {}, {}
    count = 0
    with (args.out/"windows.csv").open("x", newline="", encoding="utf8") as f:
        rows = csv.writer(f)
        rows.writerow(["id","index","length","target","cost","outcome"])
        for key in ids:
            puzzle = puzzles[key]
            seen = set()
            for idx, parent in enumerate(parents[key]):
                if len(parent) != len(bank[key]):
                    continue
                signature = frozenset(replay(puzzle,parent))
                if signature in seen:
                    continue
                seen.add(signature)
                count += 1
                graph = recipes(puzzle,parent)
                for target, keep, cost in windows(puzzle,graph):
                    trial, proof = None, None
                    status = "scan"
                    if cost >= 8 and args.gpu:
                        trial, proof = search(puzzle,parent,target,keep,args.depth,args.parts,args.width)
                        status = "tested"
                    elif args.proof and key in proofs and target == proofs[key]["target"]:
                        proof = proofs[key]
                        trial = certify(puzzle,parent,target,keep,proof["added"],proof["removed"],
                                        proof["outputs"],args.width)
                        status = "replay"
                    if trial and len(trial) < len(patch.get(key,bank[key])):
                        patch[key] = trial
                        certs[key] = proof
                        status = "shorter"
                        print(key,len(parent),"->",len(trial),"peak",peak_live(trial),flush=True)
                    rows.writerow([key,idx,len(parent),target,cost,status])
                    f.flush()
    log.update(ids=len(ids), parents=count, wins=len(patch),
               saved=sum(len(bank[k])-len(v) for k,v in patch.items()))
    (args.out/"summary.json").write_text(json.dumps(log,indent=2),encoding="utf8")
    if args.proof and (set(proofs) & set(ids)) - patch.keys():
        raise ValueError("A requested proof did not yield a strict improvement")
    if patch:
        write_bank(args.out/"patch.csv",patch)
        (args.out/"proof.json").write_text(json.dumps(certs,indent=2),encoding="utf8")
    print("parents",count,"wins",len(patch),"saved",log["saved"])


if __name__ == "__main__":
    main()
