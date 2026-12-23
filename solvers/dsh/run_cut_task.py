"""One internal-cut cross-target reconstruction task (Codex PLAN 7df7a07), mode A or B.

A: h in K (no rewrite).  B: h in K plus new z from one equal-step multiply rewrite of
another target P's chain in R (R rewritten for that option).
Per puzzle: 60 CPU s (independent per mode), all cuts, stages in order:
base -> leftdiff -> rightoff -> signflip -> divout.
"""
from __future__ import annotations
import argparse, json, sys, time, hashlib, itertools
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontier, joint_recon as J, cut_rejoin as C


def sha_prog(prog):
    return hashlib.sha256(json.dumps(prog, separators=(',', ':')).encode()).hexdigest()


def run_one(pid, mode, base_path, budget, out_path):
    t0 = time.process_time()
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    p = pz[pid]; bank = frontier.read_bank(Path(base_path), pz); parent = bank[pid]
    dag = J.Dag(p, parent); cuts = C.scan_cuts(dag)
    res = {'id': pid, 'mode': mode, 'base': base_path, 'parent_len': len(parent), 'budget': budget,
           'n_cuts_total': len(cuts), 'cuts': [], 'all_hits': [], 'wins': [],
           'short_graphs': 0, 'hits': 0, 'assembled': 0, 'assemble_fail': 0, 'schedule_fail': 0,
           'schedule_ok': 0, 'candidates': 0, 'timed_out': False, 'stage_done': {}}
    prep = []
    for ci, cut in enumerate(cuts):
        meta = {'index': ci, 'Q': cut['Q'], 't': cut['t'], 'c': cut['c'], 'R': len(cut['R']), 'K': len(cut['K']),
                'z_count': 0, 'prep_cpu': 0.0, 'started': False, 'completed_stages': [], 'truncated_stage': None,
                'candidates': 0, 'hits': 0, 'wins': 0}
        if time.process_time() - t0 >= budget:
            res['timed_out'] = True; res['cuts'].append(meta); continue
        tp = time.process_time()
        zmap, zset = C.z_options(dag, cut, dag.goal_set) if mode == 'B' else ({}, set())
        tabs = C.Tables(dag, cut['K'], cut['rec'], zmap if mode == 'B' else None, mode == 'B')
        meta['z_count'] = len(zset); meta['prep_cpu'] = round(time.process_time() - tp, 2)
        prep.append({'meta': meta, 'cut': cut, 'zmap': zmap, 'tabs': tabs, 'ci': ci})
        res['cuts'].append(meta)
    # stage-major order: cover all cuts basic, then deepen
    for stage in C.STAGES:
        if res['timed_out']:
            break
        for pr in prep:
            cut = pr['cut']; meta = pr['meta']; tabs = pr['tabs']
            if time.process_time() - t0 >= budget:
                res['timed_out'] = True
                if meta['truncated_stage'] is None and stage not in meta['completed_stages']:
                    meta['truncated_stage'] = stage
                break
            meta['started'] = True
            cnt = 0; done = True
            for wit in C.candidates_for_stage(tabs, cut, stage, mode, deadline=t0 + budget):
                if time.process_time() - t0 >= budget:
                    done = False; break
                cnt += 1; res['candidates'] += 1
                # convert to list of (graph, opt, meta info)
                graph = None; err = None; opt_used = None
                if wit['h_is_z']:
                    if mode != 'B': continue
                    for opt in pr['zmap'].get(wit['h'], []):
                        if wit['m'] == opt['old_e']: continue
                        rec2 = dict(cut['rec']); rec2.pop(opt['old_e'], None)
                        rec2[opt['z']] = opt['z_recipe']; rec2[dag.nv[opt['o']]] = opt['o_new_recipe']
                        opt2 = dict(opt); opt2['rec'] = rec2
                        g, e = C.assemble_cut(dag, cut, tabs, wit, mode, opt2)
                        if g is not None:
                            graph = g; opt_used = opt2; err = None; break
                        err = e
                else:
                    graph, err = C.assemble_cut(dag, cut, tabs, wit, mode, None)
                if graph is None:
                    res['assemble_fail'] += 1; continue
                res['assembled'] += 1
                prog2, trials = C.schedule_and_replay(dag, graph, parent)
                rec = {'cut': meta['index'], 'Q': cut['Q'], 't': cut['t'], 'stage': wit['stage'],
                       'witness': {k: v for k, v in wit.items()},
                       'graph_len': len(graph), 'trials': trials,
                       'z_used': wit['h'] if wit['h_is_z'] else None,
                       'P': None if opt_used is None else opt_used['P'],
                       'old_e': None if opt_used is None else opt_used['old_e']}
                if wit['h_is_z'] and opt_used is not None:
                    rec['P'] = opt_used['P']; rec['old_e'] = opt_used['old_e']
                if prog2 is None:
                    res['schedule_fail'] += 1; rec['status'] = 'schedule_fail'; res['all_hits'].append(rec); continue
                res['schedule_ok'] += 1
                rec.update({'status': 'scheduled', 'len': len(prog2), 'peak': frontier.peak_live(prog2),
                            'sha': sha_prog(prog2)})
                res['hits'] += 1; meta['hits'] += 1; res['all_hits'].append(rec)
                if len(prog2) < len(parent):
                    res['short_graphs'] += 1; meta['wins'] += 1
                    rec['program'] = prog2
                    res['wins'].append(rec)
                    print('WIN', pid, mode, 'cut', meta['index'], 'stage', wit['stage'], 'len', len(prog2),
                          'peak', rec['peak'], 'sha', rec['sha'], flush=True)
            meta['candidates'] += cnt
            if time.process_time() - t0 >= budget:
                done = False
            if done:
                meta['completed_stages'].append(stage)
                res['stage_done'][stage] = res['stage_done'].get(stage, 0) + 1
            else:
                meta['truncated_stage'] = stage; res['timed_out'] = True; break
        if res['timed_out']:
            break
    res['cpu_s'] = round(time.process_time() - t0, 2)
    res['cuts_completed_all_stages'] = sum(1 for m in res['cuts'] if len(m['completed_stages']) == len(C.STAGES))
    res['cuts_with_basic_done'] = sum(1 for m in res['cuts'] if 'base' in m['completed_stages'])
    res['cuts_started'] = sum(1 for m in res['cuts'] if m['started'])
    res['best_len'] = min([w['len'] for w in res['wins']], default=len(parent))
    if res['wins']:
        res['wins'].sort(key=lambda w: w['len'])
        res['best_program'] = res['wins'][0].pop('program')
        res['best_peak'] = res['wins'][0]['peak']; res['best_sha'] = res['wins'][0]['sha']
    for w in res['wins']:
        w.pop('program', None)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(res, indent=1), encoding='utf-8')
    print('DONE', pid, mode, 'cpu', res['cpu_s'], 'cuts', len(cuts), 'started', res['cuts_started'],
          'basicdone', res['cuts_with_basic_done'], 'allstages', res['cuts_completed_all_stages'],
          'hits', res['hits'], 'short', res['short_graphs'], 'best', res['best_len'], flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--id', required=True); ap.add_argument('--mode', choices=['A', 'B'], required=True)
    ap.add_argument('--base', required=True); ap.add_argument('--budget', type=float, default=60.0)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(); run_one(a.id, a.mode, a.base, a.budget, a.out)


if __name__ == '__main__':
    main()
