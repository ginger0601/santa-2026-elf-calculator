"""Recipe-graph value-set cover audit: prune current value set under pool recipe union (R118).

Pool: ghazarosbarseghyan91/santa-2026-program-pool/pool.json (24 programs/puzzle)
+ current 123,651 candidate.  Start from the current program's non-start value set (a
feasible cover), and iteratively try removing each non-goal value v; keep removal if
all goals remain derivable from starts under the union recipes using the remaining
values (closure check).  virtual best = size of remaining value set.  If no value is
removable across all 1000 puzzles, virtual best == current total -> no optimistic gain
-> stop line, no pilot.  This is a pruning-based feasible-cover audit, not an exact
minimum proof and no external solver.
"""
import json, time
from collections import defaultdict
from pathlib import Path
import sys

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
sys.path.insert(0, str(REPO))
import frontier

POOL = Path(r'D:\space\codex\data\wb_r122\datasets\ghazarosbarseghyan91__santa-2026-program-pool\pool.json')
BASE = REPO / 'submissions' / 'local-verified-123651' / 'candidate.csv'


def program_recipes(p, prog, rec):
    ns = len(p['start']); regv = list(p['start']) + [None] * (48 - ns)
    for op, a, b, d in prog:
        x, y = regv[a], regv[b]
        v = {'+': x + y, '-': x - y, '*': x * y, '/': x // y if y else -1}[op]
        rec[v].add((op, x, y)); regv[d] = v


def sim_values(p, prog):
    ns = len(p['start']); regv = list(p['start']) + [None] * (48 - ns); vals = set(p['start'])
    for op, a, b, d in prog:
        x, y = regv[a], regv[b]
        v = {'+': x + y, '-': x - y, '*': x * y, '/': x // y}[op]
        regv[d] = v; vals.add(v)
    return vals


def main():
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(BASE, pz)
    pool = json.load(open(POOL, encoding='utf-8'))
    t0 = time.time(); checked = 0; total_removed = 0; rows = []
    for pid in sorted(pz):
        p = pz[pid]; prog = bank[pid]; starts = set(p['start']); goals = set(p['goal'])
        sel = sim_values(p, prog) - starts; rec = defaultdict(set)
        for pr in pool.get(pid, []):
            try: program_recipes(p, pr, rec)
            except Exception: pass
        program_recipes(p, prog, rec)
        allowed_all = starts | sel
        recS = {u: [(a, b) for op, a, b in rec.get(u, ()) if a in allowed_all and b in allowed_all] for u in sel}
        removed = 0
        order = sorted(sel - goals, key=lambda u: -len(recS.get(u, ())))
        for v in order:
            if v not in sel: continue
            ready = set(starts); unresolved = set(sel - {v})
            changed = True
            while changed:
                changed = False
                for u in list(unresolved):
                    for a, b in recS.get(u, ()):
                        if a in ready and b in ready and a != v and b != v:
                            ready.add(u); unresolved.discard(u); changed = True; break
            if goals <= ready:
                sel.discard(v); removed += 1
        checked += 1; total_removed += removed
        if removed: rows.append({'id': pid, 'removed': removed, 'new_len': len(sel)})
    out = {'base_total': 123651, 'pool': str(POOL), 'checked_puzzles': checked,
           'removable_values': total_removed, 'virtual_best_sum': 123651 - total_removed,
           'gain': total_removed, 'cpu_s': round(time.time() - t0, 2), 'rows': rows}
    Path(r'D:\space\codex\data\dsh_r115\prune_audit.json').write_text(json.dumps(out, indent=1), encoding='utf-8')
    print(json.dumps({k: out[k] for k in ('checked_puzzles', 'removable_values', 'virtual_best_sum', 'gain', 'cpu_s')}))


if __name__ == '__main__':
    main()
