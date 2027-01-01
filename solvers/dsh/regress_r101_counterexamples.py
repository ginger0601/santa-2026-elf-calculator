"""Codex second-review regression: four branch counterexamples + unit 9->8.

Four counterexamples: K={2,5}, limit 500, a-chain x=7,y=49; one branch at a time.
Search entry must find a witness, then assemble_ext -> schedule_graph -> replay covers goals.
Unit: 9-step program over starts [101,139,167,199,223,269,313,401]; B (rewrite P via z)
must find 8-step program covering {2344513,23927182}.
"""
import json, sys, time
from pathlib import Path
from types import SimpleNamespace

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontier, joint_recon as J, cut_rejoin as C


def main():
    out = {}
    # --- four counterexamples ---
    K = {2, 5}; lim = 500; F = J.build_F(K, lim); ctx = J.prepare_ctx(K, F, lim)
    cases = [('hminus', 52, 51), ('rplus', 143, 142), ('cminus', 115, 84), ('div', 115, 55)]
    for kind, b, c in cases:
        goals = [49, b, c]
        p = {'start': [2, 5], 'limit': lim, 'goal': set(goals)}
        dag = SimpleNamespace(p=p, lim=lim, goals=goals, nv=[2, 5])
        av = {7: ('+', 2, 5), 49: ('*', 7, 7)}
        w = J.search_ext(ctx, dag, [('orig', av)], 49, b, c, kinds=[kind])
        rec = {'found': w is not None}
        if w:
            graph, err = J.assemble_ext(dag, {}, av, w)
            prog, trials = J.schedule_graph(dag, graph, []) if graph else (None, None)
            r = frontier.replay(p, prog) if prog else set()
            rec.update({'witness': {k: w[k] for k in ('kind', 'x', 'y', 'r', 'f', 'z', 'h', 'w', 'q2', 'dval') if k in w},
                        'graph_len': len(graph) if graph else None, 'len': len(prog) if prog else None,
                        'peak': frontier.peak_live(prog) if prog else None,
                        'missing_goals': sorted(set(goals) - set(r)) if prog else None})
        out[kind] = rec
        print(kind, rec, flush=True)
    # --- unit 9 -> 8 ---
    p = {'id': 'unit', 'start': [101, 139, 167, 199, 223, 269, 313, 401], 'limit': 10**9,
         'goal': {2344513, 23927182}}
    prog = [['*', 0, 1, 8], ['*', 8, 2, 9], ['*', 0, 2, 10], ['+', 5, 6, 11], ['*', 7, 11, 12],
            ['*', 3, 4, 13], ['+', 10, 13, 14], ['-', 12, 14, 15], ['*', 1, 15, 16]]
    dag = J.Dag(p, prog); cuts = C.scan_cuts(dag); cut = cuts[0]
    zmap, zset = C.z_options(dag, cut, dag.goal_set)
    tabs = C.Tables(dag, cut['K'], cut['rec'], zmap, True)
    found = None
    for wit in C.candidates_for_stage(tabs, cut, 'base', 'B'):
        if wit['h_is_z']:
            for opt in zmap.get(wit['h'], []):
                rec2 = dict(cut['rec']); rec2.pop(opt['old_e'], None)
                rec2[opt['z']] = opt['z_recipe']; rec2[dag.nv[opt['o']]] = opt['o_new_recipe']
                opt2 = dict(opt); opt2['rec'] = rec2
                g, err = C.assemble_cut(dag, cut, tabs, wit, 'B', opt2)
                if g is None: continue
                pg, trials = C.schedule_and_replay(dag, g, prog)
                if pg is not None and len(pg) < len(prog):
                    found = {'len': len(pg), 'peak': frontier.peak_live(pg), 'wit': {k: wit[k] for k in ('stage', 'm', 's', 'l', 'r', 'h', 'p', 'h_is_z')},
                             'z': wit['h'], 'P': opt['P'], 'old_e': opt['old_e'], 'trials': trials,
                             'goals_ok': set(p['goal']) <= set(frontier.replay(p, pg))}
                    break
        if found: break
    out['unit'] = {'cuts': len(cuts), 'z_count': len(zset), 'found': found}
    print('unit', out['unit'], flush=True)
    dest = REPO / 'data' / 'dsh_r105' / 'regression' / 'counterexamples_plus_unit.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
