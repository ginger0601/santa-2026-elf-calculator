"""R129 analyzer refresh (DSH frontier poll round).

Inputs are local: 124118 candidate, previous 124122 regwall, four public hint tables.
Outputs: data/regwall_wb123246.json + data/hints_merged_wb123246.json under
D:/space/codex/data, and refreshed work/ tables in the git workspace repo.
"""
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

LOCAL = Path(r'D:\space\codex')
REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
sys.path.insert(0, str(REPO))
import frontier  # noqa: E402

BEST = REPO / 'submissions' / 'local-verified-123246' / 'candidate.csv'
OLD_REGWALL = LOCAL / 'data' / 'regwall_wb123514.json'
PREV_TOTAL = 123514
NEW_TOTAL = 123246
LATEST_REF = '60824894'
SHA = hashlib.sha256(BEST.read_bytes()).hexdigest()
assert SHA == '5b01fefde81869ba46dfc0fa79081bf14b73b2c1c439a0cf44cfbca89516ab63', SHA

puz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
bank = frontier.read_bank(BEST, puz)
assert sum(len(p) for p in bank.values()) == NEW_TOTAL

# ---------- hint sources ----------
def load_len(path, col):
    out = {}
    for r in csv.DictReader(open(path, encoding='utf-8')):
        v = (r.get(col) or '').strip()
        if v:
            out[r['id']] = int(float(v))
    return out


hint_paths = {
    'hints_all': (LOCAL / 'data/watch/hints_all.csv', 'reported_min'),
    'liuzewen123': (LOCAL / 'data/pull_0419/datasets/liuzewen123_santa-2026-lengths-124053/lengths.csv', 'length'),
    'mfurkanyumsak': (LOCAL / 'data/wb_r59/datasets/mfurkanyumsak__santa-2026-lengths-124138/extracted/lengths.csv', 'length'),
    'tuncaymamedov': (LOCAL / 'data/wb_r59/datasets/tuncaymamedov__santa-2026-lengths-tuncaymamedov/extracted/lengths.csv', 'length'),
}
L = {k: len(v) for k, v in bank.items()}
files = [(name, load_len(path, col)) for name, (path, col) in hint_paths.items()]
inc_stats = {}
merged = dict(L)
for name, h in files:
    imp = sum(1 for pid, l in L.items() if h.get(pid, l) < l)
    tot = sum(l - h[pid] for pid, l in L.items() if h.get(pid, l) < l)
    inc = [pid for pid in L if min(merged[pid], h.get(pid, merged[pid])) < merged[pid]]
    inct = sum(merged[pid] - h[pid] for pid in L if pid in h and h[pid] < merged[pid])
    inc_stats[name] = {'rows': len(h), 'in_puzzle': sum(1 for pid in L if pid in h),
                       'standalone_puzzles': imp, 'standalone_gap': tot,
                       'incremental_puzzles': len(inc), 'incremental_gap': inct}
    for pid in L:
        merged[pid] = min(merged[pid], h.get(pid, merged[pid]))
gap = {pid: L[pid] - merged[pid] for pid in L}
gsum = sum(gap.values())
gn = sum(1 for g in gap.values() if g > 0)
print('hint sources', inc_stats)
print('merged', gn, gsum, sorted(Counter(gap.values()).items()))
for pid in ['scored_0989', 'scored_0176', 'scored_0224', 'scored_0299', 'scored_0839', 'scored_0861']:
    print('hint', pid, 'L', L[pid], 'merged', merged[pid], 'gap', gap[pid])
json.dump({'base': NEW_TOTAL, 'base_sha256': SHA, 'merged': merged, 'gap': gap, 'sources': inc_stats},
          open(LOCAL / 'data/hints_merged_wb123246.json', 'w', encoding='utf-8'), indent=1)

# ---------- peak_live / regwall ----------
old = json.load(open(OLD_REGWALL, encoding='utf-8'))
old_by_id = {r['id']: r for r in old['all']}
new_all = []
mismatch = []
for pid in sorted(puz):
    prog = bank[pid]
    pk = frontier.peak_live(prog)
    o = old_by_id[pid]
    if pk != o['peak_live']:
        mismatch.append({'id': pid, 'old_peak': o['peak_live'], 'new_peak': pk})
    new_all.append({'id': pid, 'len': len(prog), 'peak_live': pk,
                    'n_start': o['n_start'], 'n_target': o['n_target']})
hist = Counter((r['peak_live'] // 4) * 4 for r in new_all)
wall = sum(1 for r in new_all if r['peak_live'] == 48)
near = sum(1 for r in new_all if r['peak_live'] >= 44)
changed = [{'id': r['id'], 'old_len': old_by_id[r['id']]['len'], 'new_len': r['len'],
            'old_peak': old_by_id[r['id']]['peak_live'], 'new_peak': r['peak_live']}
           for r in new_all
           if old_by_id[r['id']]['len'] != r['len'] or old_by_id[r['id']]['peak_live'] != r['peak_live']]
rw = {
    'base_total': NEW_TOTAL, 'base_sha256': SHA, 'n': len(new_all),
    'max_peak_live': max(r['peak_live'] for r in new_all),
    'wall_ge48': wall, 'near_ge44': near,
    'hist_by4': {str(k): v for k, v in sorted(hist.items())},
    'top20': sorted(new_all, key=lambda r: (-r['len'], r['id']))[:20],
    'all': new_all, 'mismatch_vs_frontier': len(mismatch), 'mismatch_detail': mismatch,
    f'changed_vs_{PREV_TOTAL}': changed,
}
(LOCAL / 'data/regwall_wb123246.json').write_text(json.dumps(rw, indent=1), encoding='utf-8')
print('wall', wall, 'near', near, 'mismatch', len(mismatch))
print('changed', changed)

# ---------- routing table ----------
sm = {r['id']: r for r in json.load(open(LOCAL / 'data/smooth_pollard_wb1128.json', encoding='utf-8'))['all']}
routes = {}
rows = []
for r in new_all:
    pid = r['id']
    s = sm.get(pid, {})
    ratio = round(s.get('smooth1000', 0) / s['goals'], 3) if s.get('goals') else None
    if r['peak_live'] >= 48:
        route = '窗口合成/精确打包（寄存器墙）'
    elif ratio is not None and ratio >= 0.5:
        route = '光滑数/Pollard-Rho（乘法侧）'
    else:
        route = 'gc/triwalk 长预算 + 窗口改写'
    routes[pid] = route
    rows.append((pid, r['len'], r['peak_live'], 'Y' if r['peak_live'] >= 48 else '',
                 f"{s.get('smooth1000', '?')}/{s.get('goals', '?')}", route))
cnt = Counter(routes.values())
chg_txt = '、'.join(f"{c['id']} {c['old_len']}→{c['new_len']}（peak {c['old_peak']}→{c['new_peak']}）" for c in changed) or '无'
hdr = f"""# Santa 2026 逐题算法路由表（Portfolio，基于本地验证 {NEW_TOTAL:,}）

> 来源：`data/regwall_wb123246.json`（以 {NEW_TOTAL:,} 程序逐题重算 `frontier.peak_live`，1000 题；基线 `submissions/local-verified-123246/candidate.csv`，SHA-256 `{SHA}`）+ `data/smooth_pollard_wb1128.json`（目标光滑度/Pollard-Rho 可分解审计）。
> 说明：路由是「建议主攻算法」，暂不含每题实际胜出算法归属（逐题 provenance 见 `work/TIER1_RECORDS.md` 三档全扫首档表）；本表仅作路由建议；R104/R105 已按 ginger 新规提交（最新 ref {LATEST_REF}={NEW_TOTAL:,}）。

刷新统计（基于 {NEW_TOTAL:,}；DSH R129）：max peak_live={rw['max_peak_live']}；**{wall} 题顶满 48（register-bound）**、**{near} 题 ≥44**；与 {PREV_TOTAL:,} 快照相比变化题：{chg_txt}，逐题明细见 `data/regwall_wb123246.json`。

| id | len | peak_live | register_wall | smooth1000/goals | route |
|---|---:|---:|---|---:|---|
"""
lines = [hdr.rstrip('\n')]
for pid, l, pk, w, smr, route in rows:
    lines.append(f"| {pid} | {l} | {pk} | {w} | {smr} | {route} |")
lines.append("")
lines.append(f"路由统计：共 1000 题；窗口合成/精确打包（寄存器墙，peak=48） {cnt['窗口合成/精确打包（寄存器墙）']} 题；"
             f"光滑数/Pollard-Rho（乘法侧，1000-光滑占比≥50%） {cnt['光滑数/Pollard-Rho（乘法侧）']} 题；"
             f"其余 {cnt['gc/triwalk 长预算 + 窗口改写']} 题为 gc/triwalk 长预算 + 窗口改写。")
(REPO / 'work/PER_PUZZLE_ROUTING.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('routing', dict(cnt))

# ---------- tier1 table ----------
t1 = {r['id']: r for r in csv.DictReader(open(LOCAL / 'data/tier1-wb1218/tier1_records.csv', encoding='utf-8'))}
feat = {f['id']: f for f in json.load(open(LOCAL / 'data/tier1-wb1218/features.json', encoding='utf-8'))['features']}
algos = ['gc', 'triwalk', 'grasp', 'cpsat_cg', 'radix_hub', 'rewrite', 'splice', 'peephole2']
out = ["# Santa 2026 三档全扫 · 首档逐题算法台账（1000 题 × 8 算法）", "",
       f"> 刷新口径（DSH R129）：算法列保留首档原始运行记录（父版本 124,177，预算 3s/题/算法，首档原始记录全部本地运行；最新结果已按新规提交 ref {LATEST_REF}={NEW_TOTAL:,}）；`当前长度`/`peak_live` 已按本地验证最佳 **{NEW_TOTAL:,}**（`submissions/local-verified-123246/candidate.csv`，SHA-256 `{SHA}`）刷新；`merged_hint_gap` 为四源合并提示差（2026-12-22 DSH 重算，0989 已按 74→74 修正为 0）。",
       "> 列含义：算法列写该算法返回状态，等长/更长/胜出时括号内为返回长度；`最佳算法` 为该题在首档 8 算法中与当前等长或更短的最短者（首档 0 题变短，虚拟最佳总量 124,177）。", "",
       "| id | 当前长度 | peak_live | hint_gap | merged_hint_gap | " + " | ".join(algos) + " | 最佳算法 |",
       "|---|---:|---:|---:|---:|" + "---|" * len(algos) + "---|"]
stat = Counter()
for pid in sorted(t1):
    r = t1[pid]
    f = feat[pid]
    cells = []
    for a in algos:
        st = r.get(f'{a}_status') or 'missing'
        ln = r.get(f'{a}_len')
        stat[(a, st)] += 1
        cells.append(st + (f"({ln})" if ln not in (None, '', 'None') and st in ('win', 'tie', 'longer') else ''))
    out.append(f"| {pid} | {len(bank[pid])} | {frontier.peak_live(bank[pid])} | {f['hint_gap']} | {gap.get(pid, 0)} | " + " | ".join(cells) + " | - |")
out.append("")
out.append("## 各算法状态统计（首档 3s/题）")
out.append("")
out.append("| 算法 | 运行/适用 | 等长(tie) | 更长(longer) | 值集(value_set) | 超时(timeout) | 无解(no_solution) | 不适用 | 胜场 | 省步 |")
out.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for a in algos:
    c = {st: v for (aa, st), v in stat.items() if aa == a}
    run = sum(c.get(k, 0) for k in ('win', 'tie', 'longer', 'value_set', 'timeout', 'no_solution', 'error', 'tie_or_longer'))
    out.append(f"| {a} | {run} | {c.get('tie', 0) + c.get('tie_or_longer', 0)} | {c.get('longer', 0)} | {c.get('value_set', 0)} | "
               f"{c.get('timeout', 0)} | {c.get('no_solution', 0)} | {c.get('not_applicable', 0)} | {c.get('win', 0)} | 0 |")
(REPO / 'work/TIER1_RECORDS.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('tier1 refreshed', len(out))
