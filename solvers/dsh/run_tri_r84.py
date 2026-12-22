"""R84 generator batch: long-budget triwalk (tw.exe) on top-merged-gap puzzles.

Base local-verified 124117. 25 single-thread triwalk jobs in parallel, 300 s
each, new seeds 840100+, T=0.24, cap=2, rb=0.6, deep=0.3, reset=60, cycles=2.
Every R/V program that replays valid is recorded; stricter shorter programs
are put in wins.json/patch.csv (local only, no Kaggle submit).
"""
import concurrent.futures
import csv
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(r'D:\space\codex')
REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
OUT = ROOT / 'data' / 'dsh_r84' / 'triwalk_long'
BASE = REPO / 'submissions' / 'local-verified-124117' / 'candidate.csv'
TW = ROOT / 'data' / 'engines' / 'tw.exe'
SECS = 300
sys.path.insert(0, str(REPO))
import frontier  # noqa: E402

puz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
bank = frontier.read_bank(BASE, puz)
h = json.load(open(ROOT / 'data' / 'hints_merged_wb124117.json', encoding='utf-8'))
rows = sorted([(h['gap'].get(pid, 0), len(bank[pid]), pid) for pid in bank], key=lambda x: (-x[0], -x[1]))
# top 24 merged-gap; add scored_0049 (gap 3 but never in earlier generator target lists)
ids = [r[2] for r in rows[:24]]
if 'scored_0049' not in ids:
    ids.append('scored_0049')
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'targets.json').write_text(json.dumps(ids, indent=1), encoding='utf-8')


def pfmt(pid, program):
    p = puz[pid]
    header = [pid, len(p['start']), *p['start'], len(p['goal']), *sorted(p['goal']), p['limit'], 48]
    data = 'P ' + ' '.join(map(str, [*header, len(program)])) + '\n'
    data += ''.join(' '.join(map(str, row)) + '\n' for row in program)
    return data


def parse(raw, pid):
    stream = iter(raw.splitlines())
    found = []
    for line in stream:
        heads = line.split()
        if not heads:
            continue
        if len(heads) >= 2 and heads[0] in ('R', 'V') and heads[1] == pid:
            if len(heads) == 4:
                try:
                    n = int(heads[3])
                except Exception:
                    continue
                if not (1 <= n <= 4096):
                    continue
                prog = []
                ok = True
                for _ in range(n):
                    try:
                        op, a, b, c = next(stream).split()
                        prog.append([op, int(a), int(b), int(c)])
                    except Exception:
                        ok = False
                        break
                if ok:
                    try:
                        frontier.replay(puz[pid], prog)
                        found.append((heads[0], prog))
                    except Exception:
                        pass
    return found


def one(pid, idx, seed):
    t0 = time.time()
    try:
        res = subprocess.run([str(TW), '--time', str(SECS), '--seed', str(seed),
                              '--T', '0.24', '--cap', '2', '--rb', '0.6', '--deep', '0.3',
                              '--cycles', '2', '--reset', '60'],
                             input=pfmt(pid, bank[pid]), capture_output=True, text=True,
                             timeout=SECS * 3 + 120)
        raw = res.stdout or ''
        err = res.stderr or ''
        (OUT / f'{pid}_{seed}.out').write_text(raw[-200000:], encoding='utf-8')
        (OUT / f'{pid}_{seed}.err').write_text(err[-5000:], encoding='utf-8')
        found = parse(raw, pid)
    except Exception as exc:  # noqa: BLE001
        return {'id': pid, 'seed': seed, 'rc': 'ERR', 'err': str(exc)[:200], 'found': [], 'wall': round(time.time() - t0, 1)}
    return {'id': pid, 'seed': seed, 'rc': getattr(res, 'returncode', '?'),
            'found': [(kind, len(p), p) for kind, p in found],
            'wall': round(time.time() - t0, 1)}


def main():
    jobs = [(pid, i, 840100 + i) for i, pid in enumerate(ids)]
    print('jobs', len(jobs), 'secs', SECS, flush=True)
    results = []
    wins = {}
    valid_variants = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(25, len(jobs))) as ex:
        futs = [ex.submit(one, *j) for j in jobs]
        for f in concurrent.futures.as_completed(futs):
            r = f.result()
            results.append(r)
            if r.get('found'):
                for kind, L, prog in r['found']:
                    valid_variants += 1
                    # r['found'] currently (kind,len,prog) after JSON-like transform above
                    if L < len(bank[r['id']]):
                        cur = wins.get(r['id'])
                        if cur is None or L < len(cur):
                            wins[r['id']] = prog
                            print('WIN', r['id'], len(bank[r['id']]), '->', L, 'seed', r['seed'], flush=True)
            print(r['id'], r['seed'], r['rc'], 'found', len(r.get('found', [])), 'wall', r.get('wall'), flush=True)
    # rewrite found entries as (kind, length) in results (programs already collected for wins only)
    for r in results:
        r['found'] = [(kind, L) for kind, L, _ in r.get('found', [])]
    summary = {'base': str(BASE), 'ids': ids, 'secs': SECS, 'variants_valid': valid_variants,
               'wins': {k: {'old': len(bank[k]), 'new': len(v)} for k, v in wins.items()},
               'results': sorted(results, key=lambda x: x['id'])}
    (OUT / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
    if wins:
        with (OUT / 'patch.csv').open('w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['id', 'program'])
            for pid in sorted(wins):
                w.writerow([pid, json.dumps(wins[pid], separators=(',', ':'))])
    print('DONE variants', valid_variants, 'wins', {k: (len(bank[k]), len(v)) for k, v in wins.items()}, flush=True)


if __name__ == '__main__':
    main()
