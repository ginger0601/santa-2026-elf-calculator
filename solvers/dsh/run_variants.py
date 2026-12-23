"""R101 extended joint-reconstruction task: sign/div variants + all multiply rewrites.

Per puzzle, budget 55 CPU s (R99 used 1,557.3s, total <=2,880s plan cap):
  A_ext: fixed R, K/F; search base + rplus + hminus + cminus + div kinds,
         first 8 groups, 6 roles, all a-chain variants.
  B_ext: for each group and each rewrite (round-robin by rewrite index across groups),
         rebuild K/F/R', search all 5 kinds; all rewrites (not only first).
Stop line: no strict shorter on any of the 24 => stop this configuration, no expansion.
"""
from __future__ import annotations
import argparse, itertools, json, sys, time, hashlib
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontier, joint_recon as J

IDS = ['scored_0442', 'scored_0508', 'scored_0497', 'scored_0756', 'scored_0016', 'scored_0038', 'scored_0090', 'scored_0110',
       'scored_0007', 'scored_0013', 'scored_0023', 'scored_0026', 'scored_0040', 'scored_0042', 'scored_0047', 'scored_0048',
       'scored_0117', 'scored_0993', 'scored_0580', 'scored_0992', 'scored_0207', 'scored_0400', 'scored_0581', 'scored_0748']


def sha_prog(prog):
    return hashlib.sha256(json.dumps(prog, separators=(',', ':')).encode()).hexdigest()


def try_wit_ext(dag, parent, Rrec, avars, wit, meta):
    av = dict(avars)[wit['a_variant']]
    graph, err = J.assemble_ext(dag, Rrec, av, wit)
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
    ap.add_argument('--base', required=True)
    ap.add_argument('--budget', type=float, default=55.0)
    ap.add_argument('--max-groups', type=int, default=8)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    t0 = time.process_time()
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    p = pz[a.id]; bank = frontier.read_bank(Path(a.base), pz); parent = bank[a.id]
    dag = J.Dag(p, parent); groups, _, _ = dag.rank_groups(); rmax = max(dag.goals)
    ng = min(a.max_groups, len(groups))
    # prepare group base data
    gdatas = []
    for gi in range(ng):
        g = groups[gi]; R, Rrec, K = J.base_R(dag, g); F = J.build_F(K, dag.lim)
        rews = J.find_rewrites(dag, R, Rrec)
        gdatas.append({'rank': gi + 1, 'G': g['G'], 'D': g['D'], 'shared': g['shared'], 'R': R,
                       'Rrec': Rrec, 'K': K, 'F': F, 'rews': rews})
    res = {'id': a.id, 'base': a.base, 'parent_len': len(parent), 'budget': a.budget,
           'kinds': list(J.VARIANTS), 'all_hits': [], 'wins': [], 'short_graphs': 0,
           'joint_hits': 0, 'schedule_ok': 0, 'schedule_fail': 0, 'assemble_fail': 0,
           'A': {'groups_done': 0, 'roles': 0, 'joint_hits': 0, 'rounds': []},
           'B': {'groups_attempted': 0, 'roles': 0, 'joint_hits': 0, 'rewrites_tried': 0,
                 'rewrites_available': sum(len(g['rews']) for g in gdatas), 'rounds': []},
           'timed_out': False}

    def record(out, mode, gi, rinfo):
        rec = {'mode': mode, 'group_rank': gi + 1, 'roles': rinfo, 'kind': out['witness'].get('kind'),
               'a_variant': out['witness'].get('a_variant'), 'graph_len': out.get('graph_len'),
               'len': out.get('len'), 'peak': out.get('peak'), 'sha': out.get('sha'),
               'status': out['status'], 'witness': out['witness']}
        res['all_hits'].append(rec)
        if out['status'] == 'scheduled':
            res['schedule_ok'] += 1
            if out['len'] < len(parent):
                res['short_graphs'] += 1
                w = dict(out); w['meta'] = {'mode': mode, 'group_rank': gi + 1, 'roles': rinfo}
                w.pop('program', None)
                # keep full program separately for best
                res['wins'].append(w)
                res['best_program'] = out['program']; res['best_len'] = out['len']; res['best_peak'] = out['peak']; res['best_sha'] = out['sha']
                print('WIN', a.id, mode, 'g', gi + 1, 'kind', rec['kind'], 'roles', rinfo,
                      'len', out['len'], 'peak', out['peak'], 'sha', out['sha'], flush=True)

    # ---------------- A_ext ----------------
    a_cap = a.budget * 0.5
    A = res['A']
    for gi, gd in enumerate(gdatas):
        if time.process_time() - t0 >= a_cap:
            res['timed_out'] = True; break
        ctx = J.prepare_ctx(gd['K'], gd['F'], rmax)
        gstat = {'rank': gi + 1, 'G': list(gd['G']), 'D': gd['D'], 'roles': 0, 'hits': 0,
                 'rewrites': len(gd['rews']), 'stats': None}
        for pi, perm in enumerate(itertools.permutations(gd['G'])):
            if time.process_time() - t0 >= a_cap:
                res['timed_out'] = True; break
            res['A']['roles'] += 1; gstat['roles'] += 1
            avars = J.a_variants(dag, perm[0], gd['Rrec'])
            wit = J.search_ext(ctx, dag, avars, perm[0], perm[1], perm[2])
            if wit:
                res['joint_hits'] += 1; res['A']['joint_hits'] += 1; gstat['hits'] += 1
                out = try_wit_ext(dag, parent, gd['Rrec'], avars, wit,
                                  {'mode': 'A', 'group_rank': gi + 1, 'roles': list(perm)})
                if out['status'] == 'assemble_fail': res['assemble_fail'] += 1
                elif out['status'] == 'schedule_fail': res['schedule_fail'] += 1
                record(out, 'A', gi, list(perm))
                if out['status'] == 'scheduled' and out['len'] < len(parent):
                    break  # keep coverage but first strict win per group
        gstat['stats'] = dict(ctx['stats'])
        A['rounds'].append(gstat)
        A['groups_done'] = gi + 1
        if res['wins']:
            # A strict win found: keep searching only if time; simple stop A loop
            break

    # ---------------- B_ext (all rewrites, round-robin by rewrite index) ----------------
    B = res['B']
    maxr = max((len(g['rews']) for g in gdatas), default=0)
    for ri in range(maxr):
        if time.process_time() - t0 >= a.budget:
            res['timed_out'] = True; break
        roundinfo = {'rewrite_index': ri, 'groups': 0, 'roles': 0, 'hits': 0}
        for gi, gd in enumerate(gdatas):
            if ri >= len(gd['rews']):
                continue
            if time.process_time() - t0 >= a.budget:
                res['timed_out'] = True; break
            rw = gd['rews'][ri]
            R2, K2 = J.apply_rewrite(rw, gd['Rrec'], gd['K'], dag.lim)
            F2 = J.build_F(K2, dag.lim)
            ctx = J.prepare_ctx(K2, F2, rmax)
            res['B']['rewrites_tried'] += 1
            roundinfo['groups'] += 1
            for perm in itertools.permutations(gd['G']):
                if time.process_time() - t0 >= a.budget:
                    res['timed_out'] = True; break
                res['B']['roles'] += 1; roundinfo['roles'] += 1
                avars = J.a_variants(dag, perm[0], R2)
                wit = J.search_ext(ctx, dag, avars, perm[0], perm[1], perm[2])
                if wit:
                    res['joint_hits'] += 1; res['B']['joint_hits'] += 1; roundinfo['hits'] += 1
                    out = try_wit_ext(dag, parent, R2, avars, wit,
                                      {'mode': 'B', 'group_rank': gi + 1, 'rewrite_index': ri,
                                       'roles': list(perm),
                                       'rewrite': {k: rw[k] for k in ('old_inner', 'z', 'outer_val')}})
                    if out['status'] == 'assemble_fail': res['assemble_fail'] += 1
                    elif out['status'] == 'schedule_fail': res['schedule_fail'] += 1
                    record(out, 'B', gi, list(perm))
                    if out['status'] == 'scheduled' and out['len'] < len(parent):
                        break
            if res['timed_out']:
                break
        B['rounds'].append(roundinfo)
    B['groups_attempted'] = sum(rr['groups'] for rr in B['rounds'])
    res['cpu_s'] = round(time.process_time() - t0, 2)
    if not res['wins']:
        res['best_len'] = len(parent)
    else:
        res['wins'].sort(key=lambda w: w['len'])
        res['best_len'] = res['wins'][0]['len']
        res['best_peak'] = res['wins'][0]['peak']; res['best_sha'] = res['wins'][0]['sha']
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(res, indent=1), encoding='utf-8')
    print('DONE', a.id, 'cpu', res['cpu_s'], 'A_groups', A['groups_done'], 'A_roles', A['roles'],
          'B_rewrows', len(B['rounds']), 'B_roles', B['roles'], 'hits', res['joint_hits'],
          'short', res['short_graphs'], 'best', res['best_len'], flush=True)


if __name__ == '__main__':
    main()
