"""Formal 24-puzzle A/B runner for Codex PLAN 4e80e8d (basic joint completion).

24 list from PLAN.md table (rows: 120-179 with hint gap; 120-179 no gap peak<44;
>=180 with hint gap).  Parent: local-verified-123898 candidate.
48 tasks = 24 puzzles x {A,B}, each 60 CPU s, max 8 single-thread subprocesses.
B uses --max-rewrites 1 (try first equal-step multiply rewrite per group; plus base
A search inside the same task so B = A + rewrite option within budget).
"""
import json, subprocess, sys, time
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
OUT = Path(r'D:\space\codex\data\dsh_r102\tasks')
BASE = REPO / 'submissions' / 'local-verified-123898' / 'candidate.csv'
PY = r'C:\Users\lenovo\AppData\Local\Programs\Python\Python313\python.exe'
IDS = ['scored_0442', 'scored_0508', 'scored_0497', 'scored_0756', 'scored_0016', 'scored_0038', 'scored_0090', 'scored_0110',
       'scored_0007', 'scored_0013', 'scored_0023', 'scored_0026', 'scored_0040', 'scored_0042', 'scored_0047', 'scored_0048',
       'scored_0117', 'scored_0993', 'scored_0580', 'scored_0992', 'scored_0207', 'scored_0400', 'scored_0581', 'scored_0748']


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tasks = [(pid, mode) for mode in ('A', 'B') for pid in IDS]
    running = []
    for pid, mode in tasks:
        out = OUT / f'{pid}_{mode}.json'
        log = OUT / f'{pid}_{mode}.log'
        if out.exists():
            print('skip existing', out.name, flush=True); continue
        f = open(log, 'w', encoding='utf-8')
        cmd = [PY, str(WORK / 'run_ab.py'), '--id', pid, '--mode', mode, '--base', str(BASE),
               '--budget', '60', '--max-groups', '8', '--max-rewrites', '1', '--out', str(out)]
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=str(REPO))
        running.append((pid, mode, p, f, time.time()))
        if len(running) >= 8:
            pid0, mode0, p0, f0, t0 = running.pop(0)
            p0.wait(); f0.close()
            print('done', pid0, mode0, 'wall', round(time.time() - t0, 1), flush=True)
    for pid, mode, p, f, t0 in running:
        p.wait(); f.close()
        print('done', pid, mode, 'wall', round(time.time() - t0, 1), flush=True)
    wins = {}
    rows = []
    for pid in IDS:
        for mode in ('A', 'B'):
            fp = OUT / f'{pid}_{mode}.json'
            if not fp.exists():
                rows.append({'id': pid, 'mode': mode, 'missing': True}); continue
            d = json.loads(fp.read_text(encoding='utf-8'))
            rows.append({k: d.get(k) for k in ('id', 'mode', 'parent_len', 'best_len', 'cpu_s', 'n_groups_done',
                                               'role_attempts', 'rewrites_tried', 'joint_hits', 'short_graphs',
                                               'schedule_ok', 'schedule_fail', 'assemble_fail', 'timed_out',
                                               'best_group_rank', 'best_roles', 'best_variant', 'best_peak', 'best_sha')})
            if d.get('best_len', 10**9) < d['parent_len']:
                wins[f'{pid}_{mode}'] = {k: d.get(k) for k in ('best_len', 'best_peak', 'best_group_rank', 'best_roles', 'best_sha')}
    summ = {'base': str(BASE), 'ids': IDS, 'budget': 60, 'max_groups': 8, 'max_rewrites': 1,
            'wins': wins, 'rows': rows, 'finished_at': time.strftime('%Y-%m-%d %H:%M:%S')}
    (OUT / 'summary.json').write_text(json.dumps(summ, indent=1), encoding='utf-8')
    print('ALL DONE wins', wins, flush=True)


if __name__ == '__main__':
    main()
