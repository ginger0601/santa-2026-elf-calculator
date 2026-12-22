"""List new public Santa 2026 kernels/datasets since the R80 pull (wb_r80)."""
import csv
import datetime as dt
import json
import sys
import time
from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi

ROOT = Path(r'D:\space\codex\data')
OUT = ROOT / 'wb_r82'
CUTOFF = '2026-12-22 12:20:00'
api = KaggleApi()
for _ in range(5):
    try:
        api.authenticate()
        break
    except Exception as exc:  # noqa: BLE001
        print('auth retry', str(exc)[:100], flush=True)
        time.sleep(3)
else:
    raise SystemExit('auth failed')


def g(o, *names):
    for n in names:
        if hasattr(o, n):
            return getattr(o, n)
    return ''


def s(x):
    return str(x) if x is not None else ''


# old sets
old_k = set()
old_d = {}
for p in sorted(ROOT.glob('wb_r*/kernels.csv')):
    try:
        for r in csv.DictReader(open(p, encoding='utf-8')):
            old_k.add(r['ref'])
    except Exception:
        pass
for p in sorted(ROOT.glob('wb_r*/datasets.csv')):
    try:
        for r in csv.DictReader(open(p, encoding='utf-8')):
            old_d[r['ref']] = max(old_d.get(r['ref'], ''), r.get('lastUpdated', ''))
    except Exception:
        pass
print('old kernels', len(old_k), 'old datasets', len(old_d), flush=True)

ks = []
seen = set()
for page in range(1, 8):
    try:
        rows = api.kernels_list(competition='santa-2026', sort_by='dateRun', page_size=100, page=page) or []
    except Exception as exc:  # noqa: BLE001
        print('kernels page error', page, str(exc)[:100], flush=True)
        break
    if not rows:
        break
    stop = False
    for k in rows:
        ref = g(k, 'ref')
        if ref in seen:
            continue
        seen.add(ref)
        t = s(g(k, 'last_run_time', 'lastRunTime'))
        if t >= CUTOFF:
            if ref not in old_k:
                ks.append({'ref': ref, 'title': g(k, 'title'), 'author': g(k, 'author'),
                           'lastRunTime': t, 'totalVotes': g(k, 'total_votes', 'totalVotes')})
        else:
            stop = True
            break
    print('kernels page', page, len(rows), 'cum new', len(ks), 'stop', stop, flush=True)
    if stop:
        break

ds = []
seend = set()
for q in ['santa', 'santa 2026', 'elf calculator', 'santa-2026', 'elf']:
    for page in range(1, 5):
        try:
            rows = api.dataset_list(search=q, sort_by='updated', page=page) or []
        except Exception as exc:  # noqa: BLE001
            print('datasets page error', q, page, str(exc)[:100], flush=True)
            break
        if not rows:
            break
        for d in rows:
            ref = g(d, 'ref')
            if not ref or ref in seend:
                continue
            seend.add(ref)
            t = s(g(d, 'last_updated', 'lastUpdated'))
            if t >= CUTOFF and t > old_d.get(ref, ''):
                ds.append({'ref': ref, 'title': g(d, 'title'), 'size': g(d, 'total_bytes', 'totalBytes'),
                           'lastUpdated': t, 'downloadCount': g(d, 'download_count', 'downloadCount'),
                           'voteCount': g(d, 'vote_count', 'voteCount')})
                print('D', t, 'was', old_d.get(ref, ''), ref, g(d, 'title'), flush=True)
        if rows and len(rows) < 20:
            break

OUT.mkdir(parents=True, exist_ok=True)
if ks:
    with (OUT / 'kernels.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(ks[0]))
        w.writeheader(); w.writerows(ks)
if ds:
    with (OUT / 'datasets.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(ds[0]))
        w.writeheader(); w.writerows(ds)
(OUT / 'kernels.txt').write_text('\n'.join(r['ref'] for r in ks) + '\n', encoding='utf-8')
(OUT / 'datasets.txt').write_text('\n'.join(r['ref'] for r in ds) + '\n', encoding='utf-8')
print('TOTAL new kernels', len(ks), 'datasets', len(ds), flush=True)
for r in ks:
    print('K', r['lastRunTime'], r['ref'], '|', r['title'])
for r in ds:
    print('D', r['lastUpdated'], r['ref'], '|', r['title'])
