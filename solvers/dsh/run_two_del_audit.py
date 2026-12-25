"""Driver: 8 shards x audit_two_deletions.py on all 1,000 current 123,796 programs."""
import json, subprocess, sys, time
from pathlib import Path

PY = r'C:\Users\lenovo\AppData\Local\Programs\Python\Python313\python.exe'
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
OUT = Path(r'D:\space\codex\data\dsh_r108\two_del_audit')
OUT.mkdir(parents=True, exist_ok=True)
N = 8

def main():
    subprocess.run([PY, str(WORK / 'audit_two_deletions.py'), '--selftest', '--outdir', str(OUT)], check=True)
    ps = []; fhs = []
    for i in range(N):
        fh = open(OUT / f'shard_{i}.log', 'w', encoding='utf-8'); fhs.append(fh)
        p = subprocess.Popen([PY, str(WORK / 'audit_two_deletions.py'), '--shard', str(i), '--of', str(N), '--outdir', str(OUT)],
                             stdout=fh, stderr=subprocess.STDOUT, cwd=str(WORK))
        ps.append(p)
    for p in ps: p.wait()
    for fh in fhs: fh.close()
    rows = []; patch = {}
    for i in range(N):
        d = json.loads((OUT / f'shard_{i}.json').read_text(encoding='utf-8'))
        rows.extend(d['rows']); patch.update(d['patch'])
    rows.sort(key=lambda r: r['id'])
    summ = {'base': str(Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator\submissions\local-verified-123796\candidate.csv')),
            'n': len(rows), 'saved_puzzles': len(patch), 'saved_steps': sum(1 for _ in patch),
            'saved_sum': sum(r.get('saved', 0) for r in rows),
            'sum_stats': {k: sum(r.get(k, 0) for r in rows) for k in ('steps', 'helpers', 'direct', 'new_values', 'useful_pairs', 'simultaneous_tests', 'feasible', 'saved')},
            'cpu_total': round(sum(json.loads((OUT / f'shard_{i}.json').read_text(encoding='utf-8'))['cpu_s'] for i in range(N)), 2),
            'finished_at': time.strftime('%Y-%m-%d %H:%M:%S')}
    (OUT / 'summary.json').write_text(json.dumps(summ, indent=1), encoding='utf-8')
    if patch:
        import csv
        with (OUT / 'patch.csv').open('w', newline='', encoding='utf-8') as f:
            wr = csv.writer(f, lineterminator='\n'); wr.writerow(['id', 'program'])
            for k in sorted(patch): wr.writerow([k, json.dumps(patch[k], separators=(',', ':'))])
    print('DONE', summ, flush=True)

if __name__ == '__main__':
    main()
