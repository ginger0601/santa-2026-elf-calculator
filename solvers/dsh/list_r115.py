"""Corrected frontier poll: compare lastRunTime/lastUpdated, not just ref presence.

R82's list script skipped kernels that already existed in an earlier wb_r* list
even when their lastRunTime advanced.  This script selects every ref whose
time is newer than the max known time in all previous listings (including
wb_r82) and >= 2026-12-22 12:20 UTC (R80 pull boundary).
"""
import csv
import sys
import time
from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi

ROOT = Path(r'D:\space\codex\data')
OUT = ROOT / 'wb_r115'
CUTOFF = '2026-12-25 16:06:00'
api = KaggleApi()
for _ in range(5):
    try:
        api.authenticate(); break
    except Exception as exc:  # noqa: BLE001
        print('auth retry', str(exc)[:80], flush=True); time.sleep(3)

oldk = {}
for p in sorted(ROOT.glob('wb_r*/kernels.csv')):
    try:
        for r in csv.DictReader(open(p, encoding='utf-8')):
            ref = r.get('ref')
            t = r.get('lastRunTime', '')
            if ref and t and t > oldk.get(ref, ''):
                oldk[ref] = t
    except Exception:
        pass
oldd = {}
for p in sorted(ROOT.glob('wb_r*/datasets.csv')):
    try:
        for r in csv.DictReader(open(p, encoding='utf-8')):
            ref = r.get('ref')
            t = r.get('lastUpdated', '')
            if ref and t and t > oldd.get(ref, ''):
                oldd[ref] = t
    except Exception:
        pass
print('known kernels', len(oldk), 'known datasets', len(oldd), flush=True)

ks = []
seen = set()
for page in range(1, 8):
    rows = api.kernels_list(competition='santa-2026', sort_by='dateRun', page_size=100, page=page) or []
    if not rows:
        break
    stop = False
    for k in rows:
        ref = k.ref
        if ref in seen:
            continue
        seen.add(ref)
        t = str(k.last_run_time)
        if t < CUTOFF:
            stop = True
            break
        if t > oldk.get(ref, ''):
            ks.append({'ref': ref, 'title': k.title, 'author': k.author,
                       'lastRunTime': t, 'totalVotes': getattr(k, 'total_votes', ''),
                       'prevKnown': oldk.get(ref, '')})
    print('page', page, 'rows', len(rows), 'selected', len(ks), 'stop', stop, flush=True)
    if stop:
        break

ds = []
seend = set()
for q in ['santa', 'santa 2026', 'elf calculator', 'santa-2026', 'elf']:
    for page in range(1, 5):
        try:
            rows = api.dataset_list(search=q, sort_by='updated', page=page) or []
        except Exception as exc:  # noqa: BLE001
            print('dataset error', q, page, str(exc)[:80], flush=True); break
        if not rows:
            break
        for d in rows:
            ref = d.ref
            if not ref or ref in seend:
                continue
            seend.add(ref)
            t = str(d.last_updated)
            if t >= CUTOFF and t > oldd.get(ref, ''):
                ds.append({'ref': ref, 'title': d.title, 'size': getattr(d, 'total_bytes', ''),
                           'lastUpdated': t, 'downloadCount': getattr(d, 'download_count', ''),
                           'voteCount': getattr(d, 'vote_count', ''), 'prevKnown': oldd.get(ref, '')})
        if rows and len(rows) < 20:
            break

OUT.mkdir(parents=True, exist_ok=True)
if ks:
    with (OUT / 'kernels.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(ks[0])); w.writeheader(); w.writerows(ks)
if ds:
    with (OUT / 'datasets.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(ds[0])); w.writeheader(); w.writerows(ds)
(OUT / 'kernels.txt').write_text('\n'.join(r['ref'] for r in ks) + ('\n' if ks else ''), encoding='utf-8')
(OUT / 'datasets.txt').write_text('\n'.join(r['ref'] for r in ds) + ('\n' if ds else ''), encoding='utf-8')
print('TOTAL selected kernels', len(ks), 'datasets', len(ds), flush=True)
for r in ks:
    print('K', r['lastRunTime'], 'prev', r['prevKnown'], r['ref'], '|', r['title'])
for r in ds:
    print('D', r['lastUpdated'], 'prev', r['prevKnown'], r['ref'], '|', r['title'])
