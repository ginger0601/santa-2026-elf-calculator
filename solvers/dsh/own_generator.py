"""DSH own generator: multi-donor value-set recombination by implicit hitting sets.

For a puzzle, build U = S | T | union of value sets of the K shortest public
donors (and optionally single-rescue helpers of the current parent).  Search
for X subset U-S-T with |X| <= L-1-|T| such that closure from S in S|T|X covers
T.  Master: CP-SAT cardinality + single-deletion fixed items + greedy hitting
cuts from failed closures (CEGAR); when closure covers T, backtrack first
derivations, remove dead values, schedule (P order, then repack 12/64), replay.
Any program strictly shorter than the parent is a WIN.

CLI: python own_generator.py --id scored_0993 --k 10 --budget 60 --seed 991001
"""
from __future__ import annotations
import argparse
import json
import random
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-dsh-work')
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / 'solvers' / 'dsh'))
sys.path.insert(0, str(WORK))
import frontier  # noqa: E402
import rewrite  # noqa: E402
import implicit_hit as ih  # noqa: E402

POOL = Path(r'D:\space\codex\data\wb_r89\pool.json')
BASE = REPO / 'submissions' / 'local-verified-124106' / 'candidate.csv'


class UDomain:
    def __init__(self, puzzle, parent, U, extra_pref=()):
        self.puzzle = puzzle
        self.S = set(puzzle['start'])
        self.T = set(puzzle['goal'])
        self.U = set(U)
        self.P = parent
        self.L = len(parent)
        self.cands = sorted(self.U - self.S - self.T)
        self.budget = self.L - 1 - len(self.T)
        edges = set()
        for v, op, a, b in rewrite.triples(self.U):
            edges.add((v, op, a, b))
        self.edges = sorted(edges)
        self.tris = [(v, a, b) for v, op, a, b in self.edges]
        self.uses = {}
        for v, op, a, b in self.edges:
            self.uses.setdefault(a, []).append((v, b))
            if b != a:
                self.uses.setdefault(b, []).append((v, a))
        # per-operand adjacency with op, for fast worklist closure + witness
        self.uses_op = {}
        for v, op, a, b in self.edges:
            self.uses_op.setdefault(a, []).append((v, op, b))
            if b != a:
                self.uses_op.setdefault(b, []).append((v, op, a))
        self.pref = ih.order_from_program(puzzle, parent)
        for q in extra_pref:
            for v in ih.order_from_program(puzzle, q):
                if v not in self.pref:
                    self.pref.append(v)

    def closure(self, allowed, witness=False):
        from collections import deque
        reach = set(self.S)
        parent = {}
        q = deque(self.S)
        while q:
            a = q.popleft()
            for v, op, b in self.uses_op.get(a, ()):
                if v not in reach and v in allowed and b in reach:
                    reach.add(v)
                    if witness:
                        parent[v] = (op, a, b)
                    q.append(v)
        return reach, parent


def solve(puzzle_id, K, budget_s, seed, out_dir=None, add_singles=False, verbose=False):
    t0 = time.process_time()
    wall0 = time.time()
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    p = pz[puzzle_id]
    bank = frontier.read_bank(BASE, pz)
    P = bank[puzzle_id]
    pool = json.loads(POOL.read_text(encoding='utf-8'))
    progs = pool[puzzle_id]
    # K shortest by length (ties keep pool index order)
    order = sorted(range(len(progs)), key=lambda i: (len(progs[i]), i))
    donors = [progs[i] for i in order[:K]]
    U = set(p['start']) | set(p['goal'])
    for q in donors:
        U |= frontier.replay(p, q)
    if add_singles:
        # single-value rescue helpers of P (within P's own helpers)
        pv = frontier.replay(p, P)
        U |= set(ih.single_candidates(pv, set(p['start']), set(p['goal']), int(p['limit'])))
    dom = UDomain(p, P, U, extra_pref=donors)
    stats = {'id': puzzle_id, 'L': len(P), 'K': K, 'U': len(dom.U), 'cands': len(dom.cands),
             'edges': len(dom.edges), 'budget': dom.budget, 'seed': seed, 'budget_s': budget_s,
             'phase': 'init', 'wins': 0, 'iterations': 0, 'cuts': 0, 'fixed': 0, 'schedule_fail': 0}
    if verbose:
        print(puzzle_id, 'K', K, 'U', len(dom.U), 'cands', len(dom.cands), 'edges', len(dom.edges),
              'budget', dom.budget, 'donors_lens', [len(q) for q in donors], flush=True)

    # initial single-deletion mandatory items over U
    fixed = set()
    for h in dom.cands:
        r, _ = dom.closure(dom.U - {h})
        if not dom.T <= r:
            fixed.add(h)
    stats['fixed'] = len(fixed)
    if verbose:
        print(puzzle_id, 'fixed', len(fixed), 'prep_s', round(time.process_time() - t0, 2), flush=True)

    model = cp_model.CpModel()
    xs = [model.NewBoolVar(f'x{i}') for i in range(len(dom.cands))]
    idx = {v: i for i, v in enumerate(dom.cands)}
    model.Add(sum(xs) <= dom.budget)
    for h in fixed:
        model.Add(xs[idx[h]] == 1)
    # optional initial cuts from parent's own helper deletions? skip: CEGAR handles.
    cuts = set()
    best = None
    how = None
    status = 'init'
    while True:
        rem = budget_s - (time.process_time() - t0)
        if rem < 0.8:
            status = 'timeout'
            break
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = max(0.3, min(rem - 0.3, 30.0))
        solver.parameters.num_search_workers = 1
        solver.parameters.random_seed = seed & 0x7FFFFFFF
        st = solver.Solve(model)
        stats['iterations'] += 1
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            sel = [i for i in range(len(xs)) if solver.Value(xs[i])]
            X = {dom.cands[i] for i in sel}
            allowed = dom.S | dom.T | X
            r, parent = dom.closure(allowed, witness=True)
            if dom.T <= r:
                graph = ih.backward_graph(dom.S, dom.T, parent)
                trial, how = ih.build_program(p, graph, dom.pref, seed=seed)
                if trial is not None and len(trial) < len(P):
                    best = trial
                    status = 'win'
                    stats['how'] = how
                    break
                stats['schedule_fail'] += 1
                model.Add(sum(xs[i] for i in sel) <= len(sel) - 1)
                if stats['schedule_fail'] > 20:
                    status = 'schedule_exhausted'
                    break
                continue
            missing = sorted(dom.T - r)
            added = 0
            for t in missing:
                C = ih.greedy_cut(dom, allowed, t)
                if not C:
                    continue
                if len(C) == 1:
                    h = next(iter(C))
                    if h not in fixed:
                        fixed.add(h)
                        model.Add(xs[idx[h]] == 1)
                        added += 1
                else:
                    key = frozenset(C)
                    if key not in cuts and not (C & fixed):
                        cuts.add(key)
                        model.Add(sum(xs[idx[h]] for h in C) >= 1)
                        added += 1
            stats['cuts'] += added
            if added == 0:
                status = 'no_new_cut'
                break
            continue
        if st == cp_model.INFEASIBLE:
            status = 'infeasible'
            break
        status = 'unknown'
        break
    stats['status'] = status
    stats['cpu_s'] = round(time.process_time() - t0, 3)
    stats['wall_s'] = round(time.time() - wall0, 3)
    stats['final_U'] = len(dom.U)
    stats['win_len'] = len(best) if best else None
    stats['replay_ok'] = None
    if best is not None:
        try:
            frontier.replay(p, best)
            stats['replay_ok'] = True
            stats['peak'] = frontier.peak_live(best)
        except Exception:
            stats['replay_ok'] = False
    if out_dir:
        od = Path(out_dir); od.mkdir(parents=True, exist_ok=True)
        (od / f'{puzzle_id}_K{K}.json').write_text(json.dumps(stats, indent=1), encoding='utf-8')
        if best is not None:
            (od / f'{puzzle_id}_K{K}.program.json').write_text(json.dumps(best, separators=(',', ':')), encoding='utf-8')
    return stats, best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--id', required=True)
    ap.add_argument('--k', type=int, default=10)
    ap.add_argument('--budget', type=float, default=60.0)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--out', default=str(Path(r'D:\space\codex\data\dsh_own')))
    ap.add_argument('--singles', action='store_true')
    ap.add_argument('--verbose', action='store_true')
    a = ap.parse_args()
    st, prog = solve(a.id, a.k, a.budget, a.seed, out_dir=a.out, add_singles=a.singles, verbose=a.verbose)
    print(json.dumps({k: v for k, v in st.items() if k != 'wins'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
