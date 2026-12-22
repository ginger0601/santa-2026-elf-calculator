"""Version-archaeology scan over local Santa CSV corpus against 124118.

Usage:
  python scan_arch_r82.py --mode arch     # all data/*.csv excluding wb_r82
  python scan_arch_r82.py --mode new      # only data/wb_r82
  python scan_arch_r82.py --mode all
Writes result JSON under data/wb_r82/ (arch_old.json / arch_new.json / arch_all.json).
"""
import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path
from multiprocessing import Pool

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
DATA = Path(r'D:\space\codex\data')
OUT = DATA / 'wb_r82'
BASE = REPO / 'submissions' / 'local-verified-124118' / 'candidate.csv'
sys.path.insert(0, str(REPO))
import frontier  # noqa: E402

_BEST = None


def _init():
    global _BEST
    if _BEST is None:
        pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
        b = frontier.read_bank(BASE, pz)
        _BEST = {k: len(v) for k, v in b.items()}


def _prog_cols(header):
    out = []
    for c in header or []:
        lc = c.strip().lower()
        if lc in ('program', 'program_after', 'prog0', 'prog1') or 'program' in lc:
            out.append(c)
    return out


def scan_file(path):
    _init()
    best = _BEST
    from pathlib import Path as P
    wins = {}
    rows = 0
    try:
        p = P(path)
        if p.stat().st_size < 1024:
            return None
        with p.open(encoding='utf-8-sig', newline='', errors='replace') as f:
            r = csv.reader(f)
            try:
                h = next(r)
            except StopIteration:
                return None
            lh = [x.strip().lower() for x in h]
            if 'id' not in lh:
                return None
            ii = lh.index('id')
            cols = [h.index(c) for c in _prog_cols(h) if c != 'id']
            if not cols:
                return None
            for row in r:
                if len(row) <= ii:
                    continue
                pid = row[ii].strip()
                if pid not in best:
                    continue
                rows += 1
                for ci in cols:
                    if ci >= len(row):
                        continue
                    ps = row[ci].strip()
                    if not ps or len(ps) < 4:
                        continue
                    est = ps.count('[') - 1
                    if est < 0 or est >= best[pid]:
                        continue
                    try:
                        prog = json.loads(ps)
                    except Exception:
                        continue
                    L = len(prog)
                    if L >= best[pid]:
                        continue
                    # Keep the shortest candidate per puzzle in this file (columns/rows vary).
                    old = wins.get(pid)
                    if old is None or L < old[0]:
                        wins[pid] = (L, str(path), ci, ps)
    except Exception:
        return None
    return (str(path), wins, rows)


_PZ = None


def pz_global():
    global _PZ
    if _PZ is None:
        _PZ = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    return _PZ


def replay_ok(pid, ps):
    global _PZ
    if _PZ is None:
        _PZ = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    try:
        frontier.replay(_PZ[pid], json.loads(ps))
        return True
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['arch', 'new', 'all'], default='arch')
    ap.add_argument('--workers', type=int, default=20)
    ap.add_argument('--out', default=None)
    args = ap.parse_args()
    files = []
    for dp, dn, fn in os.walk(DATA):
        for f in fn:
            if not f.lower().endswith('.csv'):
                continue
            p = os.path.join(dp, f)
            parts = os.path.normpath(p).split(os.sep)
            isnew = any(x in ('wb_r82', 'wb_r82b') for x in parts)
            if args.mode == 'arch' and isnew:
                continue
            if args.mode == 'new' and not isnew:
                continue
            try:
                if os.path.getsize(p) >= 1024:
                    files.append(p)
            except OSError:
                pass
    print('files', len(files), 'mode', args.mode, flush=True)
    _init()
    t0 = time.time()
    out = {}
    cand_files = 0
    rows = 0
    with Pool(args.workers) as pool:
        for i, res in enumerate(pool.imap_unordered(scan_file, files, chunksize=8)):
            if res is None:
                continue
            path, wins, rn = res
            if rn:
                cand_files += 1
                rows += rn
            if wins:
                print('RAWHIT', path, [(k, v[0]) for k, v in wins.items()], flush=True)
                for pid, (L, f, ci, ps) in wins.items():
                    if not replay_ok(pid, ps):
                        continue
                    old = out.get(pid)
                    if old is None or L < old['new']:
                        out[pid] = {'old': _BEST[pid], 'new': L, 'file': f, 'col': ci, 'program': json.loads(ps)}
            if (i + 1) % 500 == 0:
                print('progress', i + 1, 'hits', len(out), 'elapsed', round(time.time() - t0, 1), flush=True)
    elapsed = round(time.time() - t0, 1)
    dest = Path(args.out) if args.out else OUT / f'arch_{args.mode}.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps({
        'base': str(BASE), 'mode': args.mode, 'files': len(files),
        'candidate_files': cand_files, 'rows': rows,
        'wins': out, 'elapsed': elapsed,
    }, indent=1), encoding='utf-8')
    print('DONE files', len(files), 'candfiles', cand_files, 'rows', rows,
          'wins', len(out), 'gain', sum(v['old'] - v['new'] for v in out.values()),
          'elapsed', elapsed, '->', dest, flush=True)
    for pid in sorted(out):
        v = out[pid]
        print('WIN', pid, v['old'], '->', v['new'], v['file'], v['col'], flush=True)


if __name__ == '__main__':
    main()
