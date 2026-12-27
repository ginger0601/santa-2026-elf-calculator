"""Exact minimum value-set cover audit on <=24 puzzles using scipy.optimize.milp (R119).

Pool: pool.json (24 programs/puzzle) + current 123,605 candidate; union recipes.
MILP: binary x_v (use non-start value), y_r (use recipe r producing v); goals x=1;
sum_{r->v} y_r = x_v; y_r <= x_operand; rank variables prevent cycles. Objective
min sum x_v = exact minimum value-set cover (optimality proven by HiGHS milp status 0).
If exact min < current length, build graph from chosen recipes, schedule_graph (48 reg
allocation), replay+peak check; only a feasible scheduled program counts as candidate.
Total CPU <=90s; no expansion beyond 24.
"""
from __future__ import annotations
import json, random, sys, time
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier
from solvers.workbuddy.rotate_goal import schedule_graph

POOL = Path(r'D:\space\codex\data\wb_r122\datasets\ghazarosbarseghyan91__santa-2026-program-pool\pool.json')
BASE = REPO / 'submissions' / 'local-verified-123605' / 'candidate.csv'
CUR_TOTAL = 123605
SEED = 20261228
SAMPLE = 24
CPU_CAP = 90.0


def program_recipes(p, prog, rec):
    ns = len(p['start']); regv = list(p['start']) + [None] * (48 - ns)
    for op, a, b, d in prog:
        x, y = regv[a], regv[b]
        v = {'+': x + y, '-': x - y, '*': x * y, '/': x // y if y else -1}[op]
        if v > 0:
            rec[v].add((op, x, y))
        regv[d] = v


def solve_puzzle(p, cur_prog, recipes, time_limit):
    start = set(p['start']); goals = set(p['goal'])
    # forward reachable closure from starts
    reach = set(start); changed = True
    while changed:
        changed = False
        for v, rs in recipes.items():
            if v in reach or v <= 0: continue
            for op, a, b in rs:
                if a in reach and b in reach:
                    reach.add(v); changed = True; break
    if not goals <= reach:
        return {'status': 'goals_unreachable'}
    back = set(goals)
    changed = True
    while changed:
        changed = False
        for v in list(back):
            if v in start: continue
            for op, a, b in recipes.get(v, ()):
                for q in (a, b):
                    if q not in start and q not in back:
                        back.add(q); changed = True
    use = reach & back
    vals = sorted((use - start))
    idx = {v: i for i, v in enumerate(vals)}
    N = len(vals)
    # recipes for reachable values, operands also reachable
    rlist = []
    for v in vals:
        for (op, a, b) in sorted(recipes.get(v, ())):
            if a in use and b in use or (a in use and b in start) or (a in start and b in use) or (a in start and b in start):
                rlist.append((v, op, a, b))
    Nr = len(rlist)
    # vars x[N], y[Nr], rank[N]
    nv = N + Nr + N
    c = np.zeros(nv); c[:N] = 1.0
    integrality = np.zeros(nv); integrality[:N + Nr] = 1
    lb = np.zeros(nv); ub = np.full(nv, 1.0); ub[N + Nr:] = max(1, N)
    rows = []; cols = []; datas = []; lo = []; hi = []
    def add(row, col, val): rows.append(row); cols.append(col); datas.append(val)
    def cons(entries, l, u):
        r = len(lo)
        for col, val in entries: add(r, col, val)
        lo.append(l); hi.append(u)
    # goals x=1
    for g in goals:
        if g in idx: cons([(idx[g], 1.0)], 1.0, 1.0)
    # sum y_{r->v} - x_v = 0
    out_r = defaultdict(list)
    for ri, (v, op, a, b) in enumerate(rlist): out_r[v].append(ri)
    for v in vals:
        entries = [(idx[v], -1.0)] + [(N + ri, 1.0) for ri in out_r[v]]
        cons(entries, 0.0, 0.0)
    M = N + 2
    # y_r <= x_a / x_b ; rank constraints
    for ri, (v, op, a, b) in enumerate(rlist):
        y = N + ri; rv = N + Nr + idx[v]
        if a in idx: cons([(y, 1.0), (idx[a], -1.0)], -np.inf, 0.0)
        if b in idx: cons([(y, 1.0), (idx[b], -1.0)], -np.inf, 0.0)
        if a in idx:
            ra = N + Nr + idx[a]
            cons([(rv, 1.0), (ra, -1.0), (y, -M)], 1.0 - M, np.inf)
        else:
            cons([(rv, 1.0), (y, -M)], 1.0 - M, np.inf)
        if b in idx:
            rb = N + Nr + idx[b]
            cons([(rv, 1.0), (rb, -1.0), (y, -M)], 1.0 - M, np.inf)
        else:
            cons([(rv, 1.0), (y, -M)], 1.0 - M, np.inf)
    A = coo_matrix((datas, (rows, cols)), shape=(len(lo), nv)).tocsr()
    res = milp(c, integrality=integrality, bounds=Bounds(lb, ub),
               constraints=LinearConstraint(A, np.array(lo), np.array(hi)),
               options={'time_limit': time_limit, 'mip_rel_gap': 0.0, 'disp': False})
    out = {'status': int(res.status), 'message': str(res.message), 'N': N, 'Nr': Nr,
           'obj': None if res.x is None else round(float(res.fun), 4),
           'bound': None if getattr(res, 'mip_dual_bound', None) is None else round(float(res.mip_dual_bound), 4),
           'cur_len': len(cur_prog)}
    if res.x is not None:
        xs = res.x[:N]; ys = res.x[N:N + Nr]
        selected = [vals[i] for i in range(N) if xs[i] > 0.5]
        graph = {}
        for ri, (v, op, a, b) in enumerate(rlist):
            if ys[ri] > 0.5 and v in selected:
                graph[v] = (op, a, b)
        out['selected_count'] = len(selected)
        out['graph_ok'] = goals <= set(graph) or goals <= start
        # feasibility: schedule within 48 registers and verify
        prog = None
        if out['graph_ok']:
            try: prog = schedule_graph(p, graph, preferred=(), limit_regs=48)
            except Exception as e: prog = None; out['schedule_error'] = repr(e)[:200]
        if prog is not None:
            try:
                vals_out = set(frontier.replay(p, prog))
                ok = goals <= vals_out
                pk = frontier.peak_live(prog)
                out.update({'scheduled_len': len(prog), 'peak_live': pk, 'verify_ok': bool(ok),
                            'feasible_shorter': bool(ok and pk <= 48 and len(prog) < len(cur_prog)),
                            'program': prog})
            except Exception as e:
                out['verify_error'] = repr(e)[:200]
    return out


def main():
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(BASE, pz)
    pool = json.load(open(POOL, encoding='utf-8'))
    t0 = time.process_time()
    pids = [q for _, q in sorted((len(bank[q]), q) for q in pz) if len(bank[q]) >= 20][:SAMPLE]
    rng = random.Random(SEED)
    rows = []; total_min = 0; total_cur = 0; completed = 0; feasible = []
    for pid in pids:
        remaining = CPU_CAP - (time.process_time() - t0)
        if remaining <= 1.0:
            rows.append({'id': pid, 'status': 'cpu_deadline'}); break
        p = pz[pid]; cur = bank[pid]; rec = defaultdict(set)
        for pr in pool.get(pid, []):
            try: program_recipes(p, pr, rec)
            except Exception: pass
        program_recipes(p, cur, rec)
        tl = min(4.0, max(0.5, remaining - 0.5))
        r = solve_puzzle(p, cur, rec, tl)
        r['id'] = pid; r['cur_len'] = len(cur)
        if isinstance(r.get('obj'), (int, float)):
            completed += 1; total_min += int(round(r['obj'])); total_cur += len(cur)
            if r.get('feasible_shorter'): feasible.append(pid)
        rows.append(r)
    out = {'base_total': CUR_TOTAL, 'seed': SEED, 'sample_n': SAMPLE, 'pids': pids,
           'completed': completed, 'total_min': total_min, 'total_cur_completed': total_cur,
           'feasible_shorter': feasible, 'total_cpu_s': round(time.process_time() - t0, 2),
           'cpu_cap': CPU_CAP, 'rows': rows}
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('EXACT', json.dumps({k: out[k] for k in ('completed', 'total_min', 'total_cur_completed', 'feasible_shorter', 'total_cpu_s')}), flush=True)
    for r in rows:
        print(r['id'], 'cur', r.get('cur_len'), 'min', r.get('obj'), 'status', r.get('status'), 'sched', r.get('scheduled_len'), 'peak', r.get('peak_live'), 'feasible_shorter', r.get('feasible_shorter'), flush=True)


if __name__ == '__main__':
    main()
