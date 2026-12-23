"""Run Codex PLAN 4e80e8d A/B (basic three-target joint completion) for one puzzle.

A: base retained graph + K/F (z in K).
B: A + at most one equal-step multiply rewrite in retained R (z may come from rewrite;
   F recomputed with old inner removed).  Same order/schedules.
Records per-group/role coverage, witness, schedule trials, length, peak, sha.
"""
from __future__ import annotations
import argparse, itertools, json, sys, time, hashlib
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontier, joint_recon as J


def sha_prog(prog):
    return hashlib.sha256(json.dumps(prog, separators=(',', ':')).encode()).hexdigest()


def try_wit(dag, parent, Rrec, avars, wit, meta):
    av = dict(avars)[wit['a_variant']]
    graph, err = J.assemble(dag, Rrec, av, wit)
    out = {'meta': meta, 'witness': {k: v for k, v in wit.items() if k != 'F'}, 'err': err}
    if graph is None:
        out['status'] = 'assemble_fail'; return out
    out['graph_len'] = len(graph)
    prog, trials = J.schedule_graph(dag, graph, parent)
    out['trials'] = trials
    if prog is None:
        out['status'] = 'schedule_fail'; return out
    out['status'] = 'scheduled'
    out['len'] = len(prog); out['peak'] = frontier.peak_live(prog); out['sha'] = sha_prog(prog)
    out['program'] = prog
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--id', required=True)
    ap.add_argument('--mode', choices=['A', 'B'], required=True)
    ap.add_argument('--base', required=True)
    ap.add_argument('--budget', type=float, default=60.0)
    ap.add_argument('--max-groups', type=int, default=8)
    ap.add_argument('--max-rewrites', type=int, default=0, help='0=all')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    t0 = time.process_time()
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    p = pz[a.id]
    bank = frontier.read_bank(Path(a.base), pz)
    parent = bank[a.id]
    dag = J.Dag(p, parent)
    all_groups, anc, users = dag.rank_groups()
    rmax = max(dag.goals)
    res = {'id': a.id, 'mode': a.mode, 'base': a.base, 'parent_len': len(parent), 'budget': a.budget,
           'n_groups_total': len(all_groups), 'groups': [], 'wins': [], 'short_graphs': 0,
           'joint_hits': 0, 'schedule_ok': 0, 'schedule_fail': 0, 'assemble_fail': 0,
           'role_attempts': 0, 'rewrites_tried': 0, 'timed_out': False}
    ng = min(a.max_groups, len(all_groups))
    for gi in range(ng):
        if time.process_time() - t0 >= a.budget:
            res['timed_out'] = True; break
        g = all_groups[gi]
        G = g['G']; R, Rrec, K = J.base_R(dag, g)
        t_g = time.process_time()
        F = J.build_F(K, dag.lim)
        rews = J.find_rewrites(dag, R, Rrec)
        variants = [('base', Rrec, K, F, None)]
        if a.mode == 'B':
            rw_list = rews if a.max_rewrites == 0 else rews[:a.max_rewrites]
            for ri, rw in enumerate(rw_list):
                R2, K2 = J.apply_rewrite(rw, Rrec, K, dag.lim)
                F2 = J.build_F(K2, dag.lim)
                variants.append((f'rw{ri}', R2, K2, F2, rw))
        ginfo = {'rank': gi + 1, 'G': list(G), 'D': g['D'], 'shared': g['shared'], 'R': len(R), 'K': len(K),
                 'F': len(F), 'rewrites': len(rews), 'variants_done': [], 'roles_done': 0,
                 'hits': []}
        for vname, Rv, Kv, Fv, rw in variants:
            if time.process_time() - t0 >= a.budget:
                res['timed_out'] = True; break
            if vname != 'base':
                res['rewrites_tried'] += 1
            ctx = J.prepare_ctx(Kv, Fv, rmax)
            vinfo = {'name': vname, 'K': len(Kv), 'F': len(Fv), 'roles': 0, 'stats': None}
            for pi, perm in enumerate(itertools.permutations(G)):
                if time.process_time() - t0 >= a.budget:
                    res['timed_out'] = True; break
                role = {'a': perm[0], 'b': perm[1], 'c': perm[2]}
                res['role_attempts'] += 1
                avars = J.a_variants(dag, perm[0], Rv)
                wit = J.search_ctx(ctx, dag, avars, perm[0], perm[1], perm[2])
                vinfo['roles'] += 1; ginfo['roles_done'] += 1
                if wit:
                    res['joint_hits'] += 1; ginfo['hits'].append({'variant': vname, 'roles': list(perm)})
                    meta = {'group_rank': gi + 1, 'variant': vname, 'roles': list(perm),
                            'rewrite': None if rw is None else {k: rw[k] for k in ('old_inner', 'z', 'outer_val')}}
                    out = try_wit(dag, parent, Rv, avars, wit, meta)
                    if out['status'] == 'scheduled':
                        res['schedule_ok'] += 1
                        hitrec = {'meta': meta, 'witness': out['witness'], 'graph_len': out.get('graph_len'),
                                  'len': out['len'], 'peak': out['peak'], 'sha': out['sha'],
                                  'trials': out['trials'], 'status': 'scheduled'}
                        res.setdefault('all_hits', []).append(hitrec)
                        if out['len'] < len(parent):
                            res['short_graphs'] += 1
                            res['wins'].append(out)
                            print('WIN', a.id, a.mode, 'g', gi + 1, 'perm', perm, 'len', out['len'],
                                  'peak', out['peak'], 'sha', out['sha'], flush=True)
                        else:
                            pass
                    elif out['status'] == 'schedule_fail':
                        res['schedule_fail'] += 1
                    else:
                        res['assemble_fail'] += 1
                    # stop this (group,variant) after a joint closure hit
                    break
            vinfo['stats'] = dict(ctx['stats'])
            ginfo['variants_done'].append(vinfo)
            if res['timed_out']:
                break
        res['groups'].append(ginfo)
        if res['wins'] and a.mode == 'A':
            # keep budget semantics but stop once a strict win is found for A
            pass
    res['cpu_s'] = round(time.process_time() - t0, 2)
    res['n_groups_done'] = len(res['groups'])
    if res['wins']:
        # keep best, drop program blobs from all but best
        res['wins'].sort(key=lambda w: w['len'])
        best = res['wins'][0]
        res['best_len'] = best['len']; res['best_peak'] = best['peak']; res['best_sha'] = best['sha']
        res['best_group_rank'] = best['meta']['group_rank']; res['best_roles'] = best['meta']['roles']
        res['best_variant'] = best['meta']['variant']; res['best_witness'] = best['witness']
        res['best_program'] = best['program']
        for w in res['wins']:
            w.pop('program', None)
        res['wins'] = [{k: v for k, v in w.items() if k != 'program'} for w in res['wins']]
    else:
        res['best_len'] = len(parent)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(res, indent=1), encoding='utf-8')
    print('DONE', a.id, a.mode, 'cpu', res['cpu_s'], 'groups', res['n_groups_done'],
          'roles', res['role_attempts'], 'hits', res['joint_hits'], 'best', res['best_len'], flush=True)


if __name__ == '__main__':
    main()
