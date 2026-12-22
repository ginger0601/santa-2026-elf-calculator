import base64, gzip, lzma, json, pathlib
SRC = pathlib.Path('D:/space/codex/data/gpu-kernel-wb01/src')
OUT = pathlib.Path('D:/space/codex/data/gpu-kernel-wb02')
base_csv = pathlib.Path('D:/space/codex/submissions/local-verified-124117/candidate.csv').read_bytes()

def gz(b): return base64.b64encode(gzip.compress(b, 9)).decode()
blob = {
 'BASE_B64': base64.b64encode(lzma.compress(base_csv, preset=6)).decode(),
 'HPP_B64': gz((SRC/'gpjw_engine_ts.hpp').read_bytes()),
 'PRHO_B64': gz((SRC/'gpu_prho_surgeon.cu').read_bytes()),
 'POL_B64': gz((SRC/'polaris_gpu.cu').read_bytes()),
 'TRI_B64': gz((SRC/'triwalk.cpp').read_bytes()),
}
code = r'''# Santa 2026 | DSH R84 private GPU kernel 02
# GPU engines reused with attribution (Apache 2.0, public Kaggle open-source):
#   - polaris_gpu.cu / gpu_prho_surgeon.cu / gpjw_engine_ts.hpp  (POLARIS, Apache 2.0)
#   - triwalk.cpp (triwalk annealer by goodpjw2008)
# Local baseline: DSH local-verified 124117 (not submitted to Kaggle; local-only run).
import base64, gzip, lzma, json, os, subprocess, sys, time, csv, pathlib, shutil
T0 = time.time()
W = pathlib.Path('/kaggle/working'); W.mkdir(parents=True, exist_ok=True)
SRC = W / 'src'; SRC.mkdir(exist_ok=True)
csv.field_size_limit(10**9)
def log(*a): print('[%6.1fs]' % (time.time()-T0), *a, flush=True)

BLOBS = __BLOBS__
(SRC/'baseline.csv').write_bytes(lzma.decompress(base64.b64decode(BLOBS['BASE_B64'])))
for fn, key in [('gpjw_engine_ts.hpp','HPP_B64'),('gpu_prho_surgeon.cu','PRHO_B64'),('polaris_gpu.cu','POL_B64'),('triwalk.cpp','TRI_B64')]:
    (SRC/fn).write_bytes(gzip.decompress(base64.b64decode(BLOBS[key])))
log('sources written', {p.name: p.stat().st_size for p in SRC.iterdir()})

# ---- puzzles ----
pz_path = None
for p in pathlib.Path('/kaggle/input').rglob('puzzles.csv'):
    if 'practice' in p.name.lower(): continue
    pz_path = p; break
if pz_path is None:
    for p in pathlib.Path('/kaggle/input').rglob('*.csv'):
        try:
            with p.open(encoding='utf-8-sig', newline='') as f:
                h = next(csv.reader(f))
            if h == ['id','starting_values','targets','value_limit','registers']:
                pz_path = p; break
        except Exception: pass
log('puzzles path', pz_path)
PUZ = {}
with pz_path.open(encoding='utf-8-sig', newline='') as f:
    for r in csv.DictReader(f):
        PUZ[r['id']] = {'starts': json.loads(r['starting_values']), 'targets': json.loads(r['targets']),
                        'limit': int(r['value_limit']), 'regs': int(r['registers'])}
BASE = {}
with (SRC/'baseline.csv').open(encoding='utf-8', newline='') as f:
    for r in csv.DictReader(f):
        BASE[r['id']] = json.loads(r['program'])
log('puzzles', len(PUZ), 'baseline', len(BASE), 'sum', sum(len(v) for v in BASE.values()))

def replay_ok(pid, prog):
    pz = PUZ[pid]
    if not isinstance(prog, list) or len(prog) > 4096: return False
    regs = [None]*48
    starts = pz['starts']; lim = pz['limit']
    if len(starts) > 48: return False
    for i, v in enumerate(starts):
        if not isinstance(v, int) or v <= 0 or v > lim: return False
        regs[i] = v
    seen = set(starts)
    for ins in prog:
        if not isinstance(ins, list) or len(ins) != 4: return False
        op, i, j, d = ins
        if op not in ('+','-','*','/'): return False
        if not all(isinstance(x, int) and not isinstance(x, bool) and 0 <= x < 48 for x in (i, j, d)): return False
        a, b = regs[i], regs[j]
        if a is None or b is None: return False
        if op == '+': r = a + b
        elif op == '-':
            if a <= b: return False
            r = a - b
        elif op == '*': r = a * b
        else:
            if b == 0 or a % b != 0: return False
            r = a // b
        if r <= 0 or r > lim: return False
        regs[d] = r; seen.add(r)
    return set(pz['targets']).issubset(seen)

def pfmt_text(pid, prog):
    pz = PUZ[pid]; st = pz['starts']; tg = pz['targets']
    s = []
    s.append('P %s %d' % (pid, len(st)))
    s.append(' '.join(map(str, st)))
    s.append(str(len(tg)))
    s.append(' '.join(map(str, tg)))
    s.append('%d 48 %d' % (pz['limit'], len(prog)))
    s += ['%s %d %d %d' % (x[0], x[1], x[2], x[3]) for x in prog]
    return '\n'.join(s) + '\n'

def parse_blocks(text):
    lines = text.splitlines(); k = 0; out = {}
    while k < len(lines):
        parts = lines[k].split()
        if len(parts) >= 4 and parts[0] in ('R','V'):
            pid = parts[1]
            try: n = int(parts[3])
            except Exception: k += 1; continue
            if k + n >= len(lines): break
            prog = []; ok = True
            for t in range(k+1, k+1+n):
                r = lines[t].split()
                if len(r) != 4: ok = False; break
                try: prog.append([r[0], int(r[1]), int(r[2]), int(r[3])])
                except Exception: ok = False; break
            if ok and pid in BASE:
                best = out.get(pid)
                if best is None or len(prog) < len(best): out[pid] = prog
            k += n + 1
        else:
            k += 1
    return out

# ---- GPU detection ----
gpu_info = ''
try:
    gpu_info = subprocess.check_output(['nvidia-smi','--query-gpu=name,compute_cap','--format=csv,noheader'], text=True).strip()
except Exception as e:
    gpu_info = 'NO_GPU ' + str(e)[:200]
log('gpu:', gpu_info.replace('\n',' | '))
cc = None
if gpu_info and not gpu_info.startswith('NO_GPU'):
    try: cc = gpu_info.splitlines()[0].split(',')[-1].strip().replace('.','')
    except Exception: cc = None
sm_arch = 'sm_' + (cc or '75')
try:
    ngpu = len([l for l in subprocess.check_output(['nvidia-smi','-L'], text=True).splitlines() if l.strip()])
except Exception: ngpu = 1

summary = {'t0': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'gpu': gpu_info, 'ngpu': ngpu,
           'base_sum': sum(len(v) for v in BASE.values()), 'phases': {}, 'errors': [], 'wins': {}}

def compile_cu(name, src, out):
    cmd = ['nvcc','-O3','-arch='+sm_arch,'-std=c++20','-Xcompiler','-fopenmp','-I'+str(SRC), str(SRC/src), '-o', str(W/out)]
    t = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        ok = r.returncode == 0
        if not ok:
            summary['errors'].append({'step':'compile '+name, 'rc':r.returncode, 'stderr': r.stderr[-2000:]})
    except Exception as e:
        ok = False; summary['errors'].append({'step':'compile '+name, 'stderr': str(e)[:500]})
    log('compile', name, 'ok=', ok, 'dt=%.1f' % (time.time()-t))
    return ok

compile_cu('prho', 'gpu_prho_surgeon.cu', 'prho_bin')
compile_cu('polaris', 'polaris_gpu.cu', 'polaris_bin')
tri_ok = False
try:
    r = subprocess.run(['g++','-O3','-march=native','-std=c++17','-pthread','-o',str(W/'triwalk_bin'), str(SRC/'triwalk.cpp')], capture_output=True, text=True, timeout=300)
    tri_ok = r.returncode == 0
    if not tri_ok: summary['errors'].append({'step':'compile triwalk','rc':r.returncode,'stderr':r.stderr[-2000:]})
except Exception as e:
    summary['errors'].append({'step':'compile triwalk','stderr':str(e)[:500]})
log('compile triwalk ok=', tri_ok)

def run_phase(name, fn):
    t = time.time()
    try:
        rec = fn()
    except Exception as e:
        rec = {'status': 'error', 'err': str(e)[:500]}
    rec['elapsed_s'] = round(time.time()-t, 1)
    summary['phases'][name] = rec
    log('phase', name, json.dumps({k:v for k,v in rec.items() if k not in ('win_list','wins')})[:1200])
    return rec

def phase_prho():
    if not (W/'prho_bin').exists(): return {'status':'no_binary'}
    in_path = W/'all_1000.pfmt'
    with in_path.open('w', encoding='utf-8') as f:
        for pid in sorted(BASE): f.write(pfmt_text(pid, BASE[pid]))
    out_path = W/'prho_out.r'; vset = W/'prho_vset.txt'
    cmd = [str(W/'prho_bin'), '--in', str(in_path), '--out', str(out_path), '--vset', str(vset),
           '--min-mffc','5','--max-mffc','20','--internal','1','--threads','4','--gpu','0']
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
    (W/'prho_stderr.txt').write_text(r.stderr[-20000:], encoding='utf-8')
    txt = out_path.read_text(encoding='utf-8', errors='replace') if out_path.exists() else ''
    blocks = parse_blocks(txt)
    wins = []
    for pid, prog in blocks.items():
        if replay_ok(pid, prog) and len(prog) < len(BASE[pid]):
            wins.append({'id': pid, 'old': len(BASE[pid]), 'new': len(prog), 'program': prog, 'engine': 'prho_gpu_cones'})
    return {'status':'ok' if r.returncode==0 else 'rc%d'%r.returncode, 'rc': r.returncode, 'blocks': len(blocks),
            'wins': len(wins), 'gain': sum(w['old']-w['new'] for w in wins), 'win_list': wins,
            'stderr_tail': r.stderr[-800:]}

rec = {'status': 'skipped_0win_line', 'wins': 0, 'win_list': []}  # R42 PRho 0-win line not repeated
for w in rec.get('win_list', []):
    summary['wins'].setdefault(w['id'], []).append(w)

POL_IDS = ['scored_0992','scored_0993','scored_0117','scored_0508','scored_0580','scored_0494','scored_0204','scored_0729','scored_0581','scored_0848','scored_0781','scored_0840']
POL_SECS = int(os.environ.get('POL_SECS', '600'))
POL_CHAINS = int(os.environ.get('POL_CHAINS', '3'))

def phase_polaris():
    if not (W/'polaris_bin').exists(): return {'status':'no_binary'}
    groups = [POL_IDS[i::2] for i in range(2)]
    procs = []
    for gi, ids in enumerate(groups):
        inp = W/('pol_in_%d.pfmt' % gi)
        with inp.open('w', encoding='utf-8') as f:
            for pid in ids:
                if pid in BASE: f.write(pfmt_text(pid, BASE[pid]))
        env = dict(os.environ)
        env['CUDA_VISIBLE_DEVICES'] = str(gi if gi < max(1, ngpu) else 0)
        outp = W/('pol_out_%d.r' % gi)
        cmd = [str(W/'polaris_bin'), '--in', str(inp), '--out', str(outp), '--vset', str(W/('pol_vset_%d.txt' % gi)),
               '--time', str(POL_SECS), '--chains', str(POL_CHAINS), '--seed', str(9001 + gi)]
        logf = open(W/('pol_log_%d.txt' % gi), 'w', encoding='utf-8')
        p = subprocess.Popen(cmd, stdout=logf, stderr=subprocess.STDOUT, env=env, text=True)
        procs.append((gi, p, outp, logf, ids))
    res = {'groups': [], 'wins': [], 'gain': 0, 'blocks': 0}
    for gi, p, outp, logf, ids in procs:
        try:
            rc = p.wait(timeout=POL_SECS * len(ids) * 3 + 600)
        except Exception as e:
            p.kill(); rc = 'timeout'
        logf.close()
        txt = outp.read_text(encoding='utf-8', errors='replace') if outp.exists() else ''
        blocks = parse_blocks(txt)
        wl = []
        for pid, prog in blocks.items():
            if replay_ok(pid, prog) and len(prog) < len(BASE[pid]):
                wl.append({'id': pid, 'old': len(BASE[pid]), 'new': len(prog), 'program': prog, 'engine': 'polaris_gpu_horner3'})
        res['groups'].append({'group': gi, 'ids': ids, 'rc': rc, 'blocks': len(blocks), 'wins': len(wl),
                              'blocks_ids': {k: len(v) for k, v in blocks.items()}})
        res['blocks'] += len(blocks); res['wins'] += wl
    res['gain'] = sum(w['old']-w['new'] for w in res['wins'])
    res['status'] = 'ok'
    return res

rec = run_phase('polaris_gpu_top6_hintgap', phase_polaris)
for w in rec.get('wins', []):
    summary['wins'].setdefault(w['id'], []).append(w)

TRI_IDS = ['scored_0992','scored_0993','scored_0117','scored_0508']
TRI_SECS = int(os.environ.get('TRI_SECS', '600'))

def phase_triwalk():
    if not (W/'triwalk_bin').exists(): return {'status':'no_binary'}
    procs = []
    for i, pid in enumerate(TRI_IDS):
        if pid not in BASE: continue
        seed = 20261220 + i
        cmd = [str(W/'triwalk_bin'), '--time', str(TRI_SECS), '--seed', str(seed), '--cap','1','--T','0.2','--rb','0.6','--deep','0.1']
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        procs.append((pid, seed, p))
    res = {'jobs': [], 'wins': [], 'gain': 0, 'blocks': 0}
    for pid, seed, p in procs:
        try:
            out, err = p.communicate(input=pfmt_text(pid, BASE[pid]), timeout=TRI_SECS * 3 + 120)
        except Exception as e:
            p.kill(); out, err = '', str(e)
        blocks = parse_blocks(out or '')
        wl = []
        for qid, prog in blocks.items():
            if replay_ok(qid, prog) and len(prog) < len(BASE[qid]):
                wl.append({'id': qid, 'old': len(BASE[qid]), 'new': len(prog), 'program': prog, 'engine': 'triwalk_long'})
        (W/('tri_%s.out' % pid)).write_text((out or '')[-200000:], encoding='utf-8')
        (W/('tri_%s.err' % pid)).write_text((err or '')[-5000:], encoding='utf-8')
        res['jobs'].append({'id': pid, 'seed': seed, 'rc': p.returncode, 'blocks': len(blocks), 'blocks_lens': {k: len(v) for k,v in blocks.items()}})
        res['blocks'] += len(blocks); res['wins'] += wl
    res['gain'] = sum(w['old']-w['new'] for w in res['wins'])
    res['status'] = 'ok'
    return res

rec = run_phase('triwalk_long4', phase_triwalk)
for w in rec.get('wins', []):
    summary['wins'].setdefault(w['id'], []).append(w)

patch_rows = []
for pid, ws in summary['wins'].items():
    ws.sort(key=lambda w: len(w['program']))
    best = ws[0]
    if len(best['program']) < len(BASE[pid]):
        patch_rows.append((pid, best['old'], len(best['program']), best['engine'], best['program']))
patch_rows.sort()
with (W/'patch.csv').open('w', newline='', encoding='utf-8') as f:
    wr = csv.writer(f, lineterminator='\n'); wr.writerow(['id','program'])
    for pid, old, new, eng, prog in patch_rows:
        wr.writerow([pid, json.dumps(prog, separators=(',',':'))])
summary['total_wins'] = len(patch_rows)
summary['total_gain'] = sum(r[1]-r[2] for r in patch_rows)
summary['patch'] = [{'id':r[0],'old':r[1],'new':r[2],'engine':r[3]} for r in patch_rows]
summary['elapsed_s'] = round(time.time()-T0, 1)
(W/'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
log('DONE wins', summary['total_wins'], 'gain', summary['total_gain'], 'elapsed', summary['elapsed_s'])
'''
code = code.replace('__BLOBS__', json.dumps(blob))
(OUT/'kernel.py').write_text(code, encoding='utf-8')
meta = {
  "id": "jiangyunsheng0601/santa-2026-dsh-gpu-02",
  "title": "Santa 2026 DSH GPU 02",
  "code_file": "kernel.py",
  "language": "python",
  "kernel_type": "script",
  "is_private": True,
  "enable_gpu": True,
  "enable_internet": False,
  "dataset_sources": [],
  "competition_sources": ["santa-2026"],
  "kernel_sources": []
}
(OUT/'kernel-metadata.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
print('written', (OUT/'kernel.py').stat().st_size)
