"""Run R101 extended variants (sign/div + all rewrites) on 24 puzzles, 55 CPU s each."""
import json, subprocess, sys, time
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
BASE = REPO / 'submissions' / 'local-verified-123879' / 'candidate.csv'
OUT = Path(r'D:\space\codex\data\dsh_r101_ext\tasks')
PY = r'C:\Users\lenovo\AppData\Local\Programs\Python\Python313\python.exe'
IDS = ['scored_0442', 'scored_0508', 'scored_0497', 'scored_0756', 'scored_0016', 'scored_0038', 'scored_0090', 'scored_0110',
       'scored_0007', 'scored_0013', 'scored_0023', 'scored_0026', 'scored_0040', 'scored_0042', 'scored_0047', 'scored_0048',
       'scored_0117', 'scored_0993', 'scored_0580', 'scored_0992', 'scored_0207', 'scored_0400', 'scored_0581', 'scored_0748']


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    running = []
    for pid in IDS:
        out = OUT / f'{pid}.json'; log = OUT / f'{pid}.log'
        f = open(log, 'w', encoding='utf-8')
        cmd = [PY, str(WORK / 'run_variants.py'), '--id', pid, '--base', str(BASE), '--budget', '55', '--out', str(out)]
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=str(REPO))
        running.append((pid, p, f, time.time()))
        if len(running) >= 8:
            pid0, p0, f0, t0 = running.pop(0); p0.wait(); f0.close()
            print('done', pid0, 'wall', round(time.time() - t0, 1), flush=True)
    for pid, p, f, t0 in running:
        p.wait(); f.close()
        print('done', pid, 'wall', round(time.time() - t0, 1), flush=True)
    rows = []; wins = {}
    for pid in IDS:
        fp = OUT / f'{pid}.json'
        if not fp.exists():
            rows.append({'id': pid, 'missing': True}); continue
        d = json.loads(fp.read_text(encoding='utf-8'))
        row = {k: d.get(k) for k in ('id', 'parent_len', 'best_len', 'cpu_s', 'joint_hits', 'short_graphs',
                                     'schedule_ok', 'schedule_fail', 'assemble_fail', 'timed_out')}
        row['A_groups'] = d['A']['groups_done']; row['A_roles'] = d['A']['roles']; row['A_hits'] = d['A']['joint_hits']
        row['B_roles'] = d['B']['roles']; row['B_hits'] = d['B']['joint_hits']; row['B_rewrites_tried'] = d['B']['rewrites_tried']
        row['B_rewrites_available'] = d['B']['rewrites_available']; row['B_rounds'] = len(d['B']['rounds'])
        rows.append(row)
        if d.get('short_graphs', 0) > 0:
            wins[pid] = {'best_len': d.get('best_len'), 'best_peak': d.get('best_peak'), 'best_sha': d.get('best_sha')}
    summary = {'base': str(BASE), 'budget': 55, 'ids': IDS, 'wins': wins, 'rows': rows,
               'cpu_total': round(sum(r.get('cpu_s', 0) for r in rows), 1),
               'finished_at': time.strftime('%Y-%m-%d %H:%M:%S')}
    (OUT / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
    print('ALL DONE wins', wins, 'cpu_total', summary['cpu_total'], flush=True)


if __name__ == '__main__':
    main()
