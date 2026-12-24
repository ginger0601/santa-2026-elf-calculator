"""Closure-cost paired 24-puzzle A/B experiment (Codex 8018812282).

Frozen parent: submission 60369946 (sha 3d27fd73... = local-verified-123828), 24 puzzles L=4,018.
Per puzzle x {A,B}: independent 45 CPU s soft task, max 128 states, 4 layers, 8 successors/state.
8 single-thread subprocesses max, no GPU, total budget <= 2,160 CPU s.
"""
import json, subprocess, sys, time
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
BASE = REPO / 'submissions' / 'local-verified-123828' / 'candidate.csv'
OUT = Path(r'D:\space\codex\data\dsh_r106\tasks')
PY = r'C:\Users\lenovo\AppData\Local\Programs\Python\Python313\python.exe'
IDS = ['scored_0090', 'scored_0174', 'scored_0204', 'scored_0275', 'scored_0292', 'scored_0411', 'scored_0441', 'scored_0576',
       'scored_0797', 'scored_0965', 'scored_0993', 'scored_0442', 'scored_0580', 'scored_0992', 'scored_0207', 'scored_0400',
       'scored_0497', 'scored_0581', 'scored_0748', 'scored_0840', 'scored_0080', 'scored_0673', 'scored_0551', 'scored_0692']


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tasks = [(pid, arm) for arm in ('A', 'B') for pid in IDS]
    running = []
    for pid, arm in tasks:
        out = OUT / f'{pid}_{arm}.json'; log = OUT / f'{pid}_{arm}.log'
        if out.exists():
            print('skip existing', out.name, flush=True); continue
        f = open(log, 'w', encoding='utf-8')
        cmd = [PY, str(WORK / 'closure_cost.py'), '--id', pid, '--arm', arm, '--base', str(BASE),
               '--budget', '45', '--out', str(out)]
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=str(REPO))
        running.append((pid, arm, p, f, time.time()))
        if len(running) >= 8:
            pid0, arm0, p0, f0, t0 = running.pop(0); p0.wait(); f0.close()
            print('done', pid0, arm0, 'wall', round(time.time() - t0, 1), flush=True)
    for pid, arm, p, f, t0 in running:
        p.wait(); f.close()
        print('done', pid, arm, 'wall', round(time.time() - t0, 1), flush=True)
    rows = []; wins = {}
    for pid in IDS:
        for arm in ('A', 'B'):
            fp = OUT / f'{pid}_{arm}.json'
            if not fp.exists():
                rows.append({'id': pid, 'arm': arm, 'missing': True}); continue
            d = json.loads(fp.read_text(encoding='utf-8'))
            row = {k: d.get(k) for k in ('id', 'arm', 'parent_len', 'states', 'expanded', 'max_depth', 'timed_out', 'cpu_s',
                                          'equal_helpers_tried', 'equal_h_candidates', 'equal_realize_tries', 'equal_realize_fail',
                                          'equal_replay_fail', 'equal_ok', 'equal_shorter', 'equal_skipped_A_cost',
                                          'equal_skipped_lost_gt4', 'audit_calls', 'audit_shorter')}
            row['id'] = pid; row['win'] = bool(d.get('win'))
            if d.get('win'):
                row['win_info'] = d['win']; wins[f'{pid}_{arm}'] = d['win']
            rows.append(row)
    summary = {'base': str(BASE), 'base_sha256': '3d27fd73bdfef60f3fea65d9a1e1610fab1d663af5fd7b65318713ef65be6382',
               'ids': IDS, 'L_total': 4018, 'budget': 45, 'max_states': 128, 'max_depth': 4, 'max_children': 8,
               'wins': wins, 'rows': rows, 'cpu_total': round(sum(r.get('cpu_s', 0) for r in rows), 1),
               'finished_at': time.strftime('%Y-%m-%d %H:%M:%S')}
    (OUT / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
    print('ALL DONE wins', wins, 'cpu_total', summary['cpu_total'], flush=True)


if __name__ == '__main__':
    main()
