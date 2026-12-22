"""R84 follow-up generator batch: long-budget gc on mid-length 120-179 high-gap puzzles.

After triwalk long returned 0 wins, switch method (0-win rule): gc.exe anneal
with 600 s per puzzle, 24 parallel, base 124117, seeds 841000+.
This follows Codex's R44-R83 retrospective recommendation to prioritise the
120-179 length band (which produced 39 of the 49 public-merge steps).
"""
import csv
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(r'D:\space\codex')
REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
OUT = ROOT / 'data' / 'dsh_r84' / 'gc_midlong'
BASE = REPO / 'submissions' / 'local-verified-124117' / 'candidate.csv'
ENGINE = ROOT / 'data' / 'engines' / 'gc.exe'
CFG = ROOT / 'data' / 'engines' / 'fleongg' / 'engine' / 'anneal.cfg'
PUZZLES = ROOT / 'data' / 'puzzles.csv'
SECS = 600
THREADS = 24
sys.path.insert(0, str(REPO))
import frontier  # noqa: E402

puz = frontier.load_puzzles(PUZZLES)
bank = frontier.read_bank(BASE, puz)
h = json.load(open(ROOT / 'data' / 'hints_merged_wb124117.json', encoding='utf-8'))
rows = sorted([(h['gap'].get(pid, 0), len(bank[pid]), pid) for pid in bank
               if 120 <= len(bank[pid]) <= 179], key=lambda x: (-x[0], -x[1]))
ids = [r[2] for r in rows[:24]]
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'targets.json').write_text(json.dumps({'ids': ids, 'gaps': {r[2]: r[0] for r in rows[:24]}}, indent=1), encoding='utf-8')

jobs = OUT / 'jobs.txt'
with jobs.open('w', encoding='utf-8') as f:
    for i, pid in enumerate(ids):
        prog = bank[pid]
        seed = 841000 + i
        print('J', pid, SECS, seed, len(prog), file=f)
        for ins in prog:
            print(*ins, file=f)

results = OUT / 'results.txt'
log = OUT / 'run.log'
cmd = [str(ENGINE), '--puzzles', str(PUZZLES), '--best', str(BASE), '--jobs', str(jobs),
       '--threads', str(THREADS), '--secs', str(SECS), '--cyc', str(SECS), '--rb', '0.5',
       '--cfg', str(CFG), '--repair', '6', '--out', str(results)]
print('running', len(ids), 'jobs', SECS, 's threads', THREADS, flush=True)
t0 = time.time()
with log.open('w', encoding='utf-8') as lf:
    subprocess.run(cmd, stdout=lf, stderr=subprocess.STDOUT, check=False)
wall = round(time.time() - t0, 1)

got = {}
lines = results.read_text(encoding='utf-8').splitlines() if results.exists() else []
i = 0
while i < len(lines):
    parts = lines[i].split()
    if not parts:
        i += 1
        continue
    if parts[0] == 'V' and len(parts) >= 3:
        got[parts[1]] = ('value_set', None, len(parts))
        i += 1
    elif parts[0] == 'R' and len(parts) >= 4:
        pid, n = parts[1], int(parts[3])
        prog = []
        ok = True
        for t in range(1, n + 1):
            if i + t >= len(lines):
                ok = False; break
            try:
                op, a, b, d = lines[i + t].split()
                prog.append([op, int(a), int(b), int(d)])
            except Exception:
                ok = False; break
        got[pid] = ('program', prog if ok else None, n)
        i += n + 1
    else:
        i += 1

stats = {'R': 0, 'V': 0, 'TIE': 0, 'LONGER': 0, 'invalid': 0, 'missing': 0, 'gain': 0}
wins = {}
ledger = []
for pid in ids:
    L = len(bank[pid])
    if pid not in got:
        stats['missing'] += 1
        ledger.append({'id': pid, 'L': L, 'status': 'MISSING'})
        continue
    kind, prog, n = got[pid]
    if kind == 'value_set':
        stats['V'] += 1
        ledger.append({'id': pid, 'L': L, 'status': 'VSET'})
        continue
    if prog is None:
        stats['invalid'] += 1
        ledger.append({'id': pid, 'L': L, 'status': 'PARSE_FAIL'})
        continue
    try:
        frontier.replay(puz[pid], prog)
    except Exception as exc:
        stats['invalid'] += 1
        ledger.append({'id': pid, 'L': L, 'status': 'INVALID', 'len': len(prog)})
        continue
    stats['R'] += 1
    if len(prog) < L:
        stats['gain'] += L - len(prog)
        wins[pid] = prog
        ledger.append({'id': pid, 'L': L, 'new': len(prog), 'status': 'WIN'})
    elif len(prog) == L:
        stats['TIE'] += 1
        ledger.append({'id': pid, 'L': L, 'new': len(prog), 'status': 'TIE'})
    else:
        stats['LONGER'] += 1
        ledger.append({'id': pid, 'L': L, 'new': len(prog), 'status': 'LONGER'})

summary = {'base': str(BASE), 'ids': ids, 'secs': SECS, 'threads': THREADS, 'wall_s': wall,
           'stats': stats, 'wins': {k: {'old': len(bank[k]), 'new': len(v)} for k, v in wins.items()},
           'ledger': ledger}
(OUT / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
if wins:
    with (OUT / 'patch.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['id', 'program'])
        for pid in sorted(wins):
            w.writerow([pid, json.dumps(wins[pid], separators=(',', ':'))])
print('DONE', stats, 'wins', summary['wins'], 'wall', wall, flush=True)
