"""DSH own generator v2: exhaustive (2-remove, 1-add) helper swap around parent.

Parent P has H = V(P)-S-T helpers (|H| = L - |T|, values all unique).  A program
of length L-1 needs |X| <= L-1-|T| = |H|-1 helpers.  We test all swaps
H - {h1} (single deletion) and H - {h1,h2} + {u} for h1,h2 in H and new u from
the multi-donor value union U (top-K shortest public donors).  Closure is fast
worklist over triples(U).  Any cover is backtracked, scheduled and replayed.
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import deque
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(REPO / 'solvers' / 'dsh')); sys.path.insert(0, str(WORK))
import frontier, rewrite, implicit_hit as ih

POOL = Path(r'D:\space\codex\data\wb_r89\pool.json')
BASE = REPO / 'submissions' / 'local-verified-124106' / 'candidate.csv'


class Fast:
    def __init__(self, puzzle, U):
        self.S = set(puzzle['start']); self.T = set(puzzle['goal']); self.U = set(U)
        self.edges = sorted(set(rewrite.triples(self.U)))
        self.uses = {}
        for v, op, a, b in self.edges:
            self.uses.setdefault(a, []).append((v, op, b))
            if b != a:
                self.uses.setdefault(b, []).append((v, op, a))

    def closure(self, allowed, witness=False):
        reach = set(self.S); parent = {}; q = deque(self.S)
        while q:
            a = q.popleft()
            for v, op, b in self.uses.get(a, ()):
                if v not in reach and v in allowed and b in reach:
                    reach.add(v)
                    if witness: parent[v] = (op, a, b)
                    q.append(v)
        return reach, parent


def schedule(puzzle, P, graph, pref, seed):
    return ih.build_program(puzzle, P, graph, pref, seed) if False else ih.build_program(puzzle, graph, pref, seed=seed)


def run(pid, K, budget_s=120.0, seed=1, out_dir=None, verbose=False):
    t0 = time.process_time(); t00 = time.time()
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv'); p = pz[pid]
    bank = frontier.read_bank(BASE, pz); P = bank[pid]
    pool = json.loads(POOL.read_text(encoding='utf-8')); progs = pool[pid]
    order = sorted(range(len(progs)), key=lambda i: (len(progs[i]), i))
    donors = [progs[i] for i in order[:K]]
    U = set(p['start']) | set(p['goal'])
    for q in donors: U |= frontier.replay(p, q)
    dom = Fast(p, U)
    H = set(frontier.replay(p, P)) - dom.S - dom.T
    pref = ih.order_from_program(p, P)
    for q in donors:
        for v in ih.order_from_program(p, q):
            if v not in pref: pref.append(v)
    extra = sorted(dom.U - dom.S - dom.T - H)
    stats = {'id': pid, 'L': len(P), 'K': K, 'U': len(dom.U), 'H': len(H), 'extra': len(extra), 'edges': len(dom.edges), 'seed': seed}
    if verbose: print(pid, stats, flush=True)
    # sanity: full H covers T, and closure is from S
    rH, _ = dom.closure(dom.S | dom.T | set(H))
    assert dom.T <= rH, 'parent helpers do not cover targets?'
    single_hits = 0; pair_hits = 0; tested = 0
    for h in list(H):
        if time.process_time() - t0 > budget_s: break
        base = H - {h}
        r, _ = dom.closure(dom.S | dom.T | base)
        if dom.T <= r:
            single_hits += 1
            X = base
        else:
            found = None
            for u in extra:
                tested += 1
                if time.process_time() - t0 > budget_s:
                    break
                A = base | {u}
                r1, _ = dom.closure(dom.S | dom.T | A)
                if not (dom.T <= r1):
                    continue
                # can one more H helper be dropped?
                for h2 in base:
                    r2, _ = dom.closure(dom.S | dom.T | (A - {h2}))
                    if dom.T <= r2:
                        found = A - {h2}; break
                if found is not None: break
            if found is None: continue
            X = found; pair_hits += 1
        # schedule candidate
        r, parent = dom.closure(dom.S | dom.T | X, witness=True)
        assert dom.T <= r
        graph = ih.backward_graph(dom.S, dom.T, parent)
        trial, how = ih.build_program(p, graph, pref, seed=seed)
        if trial is not None and len(trial) < len(P):
            try:
                frontier.replay(p, trial)
                stats.update(status='win', win_len=len(trial), how=how, tested=tested,
                             single_hits=single_hits, pair_hits=pair_hits,
                             peak=frontier.peak_live(trial), cpu_s=round(time.process_time() - t0, 2))
                if out_dir:
                    od = Path(out_dir); od.mkdir(parents=True, exist_ok=True)
                    (od / f'{pid}_swap_K{K}.json').write_text(json.dumps(stats, indent=1), encoding='utf-8')
                    (od / f'{pid}_swap_K{K}.program.json').write_text(json.dumps(trial, separators=(',', ':')), encoding='utf-8')
                return stats, trial
            except Exception:
                pass
    stats.update(status='no_win_timeout' if time.process_time() - t0 > budget_s else 'no_win_done',
                 tested=tested, single_hits=single_hits, pair_hits=pair_hits,
                 cpu_s=round(time.process_time() - t0, 2), wall_s=round(time.time() - t00, 2))
    if out_dir:
        od = Path(out_dir); od.mkdir(parents=True, exist_ok=True)
        (od / f'{pid}_swap_K{K}.json').write_text(json.dumps(stats, indent=1), encoding='utf-8')
    return stats, None


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--id', required=True); ap.add_argument('--k', type=int, default=20); ap.add_argument('--budget', type=float, default=120); ap.add_argument('--seed', type=int, default=1); ap.add_argument('--out', default=r'D:\space\codex\data\dsh_own_swap'); ap.add_argument('--verbose', action='store_true')
    a = ap.parse_args(); st, prog = run(a.id, a.k, a.budget, a.seed, a.out, a.verbose); print(json.dumps(st, ensure_ascii=False))
