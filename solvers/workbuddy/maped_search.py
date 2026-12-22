# -*- coding: utf-8 -*-
"""R74 PLAN builder (3): MAP-Elites bucket-retention vs length-only population search.

Two groups A (keep top 3 by length/source) and B (keep shortest per n-bucket, then fill),
identical initial candidates, seeds and per-slot 20 CPU s budget (16 s cooling + snapshot
sampling every 4 s + schedule/replay). Shared raw trajectories are run once when inputs,
parameters and seeds are identical; otherwise independent and alternated A/B in the queue.

Stages:
  python solvers/workbuddy/maped_search.py --init
  python solvers/workbuddy/maped_search.py --gen 0   (.. 4)
  python solvers/workbuddy/maped_search.py --report
"""
import argparse, ctypes, hashlib, json, math, os, subprocess, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(r'D:/space/codex')
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
WORK = ROOT / 'data/wb_maped_r74'
ENGINE = Path(r'D:/WorkBuddy/Claw/santa-2026/work/maped_engine/gcsnap.exe')
CFG = ROOT / 'data/engines/fleongg/engine/anneal.cfg'
BASE_CSV = ROOT / 'submissions/local-verified-124126/candidate.csv'
PUZZLES = ROOT / 'data/puzzles.csv'
STATE = WORK / 'state.json'
U_FILE = WORK / 'U_r74.json'
FROZEN = WORK / 'frozen_candidates_r74.json'
SNAP_CFG = {
    'secs': 16, 'cyc': 16, 'rb': 0.5, 'repair': 0.35, 'threads': 1,
    'cpu': 1, 'snapcap': 0.30, 'snapbudget': 20.0, 'timeout_wall': 24.0,
}
CPU_BUDGET_SLOT = 20.0


def jload(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def jsave(p, obj, compact=False):
    Path(p).write_text(json.dumps(obj, ensure_ascii=False, separators=(',', ':') if compact else None,
                                  indent=None if compact else 1), encoding='utf-8')


def hprog(prog):
    return hashlib.sha256(json.dumps(prog, separators=(',', ':')).encode()).hexdigest()[:16]


def _proc_cpu(handle):
    class FT(ctypes.Structure):
        _fields_ = [('lo', ctypes.c_uint32), ('hi', ctypes.c_uint32)]
    c, e, k, u = FT(), FT(), FT(), FT()
    ok = ctypes.windll.kernel32.GetProcessTimes(handle, ctypes.byref(c), ctypes.byref(e), ctypes.byref(k), ctypes.byref(u))
    if not ok:
        return -1.0
    return (((k.hi << 32) | k.lo) + ((u.hi << 32) | u.lo)) / 1e7


def run_slot(job):
    """Worker: run one gcsnap.exe trajectory for one (puzzle, seed, program)."""
    import ctypes
    jid, run_dir, pid, seed, program, tag = job['jid'], job['run_dir'], job['pid'], job['seed'], job['program'], job['tag']
    rd = Path(run_dir)
    rd.mkdir(parents=True, exist_ok=True)
    for f in rd.iterdir():
        if f.is_file():
            f.unlink()
    jf = rd / 'jobs.txt'
    with open(jf, 'w', encoding='utf-8', newline='\n') as f:
        print('J', pid, SNAP_CFG['secs'], seed, len(program), file=f)
        for op, i, j, d in program:
            print(op, i, j, d, file=f)
    args = [str(ENGINE), '--puzzles', str(PUZZLES), '--best', str(BASE_CSV), '--jobs', str(jf),
            '--threads', '1', '--secs', str(SNAP_CFG['secs']), '--cyc', str(SNAP_CFG['cyc']),
            '--rb', str(SNAP_CFG['rb']), '--repair', str(SNAP_CFG['repair']),
            '--cfg', str(CFG), '--cpu', str(SNAP_CFG['cpu']),
            '--snapdir', str(rd), '--snapcap', str(SNAP_CFG['snapcap']), '--snapbudget', str(SNAP_CFG['snapbudget'])]
    t0 = time.time()
    logf = open(rd / 'engine.log', 'w', encoding='utf-8', errors='replace')
    p = subprocess.Popen(args, stdout=logf, stderr=subprocess.STDOUT, cwd=str(rd))
    k32 = ctypes.windll.kernel32
    h = k32.OpenProcess(0x1000, False, p.pid)
    timed_out = False
    try:
        rc = p.wait(timeout=SNAP_CFG['timeout_wall'])
    except subprocess.TimeoutExpired:
        timed_out = True
        p.kill()
        rc = p.wait()
    wall = time.time() - t0
    cpu = _proc_cpu(h) if h else -1.0
    if h:
        k32.CloseHandle(h)
    logf.close()
    return {'jid': jid, 'pid': pid, 'seed': seed, 'tag': tag, 'run_dir': run_dir,
            'rc': rc, 'timeout': timed_out, 'wall': round(wall, 3), 'cpu': round(cpu, 3)}


def init_state():
    import frontier
    puz = frontier.load_puzzles(PUZZLES)
    base = frontier.read_bank(BASE_CSV, puz)
    frozen = jload(FROZEN)
    U = jload(U_FILE)
    sel = jload(ROOT / 'data/wb_rough_r72/selection_r72.json')
    pids = sel['summary']['puzzles']
    state = {'base_csv': str(BASE_CSV), 'engine': str(ENGINE), 'snap_cfg': SNAP_CFG,
             'U_file': str(U_FILE), 'frozen_file': str(FROZEN), 'puzzles': pids, 'groups': {'A': {}, 'B': {}}, 'gens': []}
    for pid in pids:
        S = puz[pid]['start']
        T = set(json.loads(puz[pid]['targets']))
        goal = puz[pid]['goal']
        L = len(base[pid]); M = frozen['puzzles'][pid]['M']
        thresh = L + min(10, (L + 19) // 20)
        rows = [r for r in frozen['puzzles'][pid]['rows'] if r['len'] <= thresh]
        rows.sort(key=lambda r: (r['len'], r['key']))
        for r in rows:
            assert frontier.replay(puz[pid], r['program'])
        p_entry = {'key': 'P', 'len': L, 'program': base[pid], 'fill': True, 'kind': 'base'}
        A = [{'key': r['key'], 'len': r['len'], 'program': r['program'], 'fill': False,
              'kind': 'hist', 'bucket': r['bucket'], 'n': r['n'], 'H_key': r['H_sha16']} for r in rows[:3]]
        for j in range(len(A), 3):
            A.append({'key': f'P#{j}', 'len': L, 'program': base[pid], 'fill': True, 'kind': 'base'})
        B = []
        for b in (0, 1, 2):
            same = [r for r in rows if r['bucket'] == b]
            if same:
                r = min(same, key=lambda r: (r['len'], r['key']))
                B.append(r)
        chosen_keys = {r['key'] for r in B}
        for r in rows:
            if len(B) >= 3:
                break
            if r['key'] not in chosen_keys:
                B.append(r); chosen_keys.add(r['key'])
        B2 = [{'key': r['key'], 'len': r['len'], 'program': r['program'], 'fill': False,
               'kind': 'hist', 'bucket': r['bucket'], 'n': r['n'], 'H_key': r['H_sha16']} for r in B]
        for j in range(len(B2), 3):
            B2.append({'key': f'P#{j}', 'len': L, 'program': base[pid], 'fill': True, 'kind': 'base'})
        # unified sort by (len, key) after selection
        A.sort(key=lambda r: (r['len'], r['key']))
        B2.sort(key=lambda r: (r['len'], r['key']))
        for gname, lst in (('A', A), ('B', B2)):
            state['groups'][gname][pid] = {
                'L': L, 'M': M, 'threshold': thresh, 'hist_eligible': len(rows),
                'selected': lst, 'init_selected': [x['key'] for x in lst],
                'best_len': L, 'valid_results': [], 'seen_H': [], 'gens': [],
            }
    jsave(STATE, state)
    print('INIT saved', STATE)
    for pid in pids:
        a = state['groups']['A'][pid]; b = state['groups']['B'][pid]
        print(pid, 'L', a['L'], 'elig', a['hist_eligible'], 'A', [x['key'] for x in a['selected']],
              [x['len'] for x in a['selected']], 'B', [x['key'] for x in b['selected']], [x['len'] for x in b['selected']],
              'diff', {x['key'] for x in a['selected']} != {x['key'] for x in b['selected']})


def feature(pid, program, puz, U, M):
    """Compute n (required out-of-pool intermediate values), bucket, H for a valid program."""
    import frontier, rewrite
    vals = frontier.replay(puz[pid], program)
    S = puz[pid]['start']; Sset = set(S); T = set(json.loads(puz[pid]['targets']))
    HQ = sorted(vals - Sset - T)
    reach, allowed, uses = rewrite.deletion_masks(S, Sset | T | set(HQ), HQ)
    ok = rewrite.survivors(T, reach, (1 << len(HQ)) - 1)
    required = {h for j, h in enumerate(HQ) if not ((ok >> j) & 1)}
    n = len(required - U)
    bucket = 0 if 10 * n < M else 1 if 10 * n < 3 * M else 2
    return {'H': HQ, 'H_key': hashlib.sha256(json.dumps(HQ).encode()).hexdigest()[:16], 'n': n, 'bucket': bucket}


def select_group(pool_entries, mode, puz, base_prog, pid, U, M, L, cache):
    """pool_entries: list of dicts with key, len, program, fill(False). Returns selection.

    Both selectors work on the same deduplicated (by full H, keep shortest len then smallest source key) pool.
    """
    import frontier
    best_by_H = {}
    for e in pool_entries:
        if e.get('fill'):
            continue
        hk = cache[e['key']]
        prev = best_by_H.get(hk['H_key'])
        if prev is None or (e['len'], e['key']) < (prev['len'], prev['key']):
            best_by_H[hk['H_key']] = e
    unique = list(best_by_H.values())
    for e in unique:
        f = cache[e['key']]
        e['n'] = f['n']; e['bucket'] = f['bucket']; e['H_key'] = f['H_key']
    A = sorted(unique, key=lambda e: (e['len'], e['key']))[:3]
    B = []
    for b in (0, 1, 2):
        same = [e for e in unique if e['bucket'] == b]
        if same:
            B.append(min(same, key=lambda e: (e['len'], e['key'])))
    chosen = {e['key'] for e in B}
    for e in sorted(unique, key=lambda e: (e['len'], e['key'])):
        if len(B) >= 3:
            break
        if e['key'] not in chosen:
            B.append(e); chosen.add(e['key'])
    pickA = sorted(A, key=lambda e: (e['len'], e['key']))
    pickB = sorted(B, key=lambda e: (e['len'], e['key']))
    sel = pickA if mode == 'A' else pickB
    info = {
        'unique': len(unique),
        'A_pick': [(e['key'], e['len'], e.get('n'), e.get('bucket')) for e in pickA],
        'B_pick': [(e['key'], e['len'], e.get('n'), e.get('bucket')) for e in pickB],
        'diff': {e['key'] for e in pickA} != {e['key'] for e in pickB},
        'A_only': sorted({e['key'] for e in pickA} - {e['key'] for e in pickB}),
        'B_only': sorted({e['key'] for e in pickB} - {e['key'] for e in pickA}),
        'bucket_retained': sorted({e['key'] for e in pickB if e['bucket'] > 0 and e['key'] not in {x['key'] for x in pickA}}),
    }
    out = [{'key': e['key'], 'len': e['len'], 'program': e['program'], 'fill': False,
            'kind': e.get('kind', 'child'), 'n': e.get('n'), 'bucket': e.get('bucket'),
            'H_key': e.get('H_key')} for e in sel]
    # fill short gaps with base P (mark fill)
    for j in range(len(out), 3):
        out.append({'key': f'P#{j}', 'len': L, 'program': base_prog, 'fill': True, 'kind': 'base'})
    out.sort(key=lambda e: (e['len'], e['key']))
    return out, info


def run_gen(g):
    import frontier
    state = jload(STATE)
    puz = frontier.load_puzzles(PUZZLES)
    base = frontier.read_bank(BASE_CSV, puz)
    U = {k: set(v) for k, v in jload(U_FILE).items()}
    pids = state['puzzles']

    # ---- build jobs (share identical program+seed across groups/slots)
    jobs = {}
    assignments = []  # (gname, pid, slot_j, jid)
    for gname in ('A', 'B'):
        for pid in pids:
            sel = state['groups'][gname][pid]['selected']
            assert len(sel) == 3, (gname, pid, len(sel))
            num = int(pid.split('_')[1])
            for j in range(3):
                e = sel[j]
                seed = 74000000 + 100 * num + 10 * g + j
                ph = hprog(e['program'])
                sig = (pid, seed, ph)
                if sig not in jobs:
                    tag = f'{gname}_{pid}_{j}'
                    jid = f'g{g}_{pid}_{j}_{ph[:8]}'
                    jobs[sig] = {'jid': jid, 'pid': pid, 'seed': seed, 'program': e['program'],
                                 'run_dir': str(WORK / 'runs' / f'g{g}' / jid), 'tag': tag}
                assignments.append({'group': gname, 'pid': pid, 'slot': j, 'seed': seed,
                                    'parent_key': e['key'], 'parent_fill': e.get('fill', False),
                                    'program_hash': ph, 'jid': jobs[sig]['jid']})
    # order: if first gen or shared mostly deterministic; sort by (pid, jid) stable and alternate group prefix
    joblist = sorted(jobs.values(), key=lambda x: (x['pid'], x['seed'], x['jid']))
    print(f'GEN {g}: {len(joblist)} unique runs ({len(assignments)} slot assignments)', flush=True)
    results = {}
    t0 = time.time()
    if joblist:
        # max 8 single-thread processes; Windows main guard required -> ProcessPoolExecutor with top-level worker
        with ProcessPoolExecutor(max_workers=8) as ex:
            futs = {ex.submit(run_slot, jb): jb for jb in joblist}
            done = 0
            for fut in as_completed(futs):
                jb = futs[fut]
                try:
                    r = fut.result()
                except Exception as exc:
                    r = {'jid': jb['jid'], 'error': repr(exc), 'run_dir': jb['run_dir'], 'cpu': -1, 'wall': -1, 'timeout': True}
                results[jb['jid']] = r
                done += 1
                if done % 8 == 0 or done == len(joblist):
                    print(f'  done {done}/{len(joblist)} wall={time.time()-t0:.1f}s last={r["jid"]} cpu={r.get("cpu")} rc={r.get("rc")}', flush=True)
    wall = time.time() - t0
    total_cpu = sum(max(0.0, r.get('cpu', 0)) for r in results.values())

    # ---- parse runs into candidates
    run_cands = {}   # jid -> {valid:[...], v_only:int, snaps:int, sched_fail:int, best:..., touched:int}
    parse_errors = []
    for jb in joblist:
        jid = jb['jid']; rd = Path(jb['run_dir']); pid = jb['pid']; seed = jb['seed']
        info = {'jid': jid, 'pid': pid, 'seed': seed, 'valid': [], 'v_only_sets': 0,
                'snaps': 0, 'sched_fail': 0, 'touched': 0, 'proc_cpu_engine': None,
                'child_cpu': results.get(jid, {}).get('cpu'), 'wall': results.get(jid, {}).get('wall'),
                'timeout': results.get(jid, {}).get('timeout'), 'best': None}
        snapf = rd / f'{pid}_{seed}.snap.jsonl'
        if snapf.exists():
            for line in snapf.read_text(encoding='utf-8').splitlines():
                if not line.strip():
                    continue
                d = json.loads(line)
                info['snaps'] += 1
                if d.get('unchanged') == 0:
                    info['touched'] += 1
                idx = d['idx']
                if d.get('sched_ok') and d.get('valid'):
                    prog = d['program']
                    try:
                        frontier.replay(puz[pid], prog)
                    except Exception as exc:
                        parse_errors.append((jid, 'snap', idx, repr(exc)))
                        continue
                    info['valid'].append({'key': f'g{g}s{idx}', 'src_idx': idx,
                                          'kind': 'snap', 'len': len(prog), 'program': prog,
                                          'active_t': d.get('active_t'), 'raw_cost': d.get('raw_cost'),
                                          'pruned_cost': d.get('pruned_cost'), 'used': d.get('used')})
                else:
                    info['sched_fail'] += 1
                    info['v_only_sets'] += 1
        bf = rd / f'{pid}_{seed}.best.json'
        if bf.exists():
            b = json.loads(bf.read_text(encoding='utf-8'))
            info['proc_cpu_engine'] = b.get('proc_cpu')
            info['traj_best'] = b.get('traj_best'); info['end_best'] = b.get('end_best'); info['shr_best'] = b.get('shr_best')
            if b.get('final_valid') == b.get('final_len') and b.get('final_len', -1) > 0:
                prog = b['program']
                try:
                    frontier.replay(puz[pid], prog)
                    info['best'] = {'kind': 'best', 'len': len(prog), 'program': prog}
                except Exception as exc:
                    parse_errors.append((jid, 'best', repr(exc)))
        run_cands[jid] = info

    # ---- per group/puzzle selection
    gen_log = {'gen': g, 'wall_s': round(wall, 2), 'total_child_cpu_s': round(total_cpu, 2),
               'runs': len(joblist), 'jobs': [], 'puzzles': {}, 'shared_runs': 0}
    jid_groups = {}
    for a in assignments:
        jid_groups.setdefault(a['jid'], set()).add(a['group'])
    gen_log['shared_runs'] = sum(1 for v in jid_groups.values() if len(v) == 2)

    for gname in ('A', 'B'):
        for pid in pids:
            gd = state['groups'][gname][pid]
            L = gd['L']; M = gd['M']
            slots = []
            new_entries = []
            pool = []
            # previous selected non-fill participate in reselection
            prev_map = {}
            for e in gd['selected']:
                if not e.get('fill'):
                    key = e['key']
                    # preserve original key of child candidates (already stable g...)
                    prev_map[e['key']] = e
                    pool.append({'key': e['key'], 'len': e['len'], 'program': e['program'],
                                 'kind': e.get('kind', 'child'), 'fill': False})
            for a in assignments:
                if a['group'] != gname or a['pid'] != pid:
                    continue
                j = a['slot']; jid = a['jid']; rc = run_cands[jid]
                slot_info = {'slot': j, 'seed': a['seed'], 'jid': jid, 'parent_key': a['parent_key'],
                             'parent_fill': a['parent_fill'], 'program_hash': a['program_hash'],
                             'snaps': rc['snaps'], 'sched_fail': rc['sched_fail'], 'touched': rc['touched'],
                             'valid_snaps': len(rc['valid']), 'best_len': rc['best']['len'] if rc['best'] else None,
                             'child_cpu': rc['child_cpu'], 'wall': rc['wall'], 'timeout': rc['timeout'],
                             'proc_cpu_engine': rc['proc_cpu_engine'],
                             'children': []}
                for c in rc['valid']:
                    idx = c['src_idx']
                    key = f'g{g}s{j}n{idx}'
                    e = {'key': key, 'len': c['len'], 'program': c['program'], 'kind': 'snap', 'fill': False}
                    pool.append(e); new_entries.append(e)
                    slot_info['children'].append({'key': key, 'len': c['len'], 'active_t': c['active_t']})
                if rc['best']:
                    key = f'g{g}s{j}b'
                    e = {'key': key, 'len': rc['best']['len'], 'program': rc['best']['program'], 'kind': 'best', 'fill': False}
                    pool.append(e); new_entries.append(e)
                    slot_info['children'].append({'key': key, 'len': rc['best']['len'], 'active_t': None})
                slots.append(slot_info)

            # feature cache for this pool
            cache = {}
            for e in pool:
                if e['key'] in prev_map and e.get('n') is not None and prev_map[e['key']].get('H_key') and e.get('bucket') is not None:
                    cache[e['key']] = {'H_key': prev_map[e['key']].get('H_key'), 'n': e.get('n'), 'bucket': e.get('bucket')}
                else:
                    f = feature(pid, e['program'], puz, U[pid], M)
                    cache[e['key']] = f
            # keep selected entries compact (store program etc); attach features
            for e in pool:
                f = cache[e['key']]
                e['n'] = f['n']; e['bucket'] = f['bucket']; e['H_key'] = f['H_key']

            if len(new_entries) == 0:
                # keep previous selection untouched
                new_sel = gd['selected']
                sel_info = {'kept_prev': True, 'unique': 0, 'diff': False, 'A_pick': [], 'B_pick': [], 'A_only': [], 'B_only': [], 'bucket_retained': []}
            else:
                new_sel, sel_info = select_group(pool, gname, puz, base[pid], pid, U[pid], M, L, cache)
                sel_info['kept_prev'] = False
                # record lineage parents for chosen keys (candidates include prev selected keys too)
            # resolve new_entries keys to parent; overall parent map per group/puzzle
            parents = gd.get('parents', {})
            for slot_info in slots:
                pemit = []
                # parent is the starting selection key of this slot in gen g
                for ch in slot_info['children']:
                    parents[ch['key']] = {'parent': slot_info['parent_key'], 'gen': g, 'slot': slot_info['slot'],
                                          'seed': slot_info['seed'], 'jid': slot_info['jid'], 'len': ch['len']}
            # track valid results and best
            all_valid = gd.get('valid_results', [])
            seen = set(gd.get('seen_keys', []))
            for e in new_entries:
                if e['key'] not in seen:
                    seen.add(e['key'])
                    all_valid.append({'key': e['key'], 'len': e['len'], 'gen': g})
            best_len = min([gd.get('best_len', L)] + [e['len'] for e in all_valid])
            gd['parents'] = parents
            gd['seen_keys'] = sorted(seen)
            gd['valid_results'] = all_valid
            gd['best_len'] = best_len
            gd['gens'] = gd.get('gens', []) + [{'gen': g, 'slots': slots, 'selection': sel_info,
                                                'selected_keys': [x['key'] for x in new_sel],
                                                'selected_lens': [x['len'] for x in new_sel]}]
            gd['selected'] = new_sel
            gen_log['puzzles'].setdefault(pid, {})[gname] = {
                'slots': slots, 'selection': sel_info, 'selected': [(x['key'], x['len'], x.get('n'), x.get('bucket')) for x in new_sel],
                'best_len': best_len, 'new_valid': len(new_entries),
            }
    gen_log['jobs'] = [{'jid': jb['jid'], 'pid': jb['pid'], 'seed': jb['seed'],
                        'cpu': results.get(jb['jid'], {}).get('cpu'), 'wall': results.get(jb['jid'], {}).get('wall'),
                        'rc': results.get(jb['jid'], {}).get('rc'), 'timeout': results.get(jb['jid'], {}).get('timeout')}
                       for jb in joblist]
    gen_log['parse_errors'] = parse_errors
    state['gens'] = [x for x in state.get('gens', []) if x['gen'] != g] + [gen_log]
    state['gens'].sort(key=lambda x: x['gen'])
    jsave(STATE, state)
    # summary
    wins = []
    for pid in pids:
        L = state['groups']['A'][pid]['L']
        for gname in ('A', 'B'):
            b = state['groups'][gname][pid]['best_len']
            if b < L:
                wins.append((pid, gname, L, b))
    print(f'GEN {g} DONE wall={wall:.1f}s child_cpu={total_cpu:.1f}s runs={len(joblist)} shared={gen_log["shared_runs"]} parse_errors={len(parse_errors)} wins={wins}', flush=True)
    for gname in ('A', 'B'):
        tot_snaps = sum(s['snaps'] for pid in pids for s in state['groups'][gname][pid]['gens'][-1]['slots'])
        tot_fail = sum(s['sched_fail'] for pid in pids for s in state['groups'][gname][pid]['gens'][-1]['slots'])
        tot_valid = sum(s['valid_snaps'] for pid in pids for s in state['groups'][gname][pid]['gens'][-1]['slots'])
        print(f'  {gname}: snaps={tot_snaps} snap_sched_fail={tot_fail} valid_snaps={tot_valid} '
              f'selected_changed={sum(1 for pid in pids if len(state["groups"][gname][pid]["gens"]) > 1 and state["groups"][gname][pid]["gens"][-1]["selected_keys"] != state["groups"][gname][pid]["gens"][-2]["selected_keys"])}', flush=True)


def report():
    state = jload(STATE)
    pids = state['puzzles']
    print('gens present:', [x['gen'] for x in state['gens']])
    for gl in state['gens']:
        print(f"GEN {gl['gen']} runs={gl['runs']} shared={gl['shared_runs']} wall={gl['wall_s']} child_cpu={gl['total_child_cpu_s']} parse_err={len(gl.get('parse_errors', []))}")
    for gname in ('A', 'B'):
        wins = []; sels = 0; tot_drop = 0
        for pid in pids:
            gd = state['groups'][gname][pid]
            drop = gd['L'] - gd['best_len']
            if drop > 0:
                wins.append((pid, gd['L'], gd['best_len'], drop)); tot_drop += drop
        print(f'GROUP {gname}: total_drop={tot_drop} wins={wins}')
    for pid in pids:
        a = state['groups']['A'][pid]; b = state['groups']['B'][pid]
        print(pid, 'L', a['L'], 'A_best', a['best_len'], 'B_best', b['best_len'],
              'A_sel', a['gens'][-1]['selected_keys'] if a['gens'] else [],
              'B_sel', b['gens'][-1]['selected_keys'] if b['gens'] else [],
              'diff_flags', [(gl['puzzles'][pid]['A']['selection']['diff'], gl['puzzles'][pid]['B']['selection']['diff']) for gl in state['gens'] if pid in gl['puzzles']])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--init', action='store_true')
    ap.add_argument('--gen', type=int)
    ap.add_argument('--report', action='store_true')
    a = ap.parse_args()
    if a.init:
        init_state()
    if a.gen is not None:
        run_gen(a.gen)
    if a.report:
        report()


if __name__ == '__main__':
    import ctypes  # noqa
    main()
