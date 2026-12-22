# -*- coding: utf-8 -*-
"""R74 PLAN step 1: freeze historical camp-gc R candidates for the 24 fixed puzzles,
compute required out-of-pool intermediate values n, bucket, and A/B selection preview.
Read-only over data; writes JSON to --out.
"""
import argparse, hashlib, json, sys
from pathlib import Path
ROOT = Path(r'D:/space/codex')
sys.path.insert(0, str(ROOT))
import frontier, rewrite

SEL_SHA = 'd2ba32118a6c3e1f00d1bfaf27cac1c793b53d850be93d0f6919410efe60e148'
POOL_SHA = '27462028d056cdcb65bd98ee233999573bac5d3d1ec90f26f4d1945912f50ac1'

def parse_records(path):
    recs = []
    cur = None
    with open(path, encoding='utf-8', errors='strict') as f:
        for line in f:
            line = line.rstrip('\n')
            if line.startswith('R ') or line.startswith('V '):
                if cur is not None:
                    recs.append(cur)
                parts = line.split()
                cur = [parts[0], parts[1], parts[2:], []]
            elif line.strip() and cur is not None:
                cur[3].append(line.strip())
    if cur is not None:
        recs.append(cur)
    return recs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=str(ROOT / 'data/wb_maped_r74/audit_r74.json'))
    a = ap.parse_args()
    sel_path = ROOT / 'data/wb_rough_r72/selection_r72.json'
    sel_sha = hashlib.sha256(sel_path.read_bytes()).hexdigest()
    assert sel_sha == SEL_SHA, sel_sha
    sel = json.load(open(sel_path, encoding='utf-8'))
    puzzles24 = sel['summary']['puzzles']
    puz = frontier.load_puzzles(ROOT / 'data/puzzles.csv')
    base = frontier.read_bank(ROOT / 'submissions/local-verified-124126/candidate.csv', puz)
    pool_path = ROOT / 'data/wb_r73/pool.json'
    pool_sha = hashlib.sha256(pool_path.read_bytes()).hexdigest()
    assert pool_sha == POOL_SHA, pool_sha
    pool = json.load(open(pool_path, encoding='utf-8'))

    def H_of(pid, prog):
        vals = frontier.replay(puz[pid], prog)
        S = set(puz[pid]['start']); T = set(json.loads(puz[pid]['targets']))
        return frozenset(vals - S - T)

    U = {}
    for pid in puzzles24:
        u = set(H_of(pid, base[pid]))
        for prog in pool[pid]:
            u |= H_of(pid, prog)
        U[pid] = u
    HP_len = {pid: len(H_of(pid, base[pid])) for pid in puzzles24}
    L = {pid: len(base[pid]) for pid in puzzles24}

    files = sorted([p for p in (ROOT / 'data').glob('camp-gc*/results.txt')], key=lambda p: p.parent.name)
    file_meta = []
    cands = {pid: [] for pid in puzzles24}
    dup_legal = {pid: [] for pid in puzzles24}
    stat = {'records_total': 0, 'records_rel': 0, 'R_rel': 0, 'V_rel': 0,
            'R_replay_ok': 0, 'R_replay_fail': 0, 'R_clean': 0, 'R_dup': 0}
    for fp in files:
        raw = fp.read_bytes()
        file_meta.append({'file': str(fp.relative_to(ROOT)).replace('\\', '/'),
                          'sha256': hashlib.sha256(raw).hexdigest(), 'size': len(raw)})
        recs = parse_records(fp)
        for idx, (kind, pid, rest, lines) in enumerate(recs):
            stat['records_total'] += 1
            if pid not in cands:
                continue
            stat['records_rel'] += 1
            key = f'{fp.parent.name}#{idx:04d}'
            if kind == 'V':
                stat['V_rel'] += 1
                continue
            stat['R_rel'] += 1
            try:
                prog = []
                for ln in lines:
                    op, i, j, d = ln.split()
                    prog.append([op, int(i), int(j), int(d)])
                frontier.replay(puz[pid], prog)
            except Exception:
                stat['R_replay_fail'] += 1
                continue
            stat['R_replay_ok'] += 1
            h = H_of(pid, prog)
            clean = (len(prog) == len(h) + len(puz[pid]['goal']))
            if not clean:
                stat['R_dup'] += 1
                dup_legal[pid].append({'key': key, 'len': len(prog), 'H_size': len(h),
                                       'clean_formula': len(h) + len(puz[pid]['goal']),
                                       'program': prog})
                continue
            stat['R_clean'] += 1
            cands[pid].append({'key': key, 'len': len(prog), 'H': h, 'program': prog})

    out = {'sel_sha256': sel_sha, 'pool_sha256': pool_sha, 'base': 'submissions/local-verified-124126/candidate.csv',
           'files': file_meta, 'stat': stat, 'puzzles': {}}
    for pid in puzzles24:
        S = puz[pid]['start']
        T = set(json.loads(puz[pid]['targets']))
        Sset = set(S)
        M = max(1, HP_len[pid])
        best = {}
        for c in cands[pid]:
            h = c['H']
            if h not in best or (c['len'], c['key']) < (best[h]['len'], best[h]['key']):
                best[h] = c
        rows = []
        for h, c in best.items():
            HQ = sorted(h)
            reach, allowed, uses = rewrite.deletion_masks(S, Sset | T | set(HQ), HQ)
            ok = rewrite.survivors(T, reach, (1 << len(HQ)) - 1)
            required = {hq for j, hq in enumerate(HQ) if not ((ok >> j) & 1)}
            n = len(required - U[pid])
            bucket = 0 if 10 * n < M else 1 if 10 * n < 3 * M else 2
            rows.append({'key': c['key'], 'len': c['len'], 'n': n, 'M': M, 'bucket': bucket,
                         'H_size': len(HQ), 'required': len(required),
                         'H_sha16': hashlib.sha256(json.dumps(HQ).encode()).hexdigest()[:16],
                         'H': HQ, 'program': c['program']})
        rows.sort(key=lambda r: (r['len'], r['key']))
        A = rows[:3]
        B = []
        for b in (0, 1, 2):
            same = [r for r in rows if r['bucket'] == b]
            if same:
                B.append(min(same, key=lambda r: (r['len'], r['key'])))
        chosen = {id(r) for r in B}
        for r in rows:
            if len(B) >= 3:
                break
            if id(r) not in chosen:
                B.append(r)
                chosen.add(id(r))
        B_sorted = sorted(B, key=lambda r: (r['len'], r['key']))
        out['puzzles'][pid] = {
            'L': L[pid], 'M': HP_len[pid], 'U_size': len(U[pid]),
            'raw_R': len(cands[pid]), 'unique_H': len(rows),
            'dup_legal': [{'key': d['key'], 'len': d['len']} for d in dup_legal[pid]],
            'A': [{'key': r['key'], 'len': r['len'], 'n': r['n'], 'bucket': r['bucket'], 'H_sha16': r['H_sha16']} for r in A],
            'B': [{'key': r['key'], 'len': r['len'], 'n': r['n'], 'bucket': r['bucket'], 'H_sha16': r['H_sha16']} for r in B_sorted],
            'rows_top6': [{'key': r['key'], 'len': r['len'], 'n': r['n'], 'bucket': r['bucket'], 'H_sha16': r['H_sha16']} for r in rows[:6]],
            'rows': rows,
            'selected_diff': [r['key'] for r in A] != [r['key'] for r in B_sorted],
        }
    p = Path(a.out)
    p.parent.mkdir(parents=True, exist_ok=True)
    frozen = {'base_sha256': hashlib.sha256((ROOT / 'submissions/local-verified-124126/candidate.csv').read_bytes()).hexdigest(),
              'puzzles': {}}
    for pid in puzzles24:
        d = out['puzzles'][pid]
        frozen['puzzles'][pid] = {'L': d['L'], 'M': d['M'], 'U_size': d['U_size'],
                                  'rows': [{k: r[k] for k in ('key', 'len', 'n', 'bucket', 'H_sha16', 'H', 'program')} for r in d['rows']]}
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    fz = p.with_name('frozen_candidates_r74.json')
    with open(fz, 'w', encoding='utf-8') as f:
        json.dump(frozen, f, separators=(',', ':'))
    print('STAT', stat)
    print('FILES', len(files))
    for pid in puzzles24:
        d = out['puzzles'][pid]
        print(pid, 'L', d['L'], 'M', d['M'], 'U', d['U_size'], 'raw', d['raw_R'], 'uniq', d['unique_H'],
              'A', [(x['len'], x['n']) for x in d['A']], 'B', [(x['len'], x['n']) for x in d['B']], 'diff', d['selected_diff'])
    print('frozen sha256', hashlib.sha256(fz.read_bytes()).hexdigest())
    print('audit sha256', hashlib.sha256(p.read_bytes()).hexdigest())

if __name__ == '__main__':
    main()
