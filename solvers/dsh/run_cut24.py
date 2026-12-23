"""Run internal-cut cross-target A/B on the new 24-puzzle list (Codex PLAN 7df7a07).

Parent: local-verified-123878.  Each puzzle x {A,B}: independent 60 CPU s task,
8 single-thread subprocesses max, no GPU. Total max 48*60=2,880 CPU s.
"""
import json, subprocess, sys, time
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
BASE = REPO / 'submissions' / 'local-verified-123878' / 'candidate.csv'
OUT = Path(r'D:\space\codex\data\dsh_r105\tasks')
PY = r'C:\Users\lenovo\AppData\Local\Programs\Python\Python313\python.exe'
IDS = ['scored_0111', 'scored_0698', 'scored_0848', 'scored_0751', 'scored_0944', 'scored_0204', 'scored_0826', 'scored_0328',
       'scored_0251', 'scored_0262', 'scored_0373', 'scored_0119', 'scored_0146', 'scored_0493', 'scored_0536', 'scored_0594',
       'scored_0729', 'scored_0771', 'scored_0786', 'scored_0788', 'scored_0106', 'scored_0170', 'scored_0255', 'scored_0269']


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tasks = [(pid, mode) for mode in ('A', 'B') for pid in IDS]
    running = []
    for pid, mode in tasks:
        out = OUT / f'{pid}_{mode}.json'; log = OUT / f'{pid}_{mode}.log'
        if out.exists():
            print('skip existing', out.name, flush=True); continue
        f = open(log, 'w', encoding='utf-8')
        cmd = [PY, str(WORK / 'run_cut_task.py'), '--id', pid, '--mode', mode, '--base', str(BASE),
               '--budget', '60', '--out', str(out)]
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=str(REPO))
        running.append((pid, mode, p, f, time.time()))
        if len(running) >= 8:
            pid0, mode0, p0, f0, t0 = running.pop(0); p0.wait(); f0.close()
            print('done', pid0, mode0, 'wall', round(time.time() - t0, 1), flush=True)
    for pid, mode, p, f, t0 in running:
        p.wait(); f.close()
        print('done', pid, mode, 'wall', round(time.time() - t0, 1), flush=True)
    rows = []; wins = {}
    for pid in IDS:
        for mode in ('A', 'B'):
            fp = OUT / f'{pid}_{mode}.json'
            if not fp.exists():
                rows.append({'id': pid, 'mode': mode, 'missing': True}); continue
            d = json.loads(fp.read_text(encoding='utf-8'))
            row = {k: d.get(k) for k in ('id', 'mode', 'parent_len', 'best_len', 'cpu_s', 'n_cuts_total',
                                         'cuts_started', 'cuts_with_basic_done', 'cuts_completed_all_stages',
                                         'candidates', 'hits', 'short_graphs', 'schedule_ok', 'schedule_fail',
                                         'assemble_fail', 'timed_out', 'stage_done', 'best_peak', 'best_sha')}
            row['wins'] = [{'cut': w['cut'], 'stage': w['stage'], 'len': w['len'], 'peak': w['peak'], 'sha': w['sha'],
                            'z_used': w.get('z_used'), 'P': w.get('P')} for w in d.get('wins', [])]
            rows.append(row)
            if d.get('wins'):
                wins[f'{pid}_{mode}'] = row['wins']
    summary = {'base': str(BASE), 'ids': IDS, 'budget': 60, 'wins': wins, 'rows': rows,
               'cpu_total': round(sum(r.get('cpu_s', 0) for r in rows), 1),
               'finished_at': time.strftime('%Y-%m-%d %H:%M:%S')}
    (OUT / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
    print('ALL DONE wins', wins, 'cpu_total', summary['cpu_total'], flush=True)


if __name__ == '__main__':
    main()
