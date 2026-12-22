"""Run own_swap (2-remove/1-add helper swap around parent) on the fixed 24.

Canonical 24 list = R72 selection_r72.json summary.puzzles (longest8 + band8 + gap8).
8 subprocesses at a time; each 60 CPU s budget; K=20 donor union.
"""
import json, subprocess, sys, time
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-dsh-work')
OUT = Path(r'D:\space\codex\data\dsh_own_swap24')
UID = Path(r'D:\space\codex\data\wb_rough_r72\selection_r72.json')
PY = r'C:\Users\lenovo\AppData\Local\Programs\Python\Python313\python.exe'
SCRIPT = WORK / 'own_swap.py'
BUDGET = 60.0


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ids = json.loads(UID.read_text(encoding='utf-8'))['summary']['puzzles']
    procs = []
    for i, pid in enumerate(ids):
        log = OUT / f'{pid}.log'
        f = open(log, 'w', encoding='utf-8')
        cmd = [PY, str(SCRIPT), '--id', pid, '--k', '20', '--budget', str(BUDGET),
               '--seed', str(992100 + i), '--out', str(OUT)]
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=str(REPO))
        procs.append((pid, p, f, time.time()))
        # keep at most 8 running
        if len(procs) >= 8:
            pid0, p0, f0, t0 = procs.pop(0)
            p0.wait(); f0.close()
            print('done', pid0, 'wall', round(time.time() - t0, 1), flush=True)
    for pid, p, f, t0 in procs:
        p.wait(); f.close()
        print('done', pid, 'wall', round(time.time() - t0, 1), flush=True)

    wins = {}
    stats = []
    for pid in ids:
        p = OUT / f'{pid}_swap_K20.json'
        if p.exists():
            d = json.loads(p.read_text(encoding='utf-8'))
            stats.append(d)
            if d.get('status') == 'win':
                wins[pid] = d
    summary = {'ids': ids, 'budget': BUDGET, 'k': 20,
               'wins': {k: {'old': v['L'], 'new': v['win_len'], 'peak': v.get('peak')} for k, v in wins.items()},
               'stats': stats}
    (OUT / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
    print('DONE n', len(stats), 'wins', summary['wins'], flush=True)


if __name__ == '__main__':
    main()
