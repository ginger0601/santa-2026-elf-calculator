# -*- coding: utf-8 -*-
"""R64 board 3: reverse constructor from suffix cut points (PLAN.md section 3).

State: U pending non-initial targets, F values live at suffix entry, D values
already written in the constructed suffix.  Reverse instruction u = y op v,
two capacity checks, lower-bound check |D| + |(U|F)-S| <= bound, and register
allocation only at completion.  A uses formulas seen in parent/archive programs;
B also solves arithmetic for a new operand.
"""
import argparse
import hashlib
import json
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(r'D:/space/codex')
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'solvers' / 'workbuddy'))

import frontier
from splice import recipes

OPS = {'+': lambda a, b: a + b, '-': lambda a, b: a - b,
       '*': lambda a, b: a * b, '/': lambda a, b: a // b if b and a % b == 0 else None}

PILOT4 = ['scored_0992', 'scored_0729', 'scored_0781', 'scored_0848']
STATE_CAP = 128
OUT_QUOTA = 32
CHILD_CAP = {'A': 96, 'B': 96}
B_Y_CAP = 10
B_A_CAP = 12


def value_instructions(puzzle, program):
    regs = list(puzzle['start']) + [None] * (48 - len(puzzle['start']))
    out = []
    for op, i, j, d in program:
        a, b = regs[i], regs[j]
        v = OPS[op](a, b)
        regs[d] = v
        out.append((v, op, a, b))
    return out


def allocate(puzzle, insts):
    """Greedy 48-register allocation for a value-instruction sequence."""
    users = Counter()
    for y, op, a, b in insts:
        users[a] += 1
        users[b] += 1
    slots = {}
    free = set(range(48))
    for idx, v in enumerate(puzzle['start']):
        if users.get(v, 0) > 0 and v not in slots:
            slots[v] = idx
            free.discard(idx)
    prog = []
    for y, op, a, b in insts:
        if a not in slots or b not in slots:
            return None
        i, j = slots[a], slots[b]
        for x in (a, b):
            users[x] -= 1
            if users[x] == 0 and x in slots:
                free.add(slots.pop(x))
        if not free:
            return None
        dest = min(free)
        free.remove(dest)
        prog.append([op, i, j, dest])
        if users.get(y, 0) > 0:
            slots[y] = dest
        else:
            free.add(dest)
    return prog


class Node:
    __slots__ = ('U', 'F', 'D', 'depth', 'f', 'parent', 'choice', 'deviated',
                 'origin_cut', 'dev_at', 'out_count')

    def __init__(self, U, F, D, depth, f, parent, choice, deviated,
                 origin_cut, dev_at, out_count):
        self.U, self.F, self.D = U, F, D
        self.depth, self.f = depth, f
        self.parent, self.choice = parent, choice
        self.deviated = deviated
        self.origin_cut = origin_cut
        self.dev_at = dev_at
        self.out_count = out_count


def reverse_cuts(puzzle, inst):
    """Reverse replay of the parent: state at each suffix length d."""
    S = set(puzzle['start'])
    goals = set(puzzle['goal'])
    L = len(inst)
    U = goals - S
    F = set()
    D = set()
    states = {0: (frozenset(U), frozenset(F), frozenset(D))}
    maxFy = 0
    maxF2 = 0
    bad = None
    for d in range(1, L + 1):
        y, op, a, b = inst[L - d]
        if not ((y in U or y in F) and y not in S):
            bad = {'reason': 'bad_y', 'd': d, 'idx': L - d, 'y': y}
            break
        if a in D or b in D or a == y or b == y:
            bad = {'reason': 'bad_operand', 'd': d, 'idx': L - d, 'y': y, 'a': a, 'b': b}
            break
        Fy = F | {y}
        maxFy = max(maxFy, len(Fy))
        F2 = (F - {y}) | {a, b}
        maxF2 = max(maxF2, len(F2))
        if len(Fy) > 48 or len(F2) > 48:
            bad = {'reason': 'capacity', 'd': d, 'idx': L - d, 'fy': len(Fy), 'f2': len(F2)}
            break
        U = U - {y}
        F = F2
        D.add(y)
        states[d] = (frozenset(U), frozenset(F), frozenset(D))
    return states, {'bad': bad, 'max_Fy': maxFy, 'max_F2': maxF2, 'states': len(states)}


def regress(puzzle, P):
    t0 = time.process_time()
    L = len(P)
    inst = value_instructions(puzzle, P)
    states, info = reverse_cuts(puzzle, inst)
    S = set(puzzle['start'])
    bound_ok = 0
    lb_le = 0
    lb_fail = 0
    for d, (U, F, D) in states.items():
        p = len((set(F) | set(U)) - S)
        lb = d + p
        if lb <= L:
            bound_ok += 1
        if lb <= L - 1:
            lb_le += 1
        else:
            lb_fail += 1
    complete = False
    if info['bad'] is None and L in states:
        U, F, D = states[L]
        complete = (not U) and set(F) <= S
    prog2 = None
    valid2 = False
    seq_match = False
    if complete:
        prog2 = allocate(puzzle, inst)
        if prog2 is not None:
            try:
                frontier.replay(puzzle, prog2)
                valid2 = (len(prog2) == L)
                seq_match = value_instructions(puzzle, prog2) == inst
            except ValueError:
                valid2 = False
    out = {
        'id': puzzle['id'], 'L': L, 'cuts_checked': len(states),
        'bad': info['bad'], 'max_Fy': info['max_Fy'], 'max_F2': info['max_F2'],
        'lb_le_L': bound_ok, 'lb_le_Lm1': lb_le, 'lb_gt_Lm1': lb_fail,
        'full_state_complete': complete,
        'restored_len': None if prog2 is None else len(prog2),
        'restored_replay_valid': valid2,
        'value_sequence_same': seq_match,
        'regression_pass': bool(info['bad'] is None and complete and valid2 and
                                info['max_Fy'] <= 48 and info['max_F2'] <= 48 and
                                bound_ok == len(states)),
        'cpu_s': round(time.process_time() - t0, 4),
    }
    return out


def make_formula_db(puzzle, programs):
    rdb = {}
    for prog in programs:
        for v, (op, a, b) in recipes(puzzle, prog).items():
            rdb.setdefault(v, set()).add((op, a, b))
    return {v: sorted(s) for v, s in rdb.items()}


def valid_programs(puzzle, programs):
    out = []
    for q in programs:
        if isinstance(q, list):
            try:
                frontier.replay(puzzle, q)
                out.append(q)
            except ValueError:
                pass
    return out


def solve_group(puzzle, P, pool_list, group, budget, seed):
    t0 = time.process_time()
    w0 = time.time()
    deadline = t0 + budget
    L = len(P)
    bound = L - 1
    S = set(puzzle['start'])
    goals = set(puzzle['goal'])
    limit = puzzle['limit']
    inst = value_instructions(puzzle, P)
    cut_states, cut_info = reverse_cuts(puzzle, inst)

    known = set(S) | set(goals)
    for y, op, a, b in inst:
        known.update((y, a, b))
    progs = [P] + valid_programs(puzzle, pool_list)
    if group == 'A':
        rdb = make_formula_db(puzzle, progs)
        for dct in rdb.values():
            for op, a, b in dct:
                known.update((a, b))
    else:
        rdb = {}
    bitid = {}
    next_id = [0]

    def bitget(v):
        return bitid.get(v, 0)

    def bitof(v):
        b = bitid.get(v)
        if b is None:
            b = 1 << next_id[0]
            next_id[0] += 1
            bitid[v] = b
        return b

    for v in list(known | S | goals):
        bitof(v)

    seeds = {}
    seed_keys = set()
    seed_uf = set()
    for d, (U, F, Dset) in cut_states.items():
        p = len((set(F) | set(U)) - S)
        if d + p <= bound:
            Db = 0
            for v in Dset:
                Db |= bitof(v)
            assert Db.bit_count() == d
            node = Node(U, F, Db, d, d + p, None, None, False, L - d, None, 0)
            seeds[d] = node
            seed_keys.add((d, U, F, Db))
            seed_uf.add((L - d, U, F))
    stats = Counter()
    stats['seeds_total'] = len(seeds)
    best = [None]
    truncated = [False]
    max_layer = [0]
    completions = []
    dev_completions = []

    def build_program(node):
        choices = []
        cur = node
        start_cut_t = None
        while cur is not None:
            if cur.parent is None:
                start_cut_t = L - cur.depth
                break
            choices.append(cur.choice)
            cur = cur.parent
        if start_cut_t is None:
            return None
        prefix_insts = list(reversed(choices))
        insts = prefix_insts + inst[start_cut_t:]
        if len(insts) != node.depth:
            return None
        prog = allocate(puzzle, insts)
        if prog is None:
            return None
        try:
            frontier.replay(puzzle, prog)
        except ValueError:
            return None
        if len(prog) != node.depth:
            return None
        return prog

    def child_transition(node, y, op, a, b, out_new):
        U, F, D = node.U, node.F, node.D
        if y in S or not (y in U or y in F):
            return None
        if a <= 0 or b <= 0 or a == y or b == y:
            return None
        if D & bitget(a) or D & bitget(b):
            return None
        if D & bitget(y):
            return None
        stats['trans_total'] += 1
        fy = len(F) + (0 if y in F else 1)
        if fy > 48:
            stats['cap1_drop'] += 1
            return None
        F2 = (F - {y}) | {a, b}
        if len(F2) > 48:
            stats['cap2_drop'] += 1
            return None
        U2 = U - {y}
        D2 = D | bitof(y)
        d2 = node.depth + 1
        p = len((F2 | U2) - S)
        if d2 + p > bound:
            stats['bound_drop'] += 1
            return None
        val = OPS[op](a, b)
        if val != y or not (1 <= y <= limit):
            stats['arith_drop'] += 1
            return None
        out2 = node.out_count + (1 if out_new else 0)
        dev = node.deviated
        dev_at = node.dev_at
        if not dev:
            t_parent = L - node.depth
            if 0 <= t_parent - 1 < L:
                py, pop, pa, pb = inst[t_parent - 1]
                if not (py == y and pop == op and pa == a and pb == b):
                    dev = True
                    dev_at = t_parent
            else:
                dev = True
                dev_at = t_parent
        return Node(U2, F2, D2, d2, d2 + p, node, (y, op, a, b), dev,
                    node.origin_cut, dev_at, out2)

    def generate_A(node):
        out = []
        pending = (node.U | node.F) - S
        for y in sorted(pending):
            flist = rdb.get(y)
            if not flist:
                stats['no_formula_y'] += 1
                continue
            for op, a, b in flist:
                if a == y or b == y:
                    continue
                ch = child_transition(node, y, op, a, b, False)
                if ch is not None:
                    out.append(ch)
                    stats['formula_tries'] += 1
        return out

    def generate_B(node):
        out = []
        ys = sorted(node.F - S) + sorted((node.U - S) - node.F)
        if len(ys) > B_Y_CAP:
            stats['y_capped'] += len(ys) - B_Y_CAP
            ys = ys[:B_Y_CAP]
        for y in ys:
            if y in S:
                continue
            seen_a = set()
            a_list = []
            for a in sorted(node.F) + sorted(S) + sorted((node.U - S) - node.F):
                if a == y or a in seen_a or a <= 0:
                    continue
                if node.D & bitget(a):
                    continue
                seen_a.add(a)
                a_list.append(a)
                if len(a_list) >= B_A_CAP:
                    break
            produced = 0
            for a in a_list:
                solved = []
                b = y - a
                if 1 <= b <= limit:
                    solved.append(('+', a, b))
                if y % a == 0:
                    b = y // a
                    if 1 <= b <= limit:
                        solved.append(('*', a, b))
                b = a - y
                if 1 <= b <= limit:
                    solved.append(('-', a, b))
                b = y + a
                if b <= limit:
                    solved.append(('-', b, a))
                if a % y == 0:
                    b = a // y
                    if 1 <= b <= limit:
                        solved.append(('/', a, b))
                b = y * a
                if b <= limit:
                    solved.append(('/', b, a))
                seen = set()
                for op, aa, bb in solved:
                    key = (op, aa, bb)
                    if key in seen:
                        continue
                    seen.add(key)
                    if OPS[op](aa, bb) != y:
                        continue
                    out_new = (aa not in known) or (bb not in known)
                    ch = child_transition(node, y, op, aa, bb, out_new)
                    if ch is not None:
                        out.append(ch)
                        produced += 1
                        stats['formula_tries'] += 1
            if produced == 0:
                stats['no_formula_y'] += 1
        return out

    layer = {}
    for d in range(0, bound + 1):
        if time.process_time() > deadline:
            truncated[0] = True
            stats['deadline_layer'] = d
            break
        states = dict(layer)
        if d in seeds:
            sd = seeds[d]
            dup = False
            for n in states.values():
                if n.U == sd.U and n.F == sd.F and n.D == sd.D:
                    dup = True
                    break
            if not dup:
                states[(sd.U, sd.F, sd.D)] = sd
                stats['seeds_injected'] += 1
        if len(states) > STATE_CAP:
            vals = list(states.values())
            out_vals = [n for n in vals if n.out_count > 0]
            rest = [n for n in vals if n.out_count == 0]
            out_vals.sort(key=lambda n: (n.f, len(n.F), n.out_count, n.depth))
            rest.sort(key=lambda n: (n.f, len(n.F), n.depth))
            keep_vals = out_vals[:OUT_QUOTA]
            stats['out_reserved_kept'] += len(keep_vals)
            keep_ids = set(id(n) for n in keep_vals)
            rest_keep = [n for n in rest if id(n) not in keep_ids][:STATE_CAP - len(keep_vals)]
            kept = keep_vals + rest_keep
            stats['layer_dropped'] += len(vals) - len(kept)
            kept.sort(key=lambda n: (n.f, len(n.F), n.depth))
            layer_nodes = kept
        else:
            layer_nodes = sorted(states.values(), key=lambda n: (n.f, len(n.F), n.depth))
        if not layer_nodes:
            continue
        if d > max_layer[0]:
            max_layer[0] = d
        stats['max_layer_states'] = max(stats['max_layer_states'], len(layer_nodes))
        for node in layer_nodes:
            if not node.U and node.F <= S:
                stats['complete_states'] += 1
                prog = build_program(node)
                if prog is None:
                    stats['schedule_fail'] += 1
                    continue
                completions.append({'d': node.depth, 'out_count': node.out_count,
                                    'deviated': node.deviated, 'origin_cut': node.origin_cut,
                                    'dev_at': node.dev_at})
                if node.deviated:
                    dev_completions.append({'d': node.depth, 'origin_cut': node.origin_cut,
                                            'dev_at': node.dev_at})
                if best[0] is None or len(prog) < best[0][0]:
                    best[0] = (len(prog), prog, node)
                stats['completions'] += 1
        if best[0] is not None and best[0][0] < L:
            stats['stopped_on_win'] = 1
            break
        next_states = {}
        gen = generate_A if group == 'A' else generate_B
        for node in layer_nodes:
            if time.process_time() > deadline:
                truncated[0] = True
                break
            stats['states_expanded'] += 1
            children = gen(node)
            if len(children) > CHILD_CAP[group]:
                children.sort(key=lambda n: (n.f, len(n.F), n.out_count, n.depth))
                stats['children_capped'] += len(children) - CHILD_CAP[group]
                children = children[:CHILD_CAP[group]]
            for ch in children:
                key = (ch.U, ch.F, ch.D)
                if key in next_states:
                    stats['state_dup'] += 1
                    continue
                next_states[key] = ch
                if (d + 1, ch.U, ch.F, ch.D) in seed_keys:
                    stats['met_parent_state'] += 1
                if (L - (d + 1), ch.U, ch.F) in seed_uf:
                    stats['met_parent_cut_uf'] += 1
        layer = next_states
        if not layer:
            stats['exhausted_at_layer'] = d + 1
            break

    cpu = time.process_time() - t0
    wall = time.time() - w0
    return {
        'group': group, 'id': puzzle['id'], 'L': L, 'bound': bound,
        'cpu_s': round(cpu, 3), 'wall_s': round(wall, 3),
        'budget_s': budget, 'seed': seed,
        'truncated': bool(truncated[0]),
        'cut_info': cut_info,
        'deepest_layer': max_layer[0],
        'stats': dict(stats),
        'best_len': None if best[0] is None else best[0][0],
        'saved': 0 if best[0] is None else max(0, L - best[0][0]),
        'completions': completions[:20],
        'dev_completions': dev_completions[:20],
        'earliest_dev_cut': min((x['dev_at'] for x in dev_completions if x['dev_at'] is not None), default=None),
        'earliest_seed_cut': min((x['origin_cut'] for x in dev_completions if x['origin_cut'] is not None), default=None),
        'program': None if best[0] is None else best[0][1],
        'program_sha256_16': None if best[0] is None else hashlib.sha256(
            json.dumps(best[0][1], separators=(',', ':')).encode()).hexdigest()[:16],
    }


def run_one(args):
    pid, group, P, pool_list, budget, seed = args
    puz = frontier.load_puzzles(Path(r'D:/space/codex/data/puzzles.csv'))
    return solve_group(puz[pid], P, pool_list, group, budget, seed)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('regress')
    pb = sub.add_parser('bench')
    pb.add_argument('--out', type=Path, required=True)
    pb.add_argument('--budget', type=float, default=60.0)
    pb.add_argument('--seed', type=int, default=6201)
    pb.add_argument('--workers', type=int, default=8)
    pb.add_argument('--ids', default=','.join(PILOT4))
    args = ap.parse_args()

    puz = frontier.load_puzzles(Path(r'D:/space/codex/data/puzzles.csv'))
    base = frontier.read_bank(Path(r'D:/space/codex/submissions/local-verified-124146/candidate.csv'), puz)
    if args.cmd == 'regress':
        out = regress(puz['scored_0992'], base['scored_0992'])
    else:
        pool = json.load(open(r'D:/space/codex/data/wb_r61/pool.json', encoding='utf-8'))
        ids = [x for x in args.ids.split(',') if x]
        args.out.mkdir(parents=True, exist_ok=False)
        tasks = []
        for pid in ids:
            for group in ('A', 'B'):
                tasks.append((pid, group, base[pid], pool[pid], args.budget, args.seed))
        t0 = time.time()
        recs = []
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(run_one, task): (task[0], task[1]) for task in tasks}
            for fut in futs:
                try:
                    recs.append(fut.result())
                except Exception as e:
                    pid, group = futs[fut]
                    recs.append({'id': pid, 'group': group, 'error': repr(e)})
        wall = time.time() - t0
        recs.sort(key=lambda r: (r['id'], r['group']))
        saved_total = 0
        wins = 0
        with (args.out / 'results.jsonl').open('w', encoding='utf-8') as f:
            for r in recs:
                prog = r.get('program')
                slim = {k: v for k, v in r.items() if k != 'program'}
                slim['has_program'] = prog is not None
                f.write(json.dumps(slim, ensure_ascii=False) + '\n')
                if prog is not None:
                    (args.out / (r['id'] + '_' + r['group'] + '.json')).write_text(
                        json.dumps(r, ensure_ascii=False), encoding='utf-8')
                    if len(prog) < r['L']:
                        saved_total += r['L'] - len(prog)
                        wins += 1
        summary = {
            'budget_s': args.budget, 'seed': args.seed, 'workers': args.workers,
            'wall_s': round(wall, 2), 'puzzles': ids,
            'tasks': len(tasks), 'errors': [r for r in recs if 'error' in r],
            'wins': wins, 'saved_total': saved_total,
            'a_cpu_sum': round(sum(r.get('cpu_s', 0) for r in recs if r.get('group') == 'A'), 2),
            'b_cpu_sum': round(sum(r.get('cpu_s', 0) for r in recs if r.get('group') == 'B'), 2),
            'per_task': [{k: r.get(k) for k in
                          ('id', 'group', 'cpu_s', 'wall_s', 'truncated', 'deepest_layer',
                           'best_len', 'saved', 'earliest_dev_cut', 'earliest_seed_cut')}
                         | {'stats': r.get('stats'), 'error': r.get('error')}
                         for r in recs],
        }
        (args.out / 'summary.json').write_text(json.dumps(summary, indent=1, ensure_ascii=False),
                                               encoding='utf-8')
        out = summary
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
