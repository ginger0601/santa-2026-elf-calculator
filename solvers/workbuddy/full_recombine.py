# -*- coding: utf-8 -*-
"""R63 board 4: full-puzzle recipe-graph CP-SAT recombination (PLAN.md section 4)."""
import argparse, json, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(r'D:/space/codex')
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'solvers' / 'workbuddy'))
from ortools.sat.python import cp_model
import frontier
from splice import recipes, schedule
from tail_join import repack

OPS = {'+': lambda a, b: a + b, '-': lambda a, b: a - b, '*': lambda a, b: a * b,
       '/': lambda a, b: a // b}


def recipe_edges(puzzle, program):
    """Return (valueset, set of normalized (op,a,b,v) edges) for a verified program."""
    start = set(puzzle['start'])
    regs = list(puzzle['start']) + [None] * (48 - len(puzzle['start']))
    g = recipes(puzzle, program)
    edges = set()
    for v, (op, a, b) in g.items():
        if op in '+*':
            a, b = sorted((a, b))
        edges.add((op, a, b, v))
    return frozenset(g) | start, frozenset(edges)


def order_of(puzzle, program):
    regs = list(puzzle['start']) + [None] * (48 - len(puzzle['start']))
    out = []
    seen = set(puzzle['start'])
    for op, i, j, d in program:
        v = OPS[op](regs[i], regs[j])
        regs[d] = v
        if v not in seen:
            seen.add(v)
            out.append(v)
    return out


class Node:
    pass


def solve_model(puzzle, edge_sets, L, limit_s, seed, block_sets):
    nodes = Node()
    nodes.puzzle = puzzle
    start = set(puzzle['start'])
    edges = {}
    for src_idx, es in enumerate(edge_sets):
        for e in es:
            edges.setdefault(e, set()).add(src_idx)
    values = set()
    for op, a, b, v in edges:
        values.update((a, b, v))
    nonstart = sorted(values - start)
    goals = sorted(puzzle['goal'])
    model = cp_model.CpModel()
    x = {v: model.NewBoolVar(f'x_{i}') for i, v in enumerate(nonstart)}
    z = {}
    producers = {v: [] for v in nonstart}
    for ei, (op, a, b, v) in enumerate(sorted(edges)):
        ze = model.NewBoolVar(f'z_{ei}')
        z[(op, a, b, v)] = ze
        producers[v].append(ze)
        for u in (a, b):
            if u not in start:
                model.Add(x[u] >= ze) if u in x else None
    for t in goals:
        if t not in start:
            model.Add(x[t] == 1)
    for v in nonstart:
        model.Add(sum(producers[v]) == x[v])
    p = {v: model.NewIntVar(0, len(nonstart), f'p_{i}') for i, v in enumerate(nonstart)}
    for (op, a, b, v), ze in z.items():
        if a not in start:
            model.Add(p[v] >= p[a] + 1).OnlyEnforceIf(ze)
        if b not in start:
            model.Add(p[v] >= p[b] + 1).OnlyEnforceIf(ze)
    model.Add(sum(x.values()) <= L - 1)
    model.Minimize(sum(x.values()))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = limit_s
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = seed
    solver.parameters.cp_model_probing_level = 0
    st = solver.Solve(model)
    status = solver.StatusName(st)
    info = {'status': status, 'wall_s': round(solver.WallTime(), 3), 'attempts': 1}
    if status not in ('OPTIMAL', 'FEASIBLE'):
        info['selected'] = 0
        info['schedule_fail'] = 0
        info['best'] = None
        return info
    chosen = [e for e, ze in z.items() if solver.Value(ze)]
    graph = {v: (op, a, b) for op, a, b, v in chosen}
    info['objective'] = solver.ObjectiveValue()
    info['selected'] = len(graph)
    return info, graph


def compile_graph(puzzle, graph, preferred_orders, seed):
    """Try schedule + repack under 48 registers; return program or None."""
    attempts = []
    prog = schedule(puzzle, {}, {v: (op, a, b) for v, (op, a, b) in graph.items()}, ())
    attempts.append(('schedule', prog is not None))
    if prog is not None:
        return prog, attempts
    for pi, pref in enumerate(preferred_orders):
        for s in (seed, seed + 1):
            prog = repack(puzzle, graph, pref, width=120, seed=s)
            attempts.append((f'repack{pi}_s{s}', prog is not None))
            if prog is not None:
                return prog, attempts
    return None, attempts


def run_group(puzzle, programs, L, limit_s, seed, label, order_sources):
    edge_sets = []
    seen = set()
    src_edges = []
    for q in programs:
        _, es = recipe_edges(puzzle, q)
        if es not in seen:
            seen.add(es)
            edge_sets.append(es)
        src_edges.append(es)
    preferred_orders = []
    seenp = set()
    for q in programs:
        o = tuple(order_of(puzzle, q))
        if o not in seenp:
            seenp.add(o)
            preferred_orders.append(o)
    preferred_orders = preferred_orders[:4]
    blocked = []
    attempts_total = 0
    schedule_fail = 0
    exclude = 0
    best = None
    best_graph = None
    t0 = time.process_time()
    remaining = limit_s
    logs = []
    while remaining > 0.2:
        res = solve_model(puzzle, edge_sets, L, remaining, seed, blocked)
        attempts_total += 1
        logs.append({'status': res[0]['status'], 'wall_s': res[0]['wall_s'], 'selected': res[0]['selected']})
        if res[0]['status'] not in ('OPTIMAL', 'FEASIBLE'):
            break
        info, graph = res
        elapsed = time.process_time() - t0
        remaining = limit_s - elapsed
        prog, atts = compile_graph(puzzle, graph, preferred_orders, seed)
        if prog is None:
            schedule_fail += 1
            exclude += 1
            # exclude this exact chosen graph by blocking all its chosen edges being simultaneously selected
            blocked.append(frozenset(graph.items()))
            # encode blocking at model level via callback: handled below
            break
        if len(prog) < L:
            frontier.replay(puzzle, prog)
            best = prog
            best_graph = graph
            break
        else:
            exclude += 1
            blocked.append(frozenset(graph.items()))
            break
    cpu = time.process_time() - t0
    return {'label': label, 'n_programs': len(programs), 'edge_sets': len(edge_sets),
            'edges': len(set().union(*edge_sets)) if edge_sets else 0,
            'L': L, 'cpu_s': round(cpu, 3), 'limit_s': limit_s,
            'attempts': attempts_total, 'logs': logs,
            'schedule_fail': schedule_fail, 'excluded': exclude,
            'best_len': len(best) if best else None,
            'peak': frontier.peak_live(best) if best else None,
            'saved': (L - len(best)) if best else 0,
            'blocked': len(blocked)}, best


def solve_with_blocking(puzzle, edge_sets, L, limit_s, seed, blocked_graphs):
    """Same model with explicit nogood clauses for previously scheduled-failed graphs."""
    start = set(puzzle['start'])
    edges = {}
    for src_idx, es in enumerate(edge_sets):
        for e in es:
            edges.setdefault(e, set()).add(src_idx)
    nonstart = sorted({u for op, a, b, v in edges for u in (a, b, v)} - start)
    goals = sorted(puzzle['goal'])
    model = cp_model.CpModel()
    x = {v: model.NewBoolVar(f'x_{i}') for i, v in enumerate(nonstart)}
    z = {}
    producers = {v: [] for v in nonstart}
    for ei, (op, a, b, v) in enumerate(sorted(edges)):
        ze = model.NewBoolVar(f'z_{ei}')
        z[(op, a, b, v)] = ze
        producers[v].append(ze)
        for u in (a, b):
            if u in start:
                continue
            model.Add(x[u] >= ze)
    for t in goals:
        if t not in start:
            model.Add(x[t] == 1)
    for v in nonstart:
        model.Add(sum(producers[v]) == x[v])
    p = {v: model.NewIntVar(0, len(nonstart), f'p_{i}') for i, v in enumerate(nonstart)}
    for (op, a, b, v), ze in z.items():
        if a not in start:
            model.Add(p[v] >= p[a] + 1).OnlyEnforceIf(ze)
        if b not in start:
            model.Add(p[v] >= p[b] + 1).OnlyEnforceIf(ze)
    for g in blocked_graphs:
        sel = []
        for v, (op, a, b) in g.items():
            key = (op, a, b, v) if op not in '+*' else (op, *sorted((a, b)), v)
            if key in z:
                sel.append(z[key])
        if sel:
            model.Add(sum(sel) <= len(sel) - 1)
    model.Add(sum(x.values()) <= L - 1)
    model.Minimize(sum(x.values()))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = limit_s
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = seed
    solver.parameters.cp_model_probing_level = 0
    st = solver.Solve(model)
    status = solver.StatusName(st)
    if status not in ('OPTIMAL', 'FEASIBLE'):
        return {'status': status, 'wall_s': round(solver.WallTime(), 3)}, None
    chosen = [e for e, ze in z.items() if solver.Value(ze)]
    graph = {v: (op, a, b) for op, a, b, v in chosen}
    return {'status': status, 'wall_s': round(solver.WallTime(), 3),
            'objective': solver.ObjectiveValue(), 'selected': len(graph)}, graph


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['regress', 'pilot'], default='regress')
    ap.add_argument('--puzzle', default='scored_0993')
    ap.add_argument('--limit', type=float, default=30)
    ap.add_argument('--seed', type=int, default=6201)
    ap.add_argument('--out', default='')
    args = ap.parse_args()
    if args.mode == 'regress':
        # positive: start 2,3,5 targets 8,10 -> 2 steps
        p = {'start': [2, 3, 5], 'goal': {8, 10}, 'limit': 20}
        P = [['+', 1, 2, 3], ['*', 1, 2, 4], ['-', 4, 2, 5]]
        Q = [['*', 0, 0, 3], ['+', 3, 3, 4], ['+', 2, 2, 5]]
        for q in (P, Q):
            frontier.replay(p, q)
        es = list({recipe_edges(p, q)[1] for q in (P, Q)})
        res, graph = solve_with_blocking(p, es, 3, 5, 1, [])
        print('regress_pos', res, graph)
        if graph:
            prog = schedule(p, {}, graph, ())
            print('regress_pos_prog', prog, len(prog) if prog else None)
            if prog:
                frontier.replay(p, prog)
        # negative: cycle-only fake solution 5=7-2, 7=5+2 must be INFEASIBLE
        p2 = {'start': [2], 'goal': {5}, 'limit': 100}
        fake = [('+', 5, 2, 7), ('-', 7, 2, 5)]
        res2, graph2 = solve_with_blocking(p2, [frozenset(fake)], 2, 5, 1, [])
        print('regress_neg', res2, graph2)
        ok = res['status'] in ('OPTIMAL', 'FEASIBLE') and graph is not None and len(graph) == 2 and res2['status'] == 'INFEASIBLE'
        print('REGRESS_OK', ok)
        if args.out:
            Path(args.out).write_text(json.dumps({'pos': res, 'neg': res2, 'ok': ok}, indent=1), encoding='utf-8')
        return
    puz = frontier.load_puzzles(ROOT / 'data/puzzles.csv')
    base = frontier.read_bank(ROOT / 'submissions/local-verified-124146/candidate.csv', puz)
    pool = json.load(open(ROOT / 'data/wb_r61/pool.json', encoding='utf-8'))
    pid = args.puzzle
    p = puz[pid]
    L = len(base[pid])
    start = set(p['start'])
    programs = [base[pid]]
    for q in pool.get(pid, []):
        try:
            vals = frontier.replay(p, q)
        except ValueError:
            continue
        if L <= len(q) <= L + 2 and len(q) - (len(vals) - len(start)) == 0:
            if q not in programs:
                programs.append(q)
    # choose A alternative: donor providing most distinct edges from parent
    parent_es = recipe_edges(p, base[pid])[1]
    best_i, best_gain = 0, -1
    for i, q in enumerate(programs[1:], start=1):
        gain = len(recipe_edges(p, q)[1] - parent_es)
        if gain > best_gain:
            best_i, best_gain = i, gain
    A = [base[pid], programs[best_i]]
    B = programs
    out = {'puzzle': pid, 'L': L, 'parent_peak': frontier.peak_live(base[pid]),
           'n_qualifying': len(programs), 'a_donor_index': best_i,
           'groups': []}
    for label, grp in (('A', A), ('B', B)):
        t0 = time.process_time()
        edge_sets = []
        seen = set()
        for q in grp:
            es = recipe_edges(p, q)[1]
            if es not in seen:
                seen.add(es)
                edge_sets.append(es)
        pref = []
        seenp = set()
        for q in grp:
            o = tuple(order_of(p, q))
            if o not in seenp:
                seenp.add(o)
                pref.append(o)
        pref = pref[:4]
        remaining = args.limit
        logs = []
        sched_fail = 0
        excluded = 0
        best = None
        blocked = []
        while remaining > 0.2:
            res, graph = solve_with_blocking(p, edge_sets, L, remaining, args.seed, blocked)
            logs.append(res)
            elapsed = time.process_time() - t0
            remaining = args.limit - elapsed
            if graph is None:
                break
            prog, atts = compile_graph(p, graph, pref, args.seed)
            if prog is None:
                sched_fail += 1
                excluded += 1
                blocked.append(graph)
                continue
            if len(prog) < L:
                frontier.replay(p, prog)
                best = prog
            else:
                excluded += 1
            break
        cpu = time.process_time() - t0
        rec = {'label': label, 'n_programs': len(grp), 'edge_sets': len(edge_sets),
               'edges': len(set().union(*edge_sets)),
               'cpu_s': round(cpu, 3), 'logs': logs,
               'schedule_fail': sched_fail, 'excluded': excluded,
               'best_len': len(best) if best else None,
               'peak': frontier.peak_live(best) if best else None,
               'saved': (L - len(best)) if best else 0}
        out['groups'].append(rec)
        print(label, rec, flush=True)
        if best:
            if not args.out:
                args.out = str(ROOT / 'data/wb_r63')
            d = Path(args.out)
            d.mkdir(parents=True, exist_ok=True)
            frontier.write_bank(d / f'{pid}_{label}_best.csv', {pid: best})
    if args.out:
        d = Path(args.out)
        d.mkdir(parents=True, exist_ok=True)
        (d / f'{pid}_recombine.json').write_text(json.dumps(out, indent=1), encoding='utf-8')
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
