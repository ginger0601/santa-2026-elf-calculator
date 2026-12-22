"""Extend the R82b public program pool with valid programs from the R88 124112 frontier pull."""
import csv
import hashlib
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(r'D:\space\codex')
sys.path.insert(0, str(ROOT))
import frontier

F = ROOT / 'data' / 'wb_r88'
PUZ = frontier.load_puzzles(ROOT / 'data' / 'puzzles.csv')
BASE = ROOT / 'submissions' / 'local-verified-124118' / 'candidate.csv'
BANK = frontier.read_bank(BASE, PUZ)
BL = {k: len(v) for k, v in BANK.items()}


def parse_csv(path):
    out = []
    try:
        with open(path, encoding='utf-8-sig', newline='', errors='replace') as f:
            r = csv.reader(f)
            try:
                h = next(r)
            except StopIteration:
                return out
            lh = [x.strip().lower() for x in h]
            if 'id' not in lh:
                return out
            cols = [i for i, c in enumerate(h) if c.strip().lower() in ('program', 'program_after', 'prog0', 'prog1')]
            if not cols:
                return out
            ii = lh.index('id')
            for row in r:
                if len(row) <= ii:
                    continue
                pid = row[ii].strip()
                if pid not in PUZ:
                    continue
                for ci in cols:
                    if ci < len(row) and row[ci].strip():
                        out.append((pid, row[ci].strip()))
    except Exception:
        pass
    return out


def check_chunk(item):
    pid, ps = item
    try:
        prog = json.loads(ps)
    except Exception:
        return pid, None, False
    if not isinstance(prog, list):
        return pid, None, False
    try:
        frontier.replay(PUZ[pid], prog)
    except Exception:
        return pid, None, False
    return pid, json.dumps(prog, separators=(',', ':')), len(prog) < BL[pid]


def main():
    t0 = time.time()
    old = json.load(open(ROOT / 'data' / 'wb_r82b' / 'pool.json', encoding='utf-8'))
    pool = {k: list(v) for k, v in old.items()}
    for k in PUZ:
        pool.setdefault(k, [])
    seen = {k: {json.dumps(p, separators=(',', ':')) for p in v} for k, v in pool.items()}
    before = sum(len(v) for v in pool.values())
    raw = []
    nfiles = 0
    for sub in ('kernels', 'datasets'):
        for dp, dn, fn in os.walk(F / sub):
            for f in fn:
                if f.lower().endswith('.csv'):
                    p = os.path.join(dp, f)
                    if os.path.getsize(p) >= 400:
                        nfiles += 1
                        raw.extend(parse_csv(p))
    print('files', nfiles, 'raw pairs', len(raw), flush=True)
    uniq = {}
    for pid, ps in raw:
        if ps not in seen[pid] and (pid, ps) not in uniq:
            uniq[(pid, ps)] = None
    added = 0
    jwins = {}
    with Pool(16) as p:
        for pid, s, iswin in p.imap_unordered(check_chunk, list(uniq.keys()), chunksize=8):
            if s is None:
                continue
            if s not in seen[pid]:
                seen[pid].add(s)
                pool[pid].append(json.loads(s))
                added += 1
                if iswin:
                    cur = jwins.get(pid)
                    if cur is None or len(s) < len(cur):
                        jwins[pid] = s
    outp = F / 'pool.json'
    outp.write_text(json.dumps(pool, separators=(',', ':')), encoding='utf-8')
    total = sum(len(v) for v in pool.values())
    print('before', before, 'after', total, 'added', added, 'elapsed', round(time.time() - t0, 2),
          'sha256', hashlib.sha256(outp.read_bytes()).hexdigest(), flush=True)
    print('pool wins', len(jwins), {k: (BL[k], len(v)) for k, v in list(jwins.items())[:20]}, flush=True)
    if jwins:
        with (F / 'patch_pool.csv').open('w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['id', 'program'])
            for pid in sorted(jwins):
                w.writerow([pid, jwins[pid]])


if __name__ == '__main__':
    main()
