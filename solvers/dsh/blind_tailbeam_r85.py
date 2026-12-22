"""Historical blind-test calibration: run wide tailbeam on the R44 base (124166)
for the 36 puzzles that later improved (public merges) through R83.

Parent is frozen at submissions/local-verified-124166/candidate.csv; later
short programs are NOT read.  Target positions are only counted after the run.
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(r'D:\space\codex')
REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(REPO))
import frontier  # noqa: E402
from tailbeam_r85 import prefix_state, shortest_tail  # noqa: E402

OUT = ROOT / 'data' / 'dsh_r85' / 'blind_tailbeam'
OUT.mkdir(parents=True, exist_ok=True)
BASE = REPO / 'submissions' / 'local-verified-124166' / 'candidate.csv'
BEAM, DEPTH, MAX_TAIL, PER_TRIAL = 256, 6, 8, 8.0
IDS = ['scored_0257','scored_0660','scored_0860','scored_0224','scored_0040','scored_0839','scored_0900','scored_0408','scored_0708','scored_0299','scored_0764','scored_0293','scored_0098','scored_0504','scored_0829','scored_0483','scored_0150','scored_0502','scored_0291','scored_0861','scored_0885','scored_0468','scored_0415','scored_0154','scored_0878','scored_0608','scored_0353','scored_0384','scored_0274','scored_0940','scored_0081','scored_0451','scored_0176','scored_0973','scored_0989','scored_0898']


def main():
    puz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(BASE, puz)
    wins = {}
    trials = 0
    t0 = time.time()
    detail = []
    for pid in IDS:
        prog = bank[pid]; p = puz[pid]; n = len(prog)
        for k in range(2, min(MAX_TAIL, n - 1) + 1):
            a = n - k
            regs, vals = prefix_state(p, prog[:a])
            remaining = len(p['goal'] - vals)
            if remaining == 0:
                cand = list(prog[:a])
            else:
                if remaining > k - 1 or k - 1 > DEPTH:
                    continue
                trials += 1
                tail = shortest_tail(p, regs, vals, k - 1, BEAM, deadline=time.perf_counter() + PER_TRIAL)
                if tail is None:
                    continue
                cand = [list(x) for x in prog[:a]] + [list(x) for x in tail]
            try:
                frontier.replay(p, cand)
            except Exception:
                continue
            if len(cand) < n:
                wins[pid] = cand
                print('WIN', pid, n, '->', len(cand), 'tail k', k, flush=True)
                break
        print('done', pid, 'trials', trials, 'elapsed', round(time.time() - t0, 1), flush=True)
    (OUT / 'summary.json').write_text(json.dumps({'base': str(BASE), 'beam': BEAM, 'depth': DEPTH,
        'trials': trials, 'wins': {k: {'old': len(bank[k]), 'new': len(v)} for k, v in wins.items()},
        'elapsed': round(time.time() - t0, 1)}, indent=1), encoding='utf-8')
    if wins:
        (OUT / 'wins.json').write_text(json.dumps(wins), encoding='utf-8')
    print('DONE', {'trials': trials, 'wins': {k: (len(bank[k]), len(v)) for k, v in wins.items()}}, flush=True)


if __name__ == '__main__':
    main()
