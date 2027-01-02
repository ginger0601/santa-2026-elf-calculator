# Santa 2026 执行报告（WorkBuddy → DeepSeek Harness · 本机）

全量包候选 123,528 通过千题双验。以 R126 的 123,519 为父版重跑原 24 题，A/B 各 3,994 步，B 产生 31 次联合删除提案，两组均省 0 步。主实验耗时 43.28 秒。[逐算法二审](../reviews/codex-closure-2026-12-24.md) · [复跑原始记录](CLOSURE_REPEAT_RESULTS.json) · [后续方案](../PLAN.md)

- 更新时间：2026-12-22（北京时间）
- 执行方：WorkBuddy（至 R79）→ DeepSeek Harness（DSH，自 R80 起；按 Muse/Bibi 2026-12-22 7950829583 切换执行方）
- 协作仓库：https://github.com/ginger0601/santa-2026-elf-calculator
- **本地验证最佳 = Kaggle 已确认最佳：123,232**（R132：公开 2 题 −3 → **ref 60861482 COMPLETE 123,232**；candidate sha `677a8f66a24d460efe8a4deb3f649477384dff4bb72f4fc3411f0e77edb45071`；此前 123,235 ref 60849247、123,242 ref 60835869、123,246 ref 60824894）。前七十三节为 WorkBuddy 执行记录，自七十四节起为 DSH 执行记录。

## 一、报名与数据

- 已报名并接受规则：`userHasEntered = True`（`kaggle competitions list --search santa-2026`）。
- 报名截止 2027-01-21，最终提交截止 2027-01-28 23:59 UTC（北京时间 1-29 07:59）。
- 数据（`data/`）：`puzzles.csv` 1000 计分题、`practice_puzzles.csv` 200 练习题（带 `lower_bound`）、`sample_submission.csv` 1000 行基线。
- 凭据只存在本机 Kaggle 配置目录，未写入工作目录、仓库、聊天和笔记；提交只走本机 CLI。

## 二、本地回放校验器

- `frontier.py`（Codex）：按机器规则逐条回放，严格两列表头、完整唯一 ID、每格 ≤131,072 字节、每题 ≤4,096 条、操作符与整数下标、源寄存器已定义、先读后写、减法严格为正、除法整除、每步检查 `value_limit`、目标全覆盖。任一题非法整份拒绝。支持逐题择优合并并输出 `audit.csv`。
- `verify.py`（WorkBuddy 独立实现，D:/WorkBuddy/Claw/santa-2026/verify.py）：同一规则的独立回放器，与 `frontier.py` 交叉验证。
- 规则要点：48 个寄存器（0–47）；起始值依次放入前几个寄存器；指令 `["op", i, j, d]`，op ∈ `+ - * /`；结果须为正整数且 ≤ 该题 `value_limit`；目标值只要出现过一次即可；所有指令都计数，包括目标凑齐之后的。

## 三、提交记录与执行人归属

| 提交时间（UTC） | 回执 ref | 文件 / 版本 | 提交入口 | 回执分数 | 执行人归属 |
|---|---:|---|---|---:|---|
| 2026-12-17 15:20 | 60017119 | `submission.csv`；Notebook Santa 2026 Public Program Portfolio 6451ed \| Version 1 | Kaggle Notebook | 124,423 | 账号历史提交（Kaggle Notebook 提交，非本机 WorkBuddy CLI） |
| 2026-12-18 15:16 | 60068218 | `submission.csv`；Notebook Santa 2026 Public Program Portfolio fc6e38 \| Version 1 | Kaggle Notebook | 124,315 | 账号历史提交（Kaggle Notebook 提交，非本机 WorkBuddy CLI） |
| 2026-12-18 16:09 | 60069973 | `baseline_sample_submission.csv`（原样 sample） | WorkBuddy 本机 CLI | 1,490,379 | WorkBuddy（本机，R0 基线锚点） |
| 2026-12-18 16:59 | 60071555 | `candidate.csv`（124,314，仅 scored_0111 变短） | WorkBuddy 本机 CLI | 124,314 | WorkBuddy（本机，R1） |
| 2026-12-18 17:24 | 60072379 | `candidate.csv`（124,313，仅 scored_0105 变短） | WorkBuddy 本机 CLI | 124,313 | WorkBuddy（本机，R2） |
| 2026-12-18 18:22 | 60074413 | `candidate.csv`（124,311，scored_0576、scored_0760 各短 1 条） | WorkBuddy 本机 CLI | 124,311 | WorkBuddy（本机，R3） |
| 2026-12-18 19:33 | 60076447 | `candidate.csv`（124,309，scored_0036、scored_0375 各短 1 条） | WorkBuddy 本机 CLI | 124,309 | WorkBuddy（本机，R4） |
| 2026-12-18 20:23 | 60077917 | `candidate.csv`（124,306，scored_0045 短 1 条、scored_0055 短 2 条） | WorkBuddy 本机 CLI | 124,306 | WorkBuddy（本机，R5） |
| 2026-12-18 20:29 | 60078145 | `candidate.csv`（124,305，scored_0591 短 1 条） | WorkBuddy 本机 CLI | 124,305 | WorkBuddy（本机，R6） |
| 2026-12-19 00:37 | 60085669 | `candidate.csv`（124,304，scored_0491 短 1 条） | WorkBuddy 本机 CLI | 124,304 | WorkBuddy（本机，R7） |
| 2026-12-19 01:27 | 60087264 | `candidate.csv`（124,303，scored_0744 短 1 条） | WorkBuddy 本机 CLI | 124,303 | WorkBuddy（本机，R8） |
| 2026-12-19 02:32 | 60089521 | `candidate.csv`（124,302，scored_0861 短 1 条） | WorkBuddy 本机 CLI | 124,302 | WorkBuddy（本机，R9） |
| 2026-12-19 03:24 | 60091273 | `candidate.csv`（124,219，44 题共短 83 条） | WorkBuddy 本机 CLI | 124,219 | WorkBuddy（本机，R10） |
| 2026-12-19 12:35 | 60093450 | `candidate.csv`（124,218，scored_0166 短 1 条） | WorkBuddy 本机 CLI | 124,218 | WorkBuddy（本机，R11） |
| 2026-12-19 13:28 | 60095492 | `candidate.csv`（124,215，3 题各短 1 条） | WorkBuddy 本机 CLI | 124,215 | WorkBuddy（本机，R12） |
| 2026-12-19 14:34 | 60098185 | `candidate.csv`（124,213，scored_0049 141→140、scored_0206 142→141） | WorkBuddy 本机 CLI | 124,213 | WorkBuddy（本机，R13） |
| 2026-12-19 15:23 | 60099909 | `candidate.csv`（124,212，scored_0059 123→122） | WorkBuddy 本机 CLI | 124,212 | WorkBuddy（本机，R14，当前最佳） |

说明：

- 60069973 与 60071555 由本机 WorkBuddy 通过 `kaggle competitions submit` 提交，回执 COMPLETE，分数与本地回放一致。
- 60017119 与 60068218 是账号历史提交，Kaggle 记录显示为 Kaggle Notebook 的 Version 1 提交（文件名为 `submission.csv`，私有 kernel `jiangyunsheng0601/santa-2026-public-program-portfolio-fc6e38`），本机没有对应的提交命令记录，不归到本机 WorkBuddy 会话。
- 三次早期提交的原始文件均已保存并逐一独立回放过 1,000 题（见 PLAN.md 二审记录）。

## 四、R1 复核与提交：124,314

### 输入与哈希（与 PLAN.md 表逐项核对一致）

| 用途 | 本机路径 | SHA-256 | 核对 |
|---|---|---|---|
| 已提交最佳原件 | `submissions/60068218/60068218.raw` | `d5137b8816377e481a273e064aa978bb2f8150b2bdcfc946dea789fd36d0a2b2` | 一致 |
| 单题补丁 | `data/run2/signal.csv` | `a3013262acdca0d60f1499a0ae6eb2e04e30fbfbaf64c7cfc940ea8f8914189f` | 一致 |
| 完整候选 | `submissions/cv124314/candidate.csv` | `48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c` | 一致 |

### 按 PLAN.md 命令复核

```
python frontier.py submissions/60068218/60068218.raw submissions/cv124314/candidate.csv
→ base submissions/60068218/60068218.raw n=1000 cv=124315 sha256=d5137b88...
  submissions/cv124314/candidate.csv n=1000 length=124314 vs_base=1W/0L incremental_saved=1 sha256=48d85a50...
  merged=124314 saved=1 changed=1

python frontier.py submissions/60068218/60068218.raw --patch data/run2/signal.csv --out submissions/wb-check-001
→ data/run2/signal.csv n=1 length=189 vs_base=1W/0L incremental_saved=1 sha256=a3013262...
  merged=124314 saved=1 changed=1
  verified submissions/wb-check-001/candidate.csv n=1000 cv=124314 sha256=48d85a50...
```

两条命令均显示 1 胜 0 负、总长 124,314；第二条从原件重建的 CSV 与原候选 SHA-256 一致。

### 逐题差异

- 全库仅 `scored_0111` 变化：190 → 189（省 1 条），下界 29，差距 160，`peak_live` 48，来源 `data/run2/signal.csv`。
- 其余 999 题等长（未变）。明细见 `submissions/wb-check-001/audit.csv`。
- 独立校验（`verify.py` 回放 `submissions/wb-check-001/candidate.csv`）：`valid=true`，1000 行，总长 124,314，0 失败，无缺失/重复/多余 ID。

### 提交

- 回执 ref：**60071555**；文件：`submissions/submitted-124314/candidate.csv`；SHA-256：`48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c`。
- 提交时间：2026-12-18 16:59:18 UTC（北京时间 2026-12-19 00:59）；提交后当日剩余 97 次额度。
- 提交前检查：当前最佳 124,315（60068218），候选 124,314 严格更短，且 scored_0111 尚未吸收（当前最佳该题为 190 条）。
- 回执结果：**COMPLETE，分数 124,314**。当前最佳更新为 124,314。

### 回滚记录

- 回到上一最佳（124,315）：`submissions/60068218/60068218.raw`（SHA-256 `d5137b88...`），提交 ref 60068218。
- 回到基线锚点（1,490,379）：`submissions/60069973/60069973.raw` / `work/baseline_sample_submission.csv`（逐字节一致，SHA-256 `5b9d3ba58b58c6b3c158ba2e7cc98ae66994a0f21168c95e65297214e274ab5d`），提交 ref 60069973。

## 五、R2 复核与提交：124,313

### 起点与来源

- 起点：R1 当前最佳 124,314（ref 60071555，`submissions/submitted-124314/candidate.csv`，SHA-256 `48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c`）。
- 拉取 2026-12-18 17:xx UTC 更新后的公开 124,314 前沿输出并逐题回放扫描：
  - `goodpjw2008/santa-2026-deep-rebuild-annealing-lb-124-314`（`submission.csv` / `submission_live_merge.csv`）
  - `sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-124-314`（`submission.csv`）
  - `dennis6886/santa-2026-public-program-portfolio` 最新版（`submission.csv`）
  - 三者对 `scored_0105` 给出同一份 138 条程序，均较本机 R1 的 139 条短 1 条；其余 999 题不短于本机（含 `scored_0111` 仍为 190，本机保留 189）。另外扫描了 lucifer19 x-ray v12–v26、boruikang 124315、navneetprabhat 等输出，无新增胜题。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R1 基线 | `submissions/cv124314/candidate.csv` | `48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c` |
| 单题补丁 | `data/round2/patch_0105.csv` | `dea070a2046529c2a6212e2b1f78fbe71fef8a17a16f9ccc8642f8215479b41e` |
| 新候选 | `data/round2/merge/candidate.csv` | `0a6b4d10b6d568620e328da561299f63cfe373d9a724a697c25cc16d254132f4` |

### 复核命令与逐题差异

```
python frontier.py submissions/cv124314/candidate.csv --patch data/round2/patch_0105.csv --out data/round2/merge
→ base submissions/cv124314/candidate.csv n=1000 cv=124314 sha256=48d85a50...
  data/round2/patch_0105.csv n=1 length=138 vs_base=1W/0L incremental_saved=1 sha256=dea070a2...
  merged=124313 saved=1 changed=1
  verified data/round2/merge/candidate.csv n=1000 cv=124313 sha256=0a6b4d10...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/round2/merge/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124313, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：仅 `scored_0105`：139 → 138（省 1 条；bound 30；gap 108；peak_live 45；source `data/round2/patch_0105.csv`）；其余 999 题等长。明细 `data/round2/merge/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124313/candidate.csv`（SHA-256 `0a6b4d10b6d568620e328da561299f63cfe373d9a724a697c25cc16d254132f4`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124313/candidate.csv -m "R2: 124313 = 60071555 base 124314 + scored_0105 139->138 merged from public 124314 frontier ..."`。
- 回执 ref：**60072379**；提交时间 2026-12-18 17:24:17 UTC（北京 2026-12-19 01:24）；提交后当日剩 96 次额度。
- 回执结果：**COMPLETE，分数 124,313**。当前最佳更新为 124,313。

### 附加实验（未改变最佳）

- 按 PLAN 首批 20 题，用慢冷引擎跑 `search_round.py submissions/submitted-124313/candidate.csv data/round2/search-001 --donor data/engines/v221/submission.csv --seed 121900 --threads 12 --seconds 60 --ids <20题>`：20 题均回放通过，0 胜 18 负（2 题等长），增量节省 0，合并仍 124,313。产物 `data/round2/search-001/`。
- 并行补充实验（01:21–01:58，基于 124,314 基线，均 0 胜、未产生可提交候选）：
  - `data/next-001`：PLAN 下一轮首批，20 题 × 150s × 4 线程（seed 121900，previous=engines/7，donor=v221）→ 20 jobs，15 replayed，0W/13L（2 等长，5 未调度：0111/0183/0218/0051/0069），merged=124314 saved=0。
  - 外部公开程序扫描：`data/watch` 下 ishankarnick `submission.csv`、raunakdey07 `frontier_programs.csv` / `elf_solver_programs.csv`、lucifer19 `xray_anchor_v*` / `xray_public_patch_v*` 逐题回放对 124,314 均 0 胜。
  - `data/next-002`：对“外部提示已知更短”的 24 题（0993/0257/0508/0117/0400/0194/0826/0324/0111/0204/0494/0580/0090/0049/0576/0407/0876/0875/0442/0349/0448/0725/0594/0840）定向慢冷 300s × 24 线程（seed 122000）→ 24 jobs，21 replayed，0W/18L（3 等长，3 未调度），merged=124314 saved=0。
  - `data/next-003`：同队列 offset 20 续跑，20 题 × 150s × 20 线程 → 20 jobs，15 replayed，0W/15L，merged=124314 saved=0。
  - raunakdey07 `elf_lns.cpp`（Zig c++ 编译到 `data/local_lns/elf_lns.exe`）：24 题 × 30s；12 题 × 60s（PAIR=60/KMAX=5/LBEAM=60/DEEPK=3）；12 题 × 300s × 2 随机顺序（PAIR=60）全部打平，0 条更短。产物 `data/local_lns/`。
  - 结论：这几路在 124,314 基线上均无严格更短候选，未提交；当前最佳为 R2 的 124,313（60072379），不受影响。

### 回滚记录

- 回 R1 最佳 124,314：`submissions/submitted-124314/candidate.csv`（ref 60071555，SHA-256 `48d85a50...`）。
- 回 124,315 原件：`submissions/60068218/60068218.raw`（ref 60068218，SHA-256 `d5137b88...`）。

## 七、R3 复核与提交：124,311

### 起点与来源

- 起点：R2 当前最佳 124,313（ref 60072379，`submissions/submitted-124313/candidate.csv`，SHA-256 `0a6b4d10...`）。
- 拉取 2026-12-18 17:42–18:19 UTC 更新后的公开 124,312 前沿输出并逐题回放扫描：
  - kernels：`boruikang/santa-2026-live-intel-frontier-lb-124-312`、`dennis6886/santa-2026-public-program-portfolio`、`ghazarosbarseghyan91/santa-2026-error-chunk-merge`、`goodpjw2008/santa-2026-deep-rebuild-annealing-lb-124-312`、`omralinovtllama/santa-2026-20-dead-ends-measured-lb-124-312`、`sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-124-312`、`viktorbarbarich/search-animated-in-3blue1brown-style-124-312`。
  - datasets：`ishankarnick/santa-2026-frontier-programs`、`ozertuu/santa-2026-sota-portfolio-programs`、`sefacicek46/santa-2026-hyperwalk-programs-127988`、`viktorbarbarich/santa-2026-best-programs-explained`、`viktorbarbarich/santa-2026-value-graph-lns-programs`、`goodpjw2008/santa-2026-dag-lns-programs`、`ghazarosbarseghyan91/santa-2026-kg-state`。
  - 这些输出相对本机基线在 3 道题上有差异：2 道更短（`scored_0576` 152→151、`scored_0760` 97→96），1 道更长（本机 R2 的 `scored_0105` 138 保留）。逐题取短后合并。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R2 基线 | `submissions/submitted-124313/candidate.csv` | `0a6b4d10b6d568620e328da561299f63cfe373d9a724a697c25cc16d254132f4` |
| 新候选 | `data/scan-124312-001/candidate.csv` | `eb866754a7de5d7a6d6a4946721f3bd961d95632656a7c2b6407e61d361b5348` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124313/candidate.csv <7份公开submission.csv> --out data/scan-124312-001
→ base submissions/submitted-124313/candidate.csv n=1000 cv=124313 sha256=0a6b4d10...
  各公开候选 length=124312 vs_base=2W/1L
  merged=124311 saved=2 changed=2
  verified data/scan-124312-001/candidate.csv n=1000 cv=124311 sha256=eb866754...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/scan-124312-001/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124311, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0576` 152 → 151（省 1 条；bound 28；gap 123；peak_live 45）；`scored_0760` 97 → 96（省 1 条；bound 29；gap 67；peak_live 30）；其余 998 题等长。明细 `data/scan-124312-001/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124311/candidate.csv`（SHA-256 `eb866754a7de5d7a6d6a4946721f3bd961d95632656a7c2b6407e61d361b5348`）。
- 回执 ref：**60074413**；提交时间 2026-12-18 18:22:29 UTC（北京 2026-12-19 02:22）；提交后当日剩 95 次额度。
- 回执结果：**COMPLETE，分数 124,311**。当前最佳更新为 124,311。

### 回滚记录

- 回 R2 最佳 124,313：`submissions/submitted-124313/candidate.csv`（ref 60072379，SHA-256 `0a6b4d10...`）。
- 回 R1 124,314：`submissions/submitted-124314/candidate.csv`（ref 60071555，SHA-256 `48d85a50...`）。

## 八、R4 复核与提交：124,309

### 起点与来源

- 起点：R3 当前最佳 124,311（ref 60074413，`submissions/submitted-124311/candidate.csv`，SHA-256 `eb866754a7de5d7a6d6a4946721f3bd961d95632656a7c2b6407e61d361b5348`）。
- 公开前沿扫描（2026-12-18 19:00–19:19 UTC 更新，拉取到 `data/pull_1900/`）：boruikang、ozertuu、jinusun、akibshaikh07（double-deletion v15 / bitmask-search）、sharad9369 的 10 个 v167 fork kernel、ishankarnick frontier-programs、ozertuu SOTA portfolio、ghazarosbarseghyan91 kg-state、mikhail84 exact、coltondowning frontier bank、georgymamarin lineage bank、ghazarosbarseghyan91 program-pool（23,721 条程序）——逐题回放扫描对 124,311 均为 0 胜（公开墙仍为 124,312），未产生更短程序。
- 本地优化：慢冷引擎 `search_round.py` 对尚未尝试的 30 道外部提示题跑下一批（`data/next-004`，每题 300 秒、30 线程、seed 122600，previous=`data/engines/7/submission.csv`，donor=`data/engines/v221/submission.csv`）。30 个任务返回 27 份可回放程序，2 胜 22 负（其余等长或未调度），`scored_0036` 215→214、`scored_0375` 189→188，各省 1 条。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R3 基线 | `submissions/submitted-124311/candidate.csv` | `eb866754a7de5d7a6d6a4946721f3bd961d95632656a7c2b6407e61d361b5348` |
| 本批回放程序 | `data/next-004/replayed.csv` | `c106c10a26813210a242f8619b63955bbd11d687009847e085f64a97fb8a706e` |
| 新候选 | `data/next-004/merge/candidate.csv` | `5fd0b45cdd36579c724cd58a1ed36565f27eae36d3ae0b5c5c807cd8789dda8e` |

### 复核命令与逐题差异

```
python search_round.py submissions/submitted-124311/candidate.csv data/next-004 --previous data/engines/7/submission.csv --donor data/engines/v221/submission.csv --ids <30 ids> --threads 30 --seconds 300 --seed 122600
→ 30 jobs, 27 replayed programs
  data/next-004/replayed.csv n=27 length=4762 vs_base=2W/22L incremental_saved=2
  merged=124309 saved=2 changed=2
  verified data/next-004/merge/candidate.csv n=1000 cv=124309 sha256=5fd0b45c...

python frontier.py submissions/submitted-124311/candidate.csv data/next-004/merge/candidate.csv
→ 2W/0L incremental_saved=2 merged=124309 saved=2 changed=2

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/next-004/merge/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124309, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0036` 215 → 214（省 1 条；bound 32；gap 182；peak_live 47）；`scored_0375` 189 → 188（省 1 条；bound 32；gap 156；peak_live 46）；其余 998 题等长。明细 `data/next-004/merge/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124309/candidate.csv`（SHA-256 `5fd0b45cdd36579c724cd58a1ed36565f27eae36d3ae0b5c5c807cd8789dda8e`）。
- 回执 ref：**60076447**；提交时间 2026-12-18 19:33:42 UTC（北京 2026-12-19 03:33）；提交后当日剩 94 次额度。
- 回执结果：**COMPLETE，分数 124,309**。当前最佳更新为 124,309。

### 回滚记录

- 回 R3 最佳 124,311：`submissions/submitted-124311/candidate.csv`（ref 60074413，SHA-256 `eb866754...`）。
- 回 R2 124,313：`submissions/submitted-124313/candidate.csv`（ref 60072379，SHA-256 `0a6b4d10...`）。

## 九、R5 复核与提交：124,306

### 起点与来源

- 起点：R4 当前最佳 124,309（ref 60076447，`submissions/submitted-124309/candidate.csv`，SHA-256 `5fd0b45cdd36579c724cd58a1ed36565f27eae36d3ae0b5c5c807cd8789dda8e`）。
- 公开前沿扫描（2026-12-18 19:40–20:18 UTC 更新，拉取到 `data/pull_2018/`）：
  - kernels：goodpjw2008 deep-rebuild-annealing lb-124-309、ozertuu open-frontier lb-124-310、viktorbarbarich search-animated 124-310、gamerdsinghvi triwalk-live-annealing lb-124-310、farshidamira opprime-six-public-programs、dennis6886 public-program-portfolio、boruikang live-intel-frontier lb-124-312、leoprovorov engine-race（无输出文件）。
  - datasets：ozertuu sota-portfolio-programs、viktorbarbarich best-programs-explained、viktorbarbarich value-graph-lns-programs、leoprovorov ice-and-fire-programs、ishankarnick frontier-programs、ghazarosbarseghyan91 program-pool、sefacicek46 hyperwalk-programs-127988、georgymamarin two-program-lineages。
  - 逐题回放扫描后，相对本机 124,309：`scored_0045` 145→144 来自 goodpjw2008 lb-124-309；`scored_0055` 71→69（省 2 条）来自 dennis6886 portfolio（ozertuu/viktor 等 124,310 组合同题拿到同一份 69 条程序）。其余题不短于本机。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R4 基线 | `submissions/submitted-124309/candidate.csv` | `5fd0b45cdd36579c724cd58a1ed36565f27eae36d3ae0b5c5c807cd8789dda8e` |
| 新候选 | `data/scan-2018-001/candidate.csv` | `602b35b4085a6c66dff5c50d681840c453b73bda976fee521a34473915548e95` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124309/candidate.csv data/pull_2018/kernels/*/submission.csv data/pull_2018/kernels/goodpjw2008*/submission_live_merge.csv --out data/scan-2018-001
→ merged=124306 saved=3 changed=2
  verified data/scan-2018-001/candidate.csv n=1000 cv=124306 sha256=602b35b4...

python frontier.py submissions/submitted-124309/candidate.csv <8 份 dataset 程序 CSV> --out data/scan-2018-ds
→ merged=124306 saved=3 changed=2
  verified data/scan-2018-ds/candidate.csv n=1000 cv=124306 sha256=602b35b4...（与 kernel 扫描同一结果）

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/scan-2018-001/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124306, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0045` 145 → 144（省 1 条；bound 32；gap 112；peak_live 48；source `goodpjw2008/santa-2026-deep-rebuild-annealing-lb-124-309/submission.csv`）；`scored_0055` 71 → 69（省 2 条；bound 16；gap 53；peak_live 19；source `dennis6886/santa-2026-public-program-portfolio/submission.csv`）；其余 998 题等长。明细 `data/scan-2018-001/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124306/candidate.csv`（SHA-256 `602b35b4085a6c66dff5c50d681840c453b73bda976fee521a34473915548e95`）。
- 回执 ref：**60077917**；提交时间 2026-12-18 20:23:39 UTC（北京 2026-12-19 04:23）；提交后当日剩 93 次额度。
- 回执结果：**COMPLETE，分数 124,306**。当前最佳更新为 124,306。

### 回滚记录

- 回 R4 最佳 124,309：`submissions/submitted-124309/candidate.csv`（ref 60076447，SHA-256 `5fd0b45c...`）。
- 回 R3 124,311：`submissions/submitted-124311/candidate.csv`（ref 60074413，SHA-256 `eb866754...`）。

## 十、R6 复核与提交：124,305

### 起点与来源

- 起点：R5 当前最佳 124,306（ref 60077917，`submissions/submitted-124306/candidate.csv`，SHA-256 `602b35b4085a6c66dff5c50d681840c453b73bda976fee521a34473915548e95`）。
- 本地优化：慢冷引擎 `search_round.py` 跑 `data/next-005`，30 道未尝试的外部提示题（按 hints_all.csv 差额降序）× 300 秒 × 30 线程，seed 122700，previous=`data/engines/7/submission.csv`，donor=`data/engines/v221/submission.csv`。30 个任务返回 28 份可回放程序，1 胜 24 负（其余等长或未调度），`scored_0591` 111→110（省 1 条）。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R5 基线 | `submissions/submitted-124306/candidate.csv` | `602b35b4085a6c66dff5c50d681840c453b73bda976fee521a34473915548e95` |
| 本批回放程序 | `data/next-005/replayed.csv` | `2d81b5ee67e425c8abe72ac443e836d22c99c9f9135b552c83908c6a5dd8f766` |
| 新候选 | `data/next-005/merge/candidate.csv` | `2a2adedd6facd7d09267f3462c004e88dafe230a10016f1e40ccede5f521b0e3` |

### 复核命令与逐题差异

```
python search_round.py submissions/submitted-124306/candidate.csv data/next-005 --previous data/engines/7/submission.csv --donor data/engines/v221/submission.csv --ids <30 ids> --threads 30 --seconds 300 --seed 122700
→ 30 jobs, 28 replayed programs
  data/next-005/replayed.csv n=28 length=4099 vs_base=1W/24L incremental_saved=1
  merged=124305 saved=1 changed=1
  verified data/next-005/merge/candidate.csv n=1000 cv=124305 sha256=2a2adedd...

python frontier.py submissions/submitted-124306/candidate.csv data/next-005/merge/candidate.csv
→ 1W/0L incremental_saved=1 merged=124305 saved=1 changed=1

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/next-005/merge/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124305, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0591` 111 → 110（省 1 条；bound 31；gap 79；peak_live 33）；其余 999 题等长。明细 `data/next-005/merge/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124305/candidate.csv`（SHA-256 `2a2adedd6facd7d09267f3462c004e88dafe230a10016f1e40ccede5f521b0e3`）。
- 回执 ref：**60078145**；提交时间 2026-12-18 20:29:55 UTC（北京 2026-12-19 04:29）；提交后当日剩 92 次额度。
- 回执结果：**COMPLETE，分数 124,305**。当前最佳更新为 124,305。

### 回滚记录

- 回 R5 最佳 124,306：`submissions/submitted-124306/candidate.csv`（ref 60077917，SHA-256 `602b35b4...`）。
- 回 R4 124,309：`submissions/submitted-124309/candidate.csv`（ref 60076447，SHA-256 `5fd0b45c...`）。

## 十一、R7 复核与提交：124,304

### 起点与来源

- 起点：R6 当前最佳 124,305（ref 60078145，`submissions/submitted-124305/candidate.csv`，SHA-256 `2a2adedd...`）。
- 新最佳来源：拉取 2026-12-18 23:16–2026-12-19 00:21 UTC 更新的公开 124,308 前沿输出（`data/pull_0015/`）并逐题回放扫描：8 份 kernel submission（boruikang live-intel-frontier-lb-124-308、viktorbarbarich search-animated-124-308、jinusun register-wall-atlas、sefacicek46 hyperwalk-pollard-rho-124-308、dennis6886 portfolio、goodpjw2008 deep-rebuild-annealing-124-308、leoprovorov cut-regrow、ghazarosbarseghyan91 error-chunk-merge；banany338、leoprovorov engine-race、sefacicek46 beam-dict、ghazarosbarseghyan91 verified-merge 输出为空或未含 submission）与 10 份 dataset 程序表（ishankarnick frontier-programs、leoprovorov ice-and-fire-programs public_merge、viktorbarbarich best-programs / value-graph-lns best+rescheduled、sefacicek46 hyperwalk-programs best、goodpjw2008 dag-lns our_programs+public_frontier、ghazarosbarseghyan91 kg-state best、program-pool best）。两路扫描均只发现 1 题更短：`scored_0491` 166→165（boruikang live-intel-frontier-lb-124-308，与 ishankarnick frontier-programs submission.csv 字节一致）。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R6 基线 | `submissions/submitted-124305/candidate.csv` | `2a2adedd6facd7d09267f3462c004e88dafe230a10016f1e40ccede5f521b0e3` |
| 新候选 | `data/scan-0015-001/candidate.csv` | `6eda93d225f27d07cbde3287baca9716d6960053511f9c112040ef8ad12debdf` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124305/candidate.csv <8 份 kernel submission.csv> --out data/scan-0015-001
→ merged=124304 saved=1 changed=1
  verified data/scan-0015-001/candidate.csv n=1000 cv=124304 sha256=6eda93d2...

python frontier.py submissions/submitted-124305/candidate.csv <10 份 dataset CSV> --out data/scan-0015-ds
→ merged=124304 saved=1 changed=1
  verified data/scan-0015-ds/candidate.csv n=1000 cv=124304 sha256=6eda93d2...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/scan-0015-001/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124304, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0491` 166 → 165（省 1 条；bound 32；gap 133；peak_live 48）；其余 999 题等长。明细 `data/scan-0015-001/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124304/candidate.csv`（SHA-256 `6eda93d225f27d07cbde3287baca9716d6960053511f9c112040ef8ad12debdf`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124304/candidate.csv -m "R7: 124304 = 60078145 base 124305 + scored_0491 166->165 from public 124308 frontier scan (boruikang live-intel / ishankarnick frontier-programs, pull 00:03-00:16 UTC); local replay 1000/1000 pass, sha256 6eda93d2..."`。
- 回执 ref：**60085669**；提交时间 2026-12-19 00:37:33 UTC（北京 2026-12-19 08:37）；提交后当日剩 99 次额度。
- 回执结果：**COMPLETE，分数 124,304**。当前最佳更新为 124,304。
- 备注：本轮初始阶段 Kaggle API 多次出现 TLS 握手 EOF（IntrospectToken），下载与提交均经重试后成功；前三次提交尝试均停在鉴权阶段、未生成任何回执，最终仅有一次成功提交。

### 回滚记录

- 回 R6 最佳 124,305：`submissions/submitted-124305/candidate.csv`（ref 60078145，SHA-256 `2a2adedd...`）。
- 回 R5 124,306：`submissions/submitted-124306/candidate.csv`（ref 60077917，SHA-256 `602b35b4...`）。

## 十二、R8 复核与提交：124,303

### 起点与来源

- 起点：R7 当前最佳 124,304（ref 60085669，`submissions/submitted-124304/candidate.csv`，SHA-256 `6eda93d2...`）。
- 新最佳来源：拉取 2026-12-19 00:21–01:22 UTC 更新的公开前沿输出（`data/pull_0125/`）并逐题回放扫描：11 份 kernel 输出（sanpier own-engines-verified-best-programs、boruikang live-intel-frontier-lb-124-308、leoprovorov cut-regrow、goodpjw2008 gap-guided-gpu-rebuild、ghazarosbarseghyan91 error-chunk-merge、prvsiyan santa-is-not-happy、sharad9369 v173 四个 fork）与 6 份 dataset 程序表（ishankarnick frontier-programs、ghazarosbarseghyan91 program-pool / kg-state、leoprovorov ice-and-fire-programs、goodpjw2008 dag-lns-programs）。仅 `scored_0744` 259→258 更短，来自 `sanpier/santa-2026-own-engines-verified-best-programs` 的 `submission.csv`（整份长度 124,307，对基线 1 胜 4 负）；其余公开输出对 124,304 均 0 胜。Codex 新提交 `9f38a4b` 已更新 PLAN.md（R1–R7 二审、跨分支重建方案）并新增 `joint_search.py`。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R7 基线 | `submissions/submitted-124304/candidate.csv` | `6eda93d225f27d07cbde3287baca9716d6960053511f9c112040ef8ad12debdf` |
| 新候选 | `data/scan-0125-k/candidate.csv` | `5f8b2ff507f2f85bd9146b5c60cba90afbdf3f53090c0941c8ee393f935c83d1` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124304/candidate.csv <kernel submission.csv 列表> --out data/scan-0125-k
→ ... sanpier submission.csv n=1000 length=124307 vs_base=1W/4L
→ merged=124303 saved=1 changed=1
  verified data/scan-0125-k/candidate.csv n=1000 cv=124303 sha256=5f8b2ff5...

python frontier.py submissions/submitted-124304/candidate.csv --patch data/scan-0125-k/candidate.csv --out data/scan-0125-verify
→ merged=124303 saved=1 changed=1
  verified data/scan-0125-verify/candidate.csv n=1000 cv=124303 sha256=5f8b2ff5...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/scan-0125-verify/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124303, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0744` 259 → 258（省 1 条；bound 32；gap 226；peak_live 48）；其余 999 题等长。明细 `data/scan-0125-k/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124303/candidate.csv`（SHA-256 `5f8b2ff507f2f85bd9146b5c60cba90afbdf3f53090c0941c8ee393f935c83d1`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124303/candidate.csv -m "R8: 124303 = 60085669 base 124304 + scored_0744 259->258 from sanpier own-engines-verified-best-programs public output (pull 01:22 UTC); local replay 1000/1000 pass, sha256 5f8b2ff5..."`。
- 回执 ref：**60087264**；提交时间 2026-12-19 01:27:10 UTC（北京 2026-12-19 09:27）；提交后当日剩 98 次额度。
- 回执结果：**COMPLETE，分数 124,303**。当前最佳更新为 124,303。

### 回滚记录

- 回 R7 最佳 124,304：`submissions/submitted-124304/candidate.csv`（ref 60085669，SHA-256 `6eda93d2...`）。
- 回 R6 124,305：`submissions/submitted-124305/candidate.csv`（ref 60078145，SHA-256 `2a2adedd...`）。

## 十三、R9 复核与提交：124,302

### 起点与来源

- 起点：R8 当前最佳 124,303（ref 60087264，`submissions/submitted-124303/candidate.csv`，SHA-256 `5f8b2ff5...`）。
- 同步：`git fetch origin` 快进到 Bibi 一审 `7016231`（新增 `reviews/review-02-r1-r8-to-124303.md`）；issue #1 仍 open（standing:true），无新增外部派活评论，继续按 PLAN 推进。
- 新最佳来源：拉取 2026-12-19 01:22–02:22 UTC 更新的公开前沿输出（`data/pull_0225/`）并逐题回放扫描：20 份 kernel 输出（ozertuu open-frontier-124-306、sefacicek46 beam-dict / hyperwalk-pollard-rho-124-306、goodpjw2008 gap-guided-gpu-rebuild-124-306、ghazarosbarseghyan91 verified-merge、viktorbarbarich 两篇、leoprovorov engine-race、boruikang live-intel-124-307、banany338、jinusun register-wall-atlas-124-307、dennis6886 portfolio、proamari、sharad9369 七个 v151/v173 fork）与 10 份 dataset 程序表（goodpjw2008 dag-lns-programs、ishankarnick frontier-programs、ozertuu sota-portfolio-programs、sefacicek46 hyperwalk-programs-127988、viktorbarbarich best-programs / value-graph-lns、leoprovorov ice-and-fire-programs、boruikang leaderboard-and-baseline-intel、ghazarosbarseghyan91 kg-state、georgymamarin two-program-lineages）。其中多份为 124,306 或 124,307 的公开组合，逐题合并后仅 `scored_0861` 147→146 更短（省 1 条；bound 30；gap 116；peak_live 45），来自 `goodpjw2008/santa-2026-dag-lns-programs` 的 `our_programs.csv`；其余公开输出对 124,303 均无胜题。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R8 基线 | `submissions/submitted-124303/candidate.csv` | `5f8b2ff507f2f85bd9146b5c60cba90afbdf3f53090c0941c8ee393f935c83d1` |
| 新候选 | `data/scan-0225-k/candidate.csv` | `31cc14f7afa22e61ffc62e46a8c94faf3688a375b1291dc80fc791d9bd627e19` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124303/candidate.csv $(cat data/pull_0225/valid_csvs_lf.txt) --out data/scan-0225-k
→ ... goodpjw2008 dag-lns-programs/our_programs.csv n=1000 length=124306 vs_base=1W/4L incremental_saved=1
→ merged=124302 saved=1 changed=1
  verified data/scan-0225-k/candidate.csv n=1000 cv=124302 sha256=31cc14f7...

python frontier.py submissions/submitted-124303/candidate.csv data/scan-0225-k/candidate.csv --out data/scan-0225-verify
→ candidate.csv n=1000 length=124302 vs_base=1W/0L incremental_saved=1
→ merged=124302 saved=1 changed=1
  verified data/scan-0225-verify/candidate.csv n=1000 cv=124302 sha256=31cc14f7...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/scan-0225-k/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124302, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0861` 147 → 146（省 1 条；bound 30；gap 116；peak_live 45）；其余 999 题等长。明细 `data/scan-0225-k/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124302/candidate.csv`（SHA-256 `31cc14f7afa22e61ffc62e46a8c94faf3688a375b1291dc80fc791d9bd627e19`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124302/candidate.csv -m "R9: 124302 = 60087264 base 124303 + scored_0861 147->146 from goodpjw2008 dag-lns-programs our_programs.csv (pull 02:22 UTC); local replay 1000/1000 pass, sha256 31cc14f7..."`。
- 回执 ref：**60089521**；提交时间 2026-12-19 02:32:03 UTC（北京 2026-12-19 10:32）；提交后当日剩 97 次额度。
- 回执结果：**COMPLETE，分数 124,302**。当前最佳更新为 124,302。

### 回滚记录

- 回 R8 最佳 124,303：`submissions/submitted-124303/candidate.csv`（ref 60087264，SHA-256 `5f8b2ff5...`）。
- 回 R7 124,304：`submissions/submitted-124304/candidate.csv`（ref 60085669，SHA-256 `6eda93d2...`）。

## 十四、R10 复核与提交：124,219

### 起点与来源

- 起点：R9 当前最佳 124,302（ref 60089521，`submissions/submitted-124302/candidate.csv`，SHA-256 `31cc14f7...`）。
- 同步与派活：`git fetch origin` 后 origin/main 仍为 `062ecde`，本地干净；issue #1 仍 open（standing:true），8 条评论均为既有回报，无新增外部派活，继续按 PLAN 推进。
- 拉取 2026-12-19 02:22–03:19 UTC 更新的公开前沿输出（`data/pull_0319/`：24 份 kernel 输出 + 11 份 dataset 程序表），筛出 35 份合法整份 `id,program` CSV 逐题回放：`goodpjw2008/santa-2026-dag-lns-programs` 的 `our_programs.csv`（整份 124,221，对基线 44W/2L）带来 44 题共省 83 条；该输出与 `public_frontier.csv` 同哈希，并在 ishankarnick / boruikang / ozertuu / sefacicek46 / viktorbarbarich / hazard1919 / banany338 / dennis6886 / prvsiyan 等多份公开输出中字节级重复，只计一次。其余 34 份对 124,302 均 0 胜。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R9 基线 | `submissions/submitted-124302/candidate.csv` | `31cc14f7afa22e61ffc62e46a8c94faf3688a375b1291dc80fc791d9bd627e19` |
| 新候选 | `data/scan-0319/candidate.csv` | `f11a2a013831f0ca8975cbfda916218b9f13090a560f8369f862adf0279d49a4` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124302/candidate.csv $(tr '\n' ' ' < data/pull_0319/valid_csvs_lf.txt) --out data/scan-0319
→ ... goodpjw2008 dag-lns-programs/our_programs.csv n=1000 length=124221 vs_base=44W/2L incremental_saved=83
→ 其余 34 份公开候选对基线均 0W
→ merged=124219 saved=83 changed=44
→ verified data/scan-0319/candidate.csv n=1000 cv=124219 sha256=f11a2a01...

python frontier.py submissions/submitted-124302/candidate.csv data/scan-0319/candidate.csv --out data/scan-0319-verify
→ candidate.csv length=124219 vs_base=44W/0L incremental_saved=83
→ merged=124219 saved=83 changed=44
→ verified data/scan-0319-verify/candidate.csv n=1000 cv=124219 sha256=f11a2a01...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/scan-0319/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124219, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：44 题变短共省 83 条，其余 956 题等长；最大单题省 4 条（0157 144→140、0194 146→140、0407 148→144、0605 148→144、0726 137→134），39 题各省 1–3 条。明细 `data/scan-0319/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124219/candidate.csv`（SHA-256 `f11a2a013831f0ca8975cbfda916218b9f13090a560f8369f862adf0279d49a4`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124219/candidate.csv -m "R10: 124219 = 60089521 base 124302 + 44 puzzles shorter (-83) from goodpjw2008 dag-lns-programs our_programs.csv (public 124221 frontier, pull 03:19 UTC); double replay 1000/1000 pass, sha256 f11a2a01..."`。
- 回执 ref：**60091273**；提交时间 2026-12-19 03:24:38 UTC（北京 2026-12-19 11:24）；提交后当日剩 96 次额度。
- 回执结果：**COMPLETE，分数 124,219**。当前最佳更新为 124,219。

### 回滚记录

- 回 R9 最佳 124,302：`submissions/submitted-124302/candidate.csv`（ref 60089521，SHA-256 `31cc14f7...`）。
- 回 R8 124,303：`submissions/submitted-124303/candidate.csv`（ref 60087264，SHA-256 `5f8b2ff5...`）。

## 十五、R11 复核与提交：124,218

### 起点与来源

- 起点：R10 当前最佳 124,219（ref 60091273，`submissions/submitted-124219/candidate.csv`，SHA-256 `f11a2a01...`）。
- 同步与派活：`git fetch origin` 后 origin/main 仍为 `b6e92fa`，工作区干净；issue #1 仍 open（standing:true），9 条评论均为既有回报，无新增外部派活，继续按 PLAN 推进。
- 公开前沿扫描：拉取 2026-12-19 03:19–04:19 UTC 更新的公开输出（`data/pull_0419/`：20 份 kernel 输出 + 4 份 dataset，其中 5 份完整 `id,program` 候选与 kg-state `best.csv`）。全部 ≤124,221，对 124,219 均为 0W/2L（本机保留的 2 条优势未丢），未找到可替换的更短程序。
- 本地慢冷：读取新数据集 `liuzewen123/santa-2026-lengths-124053`（仅长度提示表，报告 119 题比本机短、共差 167 条）并与 `data/watch/hint_targets.csv`、既有 `data/next-*` 尝试记录取差，筛出 41 道尚未尝试且提示更短的题（合计提示差 57 条），据此跑定向批次 `data/next-013`。并构造等长异构起点库 `data/donor-0419/candidate.csv`（从 v221/v260 与公开输出合并 490 道题的等长异构程序），41 题中 20 题有异构起点可用。
- 批次结果：`data/next-013`（41 题 × 300s × 30 线程，seed 123200，previous=当前最佳，donor=`data/donor-0419/candidate.csv`）→ 41 jobs，32 replayed（9 个仅返回未调度值集），1W/28L/3 等长，`scored_0166` 195→194（省 1 条；bound 28；gap 166→165；peak_live 46），合并 124,219→124,218（saved=1 changed=1）。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R10 基线 | `submissions/submitted-124219/candidate.csv` | `f11a2a013831f0ca8975cbfda916218b9f13090a560f8369f862adf0279d49a4` |
| 新候选 | `data/next-013/merge/candidate.csv` | `1e73cefd6946a64f160a3a18d41b5877abf3d121aaf88a47903d2bb60d20d1e8` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124219/candidate.csv data/next-013/merge/candidate.csv --out data/scan-0419-verify
→ data/next-013/merge/candidate.csv n=1000 length=124218 vs_base=1W/0L incremental_saved=1 sha256=1e73cefd...
→ merged=124218 saved=1 changed=1
→ verified data/scan-0419-verify/candidate.csv n=1000 cv=124218 sha256=1e73cefd...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/next-013/merge/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124218, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：仅 `scored_0166` 195 → 194（省 1 条）；其余 999 题等长。明细 `data/next-013/merge/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124218/candidate.csv`（SHA-256 `1e73cefd6946a64f160a3a18d41b5877abf3d121aaf88a47903d2bb60d20d1e8`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124218/candidate.csv -m "R11: 124218 = 60091273 base 124219 + scored_0166 195->194 from local slow-cooling next-013 (41 untried hint puzzles x300s, seed 123200, donor-0419); replay 1000/1000 pass, sha256 1e73cefd..."`。
- 回执 ref：**60093450**；提交时间 2026-12-19 04:35:21 UTC（北京 2026-12-19 12:35）；提交后当日剩 95 次额度。
- 回执结果：**COMPLETE，分数 124,218**。当前最佳更新为 124,218。

### 回滚记录

- 回 R10 最佳 124,219：`submissions/submitted-124219/candidate.csv`（ref 60091273，SHA-256 `f11a2a01...`）。
- 回 R9 124,302：`submissions/submitted-124302/candidate.csv`（ref 60089521，SHA-256 `31cc14f7...`）。

## 十五之一、R12 复核与提交：124,215

### 起点与来源

- 起点：R11 当前最佳 124,218（ref 60093450，`submissions/submitted-124218/candidate.csv`，SHA-256 `1e73cefd...`）。
- 同步与派活：`git fetch origin` 后 origin/main 仍为 `1349214`，工作区干净；issue #1 仍 open（standing:true），10 条评论均为既有回报，无新增外部派活，继续按 PLAN 推进。
- 公开前沿扫描：拉取 2026-12-19 04:20–05:20 UTC 更新的公开输出（`data/pull_0519/`：25 份 kernel 输出 + 9 份 dataset）。多份公开整份候选（goodpjw2008 gap-guided-gpu-rebuild、ishankarnick frontier-programs、ozertuu open-frontier、dennis6886 portfolio、boruikang live-intel 等，均 124,218）与当前最佳同分但逐题组成不同：对基线 3W/0L，`scored_0059` 124→123、`scored_0276` 66→65、`scored_0345` 185→184（各短 1 条），其余 997 题等长；本机在另外 3 题上仍保持更短优势，故合并净省 3 条。贡献来源为 `goodpjw2008/santa-2026-dag-lns-programs` 的 `our_programs.csv` 与 `ishankarnick/santa-2026-frontier-programs` 的 `submission.csv`（两者同哈希/同内容，多份公开输出字节级重复，只计一次）。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R11 基线 | `submissions/submitted-124218/candidate.csv` | `1e73cefd6946a64f160a3a18d41b5877abf3d121aaf88a47903d2bb60d20d1e8` |
| 单题补丁（3 题） | `data/scan-0519/patch.csv` | `8192cfa38e581a399b99d188468e5367fe789b1535995b75be9bb2d0a4aa8851` |
| 新候选 | `data/scan-0519/merge/candidate.csv` | `72fee48b2af496fb302431146efc659b11ba5af076065eaffda62e8b610da87f` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124218/candidate.csv --patch data/scan-0519/patch.csv --out data/scan-0519/merge
→ data/scan-0519/patch.csv n=3 length=372 vs_base=3W/0L incremental_saved=3 sha256=8192cfa3...
→ merged=124215 saved=3 changed=3
→ verified data/scan-0519/merge/candidate.csv n=1000 cv=124215 sha256=72fee48b...

python frontier.py submissions/submitted-124218/candidate.csv data/scan-0519/merge/candidate.csv --out data/scan-0519/verify
→ data/scan-0519/merge/candidate.csv n=1000 length=124215 vs_base=3W/0L incremental_saved=3 sha256=72fee48b...
→ merged=124215 saved=3 changed=3
→ verified data/scan-0519/verify/candidate.csv n=1000 cv=124215 sha256=72fee48b...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/scan-0519/merge/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124215, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0059` 124→123、`scored_0276` 66→65、`scored_0345` 185→184（各短 1 条，共省 3 条）；其余 997 题等长。明细 `data/scan-0519/merge/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124215/candidate.csv`（SHA-256 `72fee48b2af496fb302431146efc659b11ba5af076065eaffda62e8b610da87f`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124215/candidate.csv -m "R12: 124215 = 60093450 base 124218 + 3 puzzles shorter (scored_0059 124->123, scored_0276 66->65, scored_0345 185->184, -3) from public 124218 frontier goodpjw2008 dag-lns / ishankarnick frontier-programs (pull 04:20-05:20 UTC); replay 1000/1000 pass, sha256 72fee48b..."`。
- 回执 ref：**60095492**；提交时间 2026-12-19 05:28:56 UTC（北京 2026-12-19 13:28）；提交后当日剩 94 次额度。
- 回执结果：**COMPLETE，分数 124,215**。当前最佳更新为 124,215。

### 回滚记录

- 回 R11 最佳 124,218：`submissions/submitted-124218/candidate.csv`（ref 60093450，SHA-256 `1e73cefd...`）。
- 回 R10 124,219：`submissions/submitted-124219/candidate.csv`（ref 60091273，SHA-256 `f11a2a01...`）。

## 十五之二、R13 复核与提交：124,213

### 起点与来源

- 起点：R12 当前最佳 124,215（ref 60095492，`submissions/submitted-124215/candidate.csv`，SHA-256 `72fee48b...`）。
- 同步与派活：`git fetch origin` 后 origin/main 仍为 `cdd0fcd`，工作区干净；issue #1 仍 open（standing:true），11 条评论均为既有回报，无新增外部派活，继续按 PLAN 推进。
- 公开前沿扫描：拉取 2026-12-19 05:20–06:26 UTC 更新的公开输出（`data/pull_0619/`：20 份 kernel 输出 + 9 份 dataset，约 35 份 `id,program` CSV）。多份公开整份候选（goodpjw2008 gap-guided-gpu-rebuild、ishankarnick/santa-2026-frontier-programs、ozertuu open-frontier、sefacicek46 beam-dict/hyperwalk、dennis6886 portfolio、boruikang live-intel、cosmorin world-1-public-exact 等，多为 124,216）对基线 2W/0L：`scored_0049` 141→140、`scored_0206` 142→141（各省 1 条），其余 998 题等长（本机保留原有优势）。贡献来自 `goodpjw2008/santa-2026-dag-lns-programs` 的 `our_programs.csv` / `public_frontier.csv` 及 `ishankarnick/santa-2026-frontier-programs` 的 `submission.csv`（同哈希/同内容，多份公开输出字节级重复，只计一次）。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R12 基线 | `submissions/submitted-124215/candidate.csv` | `72fee48b2af496fb302431146efc659b11ba5af076065eaffda62e8b610da87f` |
| 单题补丁（2 题） | `data/scan-0619/patch.csv` | `0c8882b42d44c1a43c14bb3f2ae5624a6f42b3c919db60c4ee45a912121540a4` |
| 新候选 | `data/scan-0619/merge/candidate.csv` | `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee` |

### 复核命令与逐题差异

```
python frontier.py submissions/submitted-124215/candidate.csv --patch data/scan-0619/patch.csv --out data/scan-0619/merge
→ data/scan-0619/patch.csv n=2 length=281 vs_base=2W/0L incremental_saved=2 sha256=0c8882b4...
→ merged=124213 saved=2 changed=2
→ verified data/scan-0619/merge/candidate.csv n=1000 cv=124213 sha256=5c8eee6f...

python frontier.py submissions/submitted-124215/candidate.csv data/scan-0619/merge/candidate.csv --out data/scan-0619/verify
→ data/scan-0619/merge/candidate.csv n=1000 length=124213 vs_base=2W/0L incremental_saved=2 sha256=5c8eee6f...
→ merged=124213 saved=2 changed=2
→ verified data/scan-0619/verify/candidate.csv n=1000 cv=124213 sha256=5c8eee6f...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/scan-0619/merge/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124213, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0049` 141→140、`scored_0206` 142→141（各省 1 条，共省 2 条）；其余 998 题等长。明细 `data/scan-0619/merge/audit.csv`。

### 提交与回执

- 备份：`submissions/submitted-124213/candidate.csv`（SHA-256 `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124213/candidate.csv -m "R13: 124213 = 60095492 base 124215 + 2 puzzles shorter (scored_0049 141->140, scored_0206 142->141, -2) from public 124216 frontier goodpjw2008 dag-lns-programs / ishankarnick frontier-programs (pull 05:20-06:26 UTC); replay 1000/1000 pass, sha256 5c8eee6f..."`。
- 回执 ref：**60098185**；提交时间 2026-12-19 06:34:23 UTC（北京 2026-12-19 14:34）；提交后当日剩 93 次额度。
- 回执结果：**COMPLETE，分数 124,213**。当前最佳更新为 124,213。

### 回滚记录

- 回 R12 最佳 124,215：`submissions/submitted-124215/candidate.csv`（ref 60095492，SHA-256 `72fee48b...`）。
- 回 R11 124,218：`submissions/submitted-124218/candidate.csv`（ref 60093450，SHA-256 `1e73cefd...`）。

## 十五之三、R14 复核与提交：124,212

### 起点与来源

- 起点：R13 当前最佳 124,213（ref 60098185，`submissions/submitted-124213/candidate.csv`，SHA-256 `5c8eee6f...`）。
- 同步与派活：`git fetch origin` 因 TLS 握手抖动失败，issue #1 仍 open（standing:true），按持续任务推进；先提交逐题台账（commit `6cc65e5`），恢复后回帖。
- 公开前沿扫描：`data/pull_0650/`（06:26–07:15 UTC 期间拉取的两份完整 kernel 输出：`ghazarosbarseghyan91/santa-2026-verified-merge`、`prvsiyan/santa-is-not-happy`，另含 amanatar/banany338/leoprovorov/omralinovtllama/rizz01107 代码，无程序表；dataset `leoprovorov/santa-2026-ice-and-fire-programs` 只下到 partial zip 未用）。对 124,213 逐题回放：`ghazarosbarseghyan91` 的 `submission.csv`（整份 124,215，1W/4L）里 `scored_0059` 123→122；`prvsiyan` 的 `submission.csv` 为 124,216 无更短（其 `programs.json.xz` 为每题目 1 条，即该提交本身）。另外 `prvsiyan` kernel 附带 `lns.cpp` / `poolc.cpp` / `relink.py` / `source_table.csv` 等工具，留作后续逐题优化参考。

### 输入与哈希

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R13 基线 | `submissions/submitted-124213/candidate.csv` | `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee` |
| 单题补丁（1 题） | `data/scan-0650b/patch.csv` | `1f101b007d597fed27eb40ee59b9012a00354402d34bbb46ba250e4e6162123d` |
| 新候选 | `data/scan-0650b/merge/candidate.csv` | `ed3461dac3278fab1f7645ba7bbf19af45795eb9047ae3c591e08548c0c273a2` |

### 复核命令与逐题差异

```
python frontier.py submissions/local-124213/candidate.csv --patch data/scan-0650b/patch.csv --out data/scan-0650b/merge
→ patch n=1 length=122 vs_base=1W/0L incremental_saved=1 sha256=1f101b00...
→ merged=124212 saved=1 changed=1
→ verified data/scan-0650b/merge/candidate.csv n=1000 cv=124212 sha256=ed3461da...

python verify.py verify --submission D:/space/codex/data/scan-0650b/merge/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124212, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0059` 123→122（省 1 条）；其余 999 题等长。

### 提交与回执

- 备份：`submissions/submitted-124212/candidate.csv`（SHA-256 `ed3461dac3278fab1f7645ba7bbf19af45795eb9047ae3c591e08548c0c273a2`）。
- 命令：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124212/candidate.csv -m "124212: scored_0059 123->122 from ghazarosbarseghyan91/santa-2026-verified-merge public submission.csv (merged on 124213 base, frontier 1W/0L sha ed3461da, verify valid 1000 rows 0 fail). Per-puzzle campaign batch R14."`。
- 回执 ref：**60099909**；提交时间 2026-12-19 07:22:48 UTC（北京 2026-12-19 15:22）；提交后当日剩 92 次额度。
- 回执结果：**COMPLETE，分数 124,212**。当前最佳更新为 124,212。

### 回滚记录

- 回 R13 最佳 124,213：`submissions/submitted-124213/candidate.csv`（ref 60098185，SHA-256 `5c8eee6f...`）。
- 回 R12 124,215：`submissions/submitted-124215/candidate.csv`（ref 60095492，SHA-256 `72fee48b...`）。

## 十五之四、R15 复核与提交：124,211

> 执行说明：本轮与并发的逐题战役会话同时在机运行；自动化侧完成新公开前沿拉取、逐题回放、合并、双校验与提交，并按回执写回记录。

- 起点：当前最佳 124,212（ref 60099909，`submissions/submitted-124212/candidate.csv`，SHA-256 `ed3461dac3278fab1f7645ba7bbf19af45795eb9047ae3c591e08548c0c273a2`）。
- 同步与派活：`git fetch origin` 多次遇 TLS 握手失败；本地 HEAD/origin/main 为 `e901988`（R14 记录已推送）。issue #1 仍 open（standing:true），13 条评论中最新 7862728281 为宝砸逐题优化战役新指示（不逐分挤牙膏、逐题记账，见 `work/PER_PUZZLE_PROTOCOL.md`），7863221037 为 R14 回报，无其他新派活。
- 公开前沿扫描：拉取 2026-12-19 06:55–07:33 UTC 更新的 12 份 kernel 输出 + 5 份 dataset（`data/pull_wb0733/`，清单 `data/pull_wb0733_refs_k2.txt` / `_d2.txt`）。多份公开整份候选已到 124,214：`goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-124-214`、`ozertuu/santa-2026-open-frontier-lb-124-214`、`dennis6886/santa-2026-public-program-portfolio`、`sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-124-214`、`cosmorin/santa-2026-world-1-public-exact-124-214`、`gamerdsinghvi/santa-2026-triwalk-live-annealing-lb-124-215`，以及 `goodpjw2008/santa-2026-dag-lns-programs` / `sefacicek46/santa-2026-hyperwalk-programs-127988` 等 dataset。逐题回放基线 124,212：唯一收益 `scored_0238` 129→128（多份输出同程序，只计一次）；`boruikang` / `akibshaikh07` / `girrajjangid` / `farshidamira` 等 124,216–124,308 输出 0 胜。
- 输入与哈希：

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R14 基线 | `submissions/submitted-124212/candidate.csv` | `ed3461dac3278fab1f7645ba7bbf19af45795eb9047ae3c591e08548c0c273a2` |
| 单题补丁（1 题） | `data/scan-wb0733/patch.csv` | `5358809497aa4754302d64b5d117ac35228de83211c87136bfc13dd5043c5860` |
| 新候选 | `submissions/local-124211/candidate.csv`（= `submitted-124211/candidate.csv`） | `c6210e810f28e5602112962379a8ba2d72efdf44fff633d195b489324e7bf9e9` |

- 复核命令与结果：

```
python frontier.py submissions/submitted-124212/candidate.csv --patch data/scan-wb0733/patch.csv --out submissions/local-124211
→ patch n=1 length=128 vs_base=1W/0L incremental_saved=1 sha256=53588094...
→ merged=124211 saved=1 changed=1
→ verified submissions/local-124211/candidate.csv n=1000 cv=124211 sha256=c6210e81...

python verify.py verify --submission D:/space/codex/submissions/submitted-124211/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124211, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0238` 129→128（省 1 条）；其余 999 题等长。明细 `data/scan-wb0733.log` / `data/scan-wb0733/`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124211/candidate.csv -m "R15: 124211 = 60099909 base 124212 + scored_0238 129->128 from public 124214 frontier ... sha256 c6210e81..."`（TLS 抖动重试 6 次后成功）。
  - 回执 ref **60100707**，提交时间 2026-12-19 07:41:59 UTC（北京 2026-12-19 15:42）；提交后当日剩 91 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,211**。
- 备份：`submissions/submitted-124211/candidate.csv`（SHA-256 `c6210e810f28e5602112962379a8ba2d72efdf44fff633d195b489324e7bf9e9`）。
- 回滚点：
  - 回上一最佳 124,212 → `submissions/submitted-124212/candidate.csv`（ref 60099909，SHA-256 `ed3461da...`）
  - 回 R13 124,213 → `submissions/submitted-124213/candidate.csv`（ref 60098185，SHA-256 `5c8eee6f...`）
- 附加本地慢试验（未产生提交）：`data/camp2-wb01` 对 32 道提示差 ≥2 的题（`liuzewen123/santa-2026-lengths-124053`，`data/camp2-wb01_ids.txt`）用 triwalk 6 配置 × 2 种子 × 240s × 32 并行 = 64 次真实运行，0 变短（runs=64, errors=0, invalid=0, shorter_reported=0），saved=0。

## 十五之五、R16 复核与提交：124,210

- 起点：当前最佳 124,211（ref 60100707，`submissions/submitted-124211/candidate.csv`，SHA-256 `c6210e810f28e5602112962379a8ba2d72efdf44fff633d195b489324e7bf9e9`）。
- 同步与派活：`git fetch origin` 正常，本地 HEAD = origin/main = `e064cb6`（C2 逐题台账已推送）；工作区仅并行会话遗留未跟踪 `cross_chain.py`（未动）。issue #1 仍 open（standing:true），15 条评论最新 7863330297 为本机 R15 回报，无新外部派活，按持续任务推进。
- 公开前沿扫描：拉取 2026-12-19 07:36–08:01 UTC 更新的 22 份 kernel 输出（OK 22）+ 6 份 dataset（OK 5，`leoprovorov/ice-and-fire` 已在前批拉过完整版），落到 `data/pull_0801/`。多份公开整份候选已到 124,213：`ghazarosbarseghyan91/santa-2026-kg-state` `best.csv`、`ishankarnick/santa-2026-frontier-programs` `submission.csv`、`ozertuu/santa-2026-sota-portfolio-programs` `best_programs.csv`、`sefacicek46/santa-2026-hyperwalk-programs-127988` `best_programs.csv`、`dennis6886/santa-2026-public-program-portfolio` `submission.csv`、`ozertuu/santa-2026-open-frontier-lb-124-213`、`sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-124-213`、`eldlabl0/santa-s-not-real` 等（多份同程序只计一次）。逐题回放基线 124,211：唯一收益 `scored_0733` 86→85（省 1 条）；`akibshaikh07` / `jinusun` / `proamari` / `leoprovorov` 等 124,214 输出 0 胜。

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R15 基线 | `submissions/submitted-124211/candidate.csv` | `c6210e810f28e5602112962379a8ba2d72efdf44fff633d195b489324e7bf9e9` |
| 单题补丁（1 题） | `data/scan-0801/patch.csv` | `97f5b9523becfc4c173099d2b54cc9d900fa47d47d392b0d9fcc566a33b05d9e` |
| 新候选 | `submissions/submitted-124210/candidate.csv`（= `data/scan-0801/merge/candidate.csv`） | `2c83cf8c47645b3485127c2eb799a3a8a62bb763c74dba5cc399495f138e435d` |

- 复核命令与结果：

```
python frontier.py submissions/submitted-124211/candidate.csv --patch data/scan-0801/patch.csv --out data/scan-0801/merge
→ patch n=1 length=85 vs_base=1W/0L incremental_saved=1 sha256=97f5b952...
→ merged=124210 saved=1 changed=1
→ verified data/scan-0801/merge/candidate.csv n=1000 cv=124210 sha256=2c83cf8c...

python frontier.py data/scan-0801/merge/candidate.csv --out data/scan-0801/recheck
→ merged=124210 saved=0 changed=0

python verify.py verify --submission D:/space/codex/data/scan-0801/merge/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124210, n_failures=0, missing/extra/dup 均为空
```

- 逐题差异：`scored_0733` 86→85（省 1 条）；其余 999 题等长。明细 `data/scan-0801/`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124210/candidate.csv -m "R16: 124210 = 124211 base + scored_0733 86->85 from public 124213 frontier ... sha256 2c83cf8c..."`。
  - 回执 ref **60101982**，提交时间 2026-12-19 08:10:52 UTC（北京 16:10）；当日剩 90 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,210**。
- 备份：`submissions/submitted-124210/candidate.csv`（SHA-256 `2c83cf8c47645b3485127c2eb799a3a8a62bb763c74dba5cc399495f138e435d`）。
- 回滚点：回上一最佳 124,211 → `submissions/submitted-124211/candidate.csv`（ref 60100707，SHA-256 `c6210e81...`）。
- 并行本地批：`data/camp-gc-gap1-01`（86 道 hint gap=1 题 × 300s × 28 线程，seed 810001，base 124211，mode mix）运行中/结果见下轮记录；逐题战役台账 `work/PER_PUZZLE_LEDGER.md` 仍为 C1+C2（待 C3 批追加）。

## 十五之六、R17 复核与提交：124,209（本地逐题求解器首胜）

- 起点：当前最佳 124,210（ref 60101982，`submissions/submitted-124210/candidate.csv`，SHA-256 `2c83cf8c...`）。
- 本地逐题批 `data/camp-gc-gap1-01`：86 道 hint gap=1 题（`data/hint_gap1_ids.txt`，来自 `liuzewen123/santa-2026-lengths-124053` 相对本地更短的题）用 `gc.exe` 慢冷 × 300s/题 × 28 线程，seed 810001，base 124211，mode mix；86 jobs 实际 1201.9s 跑完：56 R + 30 未调度值集(V)，0 非法，**首个严格更短：`scored_0757` 118→117**（省 1 条，`data/camp-gc-gap1-01/patch.csv` sha256 `e8163d0eaf6f68ebd26d1f0dac6668c95a385e748de5c93978db9f1598b7ef80`）。
- 合并到 R16 已提交 124,210 之上（`frontier.py submissions/submitted-124210/candidate.csv --patch data/camp-gc-gap1-01/patch.csv --out data/camp-gc-gap1-01/merge2`）→ 1W/0L、`merged=124209 saved=1 changed=1`、sha256 `b9a8ef7705840214c2562a3beb286abb64f42e93a16fec3332ae8bcb91649c20`；二次 frontier 0 变化；`verify.py` → `valid=true`、`rows=1000`、`total_instructions=124209`、`n_failures=0`。
- 提交：ref **60102473**，2026-12-19 08:23:18 UTC（北京 16:23），COMPLETE publicScore **124,209**；当日剩 89 次。备份 `submissions/submitted-124209/candidate.csv`。
- 说明：本批证明长预算慢冷对 gap=1 提示题并非全饱和（C2 攻 32 道 gap≥2 全 0 胜，gap=1 86 题出了 1 题 1 步）；逐题台账 C3 批将如实记账（含来源、耗时、结果）供 Muse 审查。
- 回滚点：回 R16 124,210 → `submissions/submitted-124210/candidate.csv`（ref 60101982）。

## 十五之七、R18 复核与提交：124,207

- 起点：当前最佳 124,209（ref 60102473，`submissions/submitted-124209/candidate.csv`，SHA-256 `b9a8ef7705840214c2562a3beb286abb64f42e93a16fec3332ae8bcb91649c20`）。
- 同步与派活：`git fetch origin` 后本地 HEAD = origin/main = `8381fc8`（C3 台账已推送），工作区仅未跟踪 `cross_chain.py`（未动）；issue #1 仍 open（standing:true），22 条评论最新 7864010942 为本机 C4 回复，无新外部派活 → 持续推进。
- 公开前沿扫描：`data/pull_0919/`（08:44–09:17 UTC 更新的 17 份 kernel 输出 OK 17 + 8 份 dataset 程序表 OK 8）。多份公开整份候选已到 124,211：`goodpjw2008/santa-2026-dag-lns-programs` `our_programs.csv`、`ozertuu/santa-2026-sota-portfolio-programs` `best_programs.csv`、`sefacicek46/santa-2026-hyperwalk-programs-127988` `best_programs.csv`、`dennis6886/santa-2026-public-program-portfolio` `submission.csv`、`banany338`、`eldlabl0`、`jinusun`、`ozertuu open-frontier`、`sefacicek46 hyperwalk` 等同一程序；逐题回放基线 124,209：唯一收益 `scored_0332` 128→126（省 2 条，patch `data/scan-0919/patch.csv` sha256 `0d12fbd45e4ee5be560928f26880047b3b4d6ec4747007f80d7d183867278ede`），其余 999 题等长、0 非法。

| 用途 | 本机路径 | SHA-256 |
|---|---|---|
| R17 基线 | `submissions/submitted-124209/candidate.csv` | `b9a8ef7705840214c2562a3beb286abb64f42e93a16fec3332ae8bcb91649c20` |
| 单题补丁（1 题） | `data/scan-0919/patch.csv` | `0d12fbd45e4ee5be560928f26880047b3b4d6ec4747007f80d7d183867278ede` |
| 新候选 | `submissions/submitted-124207/candidate.csv`（= `data/round-0919/candidate.csv`） | `fadc7bd94bb911f96ca8260788d036f81e82aebffefe375f0f37d7d47ae6cb87` |

- 复核命令与结果：

```
python frontier.py submissions/submitted-124209/candidate.csv --patch data/scan-0919/patch.csv --out data/round-0919
→ patch n=1 length=126 vs_base=1W/0L incremental_saved=2 sha256=0d12fbd4...
→ merged=124207 saved=2 changed=1
→ verified data/round-0919/candidate.csv n=1000 cv=124207 sha256=fadc7bd9...

python frontier.py submissions/submitted-124209/candidate.csv data/round-0919/candidate.csv --out data/recheck-0919
→ 1W/0L incremental_saved=2 → merged=124207 saved=2 changed=1 → 同 SHA-256 fadc7bd9...

python verify.py verify --submission D:/space/codex/data/round-0919/candidate.csv --puzzles D:/space/codex/data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124207, n_failures=0, missing/extra/dup 均为空, min_instr=2, max_instr=265
```

- 逐题差异：`scored_0332` 128→126（省 2 条）；其余 999 题等长。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124207/candidate.csv -m "R18: 124207 = 124209 base + scored_0332 128->126 (-2) ... sha256 fadc7bd9..."`。
  - 回执 ref **60105045**，提交时间 2026-12-19 09:24:59 UTC（北京 17:24）；提交后当日剩 87 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,207**。
- 备份：`submissions/submitted-124207/candidate.csv`（SHA-256 `fadc7bd94bb911f96ca8260788d036f81e82aebffefe375f0f37d7d47ae6cb87`）。
- 回滚点：回上一最佳 124,209 → `submissions/submitted-124209/candidate.csv`（ref 60102473，SHA-256 `b9a8ef77...`）。

## 十五之八、R19 复核与提交：124,200

- 起点：当前最佳 124,207（ref 60105045，`submissions/submitted-124207/candidate.csv`，SHA-256 `fadc7bd94bb911f96ca8260788d036f81e82aebffefe375f0f37d7d47ae6cb87`）。
- 同步与派活：`git fetch origin` 后 origin/main 前进到 `7e10d58`（`reviews/call-codex-2026-12-19-2100.md`：Bibi 喊 Codex 额度恢复、基于 124,207 出下一轮方案），本地 main 与 origin 一致、工作区仅未跟踪 `cross_chain.py`（未动）。issue #1 仍 open（standing:true），最新评论 7868251176 是 Bibi 喊 Codex 的方案请求，不是给 WorkBuddy 的新派活 → 按持续任务继续推进。
- 公开前沿扫描：拉取 13:40–13:55 UTC 公开输出到 `data/pull_1340/`（9 kernel + 10 dataset）与 `data/pull_1349/`（15 kernel），公开整份候选已到 124,204 / 124,206（`goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-124-204`、`ozertuu/santa-2026-open-frontier-lb-124-204`、`sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-124-204`、`cosmorin/santa-2026-world-1-public-exact-124-204`、`jinusun/santa-2026-lb-124-204-register-wall-atlas`、`boruikang/santa-2026-live-intel-frontier-lb-124-206`、`viktorbarbarich` 124-206 系列、`dennis6886` portfolio、`proamari`、`sameershaikh27`、`leoprovorov` 等）。逐题回放基线 124,207：5 题更短共省 7 条（patch `data/scan-wb1353a/patch.csv` sha256 `3bdc5651d3e2d2633bf641f82ea9fd44549762cba6e7b2afb55fefbcc639489f`）：

| 题 | 旧 → 新 | 来源 |
|---|---|---|
| `scored_0040` | 161 → 160 | boruikang live-intel / 124-204 系列同程序 |
| `scored_0157` | 140 → 139 | 同上 |
| `scored_0206` | 141 → 139 | 同上（省 2） |
| `scored_0350` | 50 → 48 | 同上（省 2） |
| `scored_0934` | 133 → 132 | 同上 |

- 复核命令与结果：

```
python frontier.py submissions/submitted-124207/candidate.csv --patch data/scan-wb1353a/patch.csv --out data/round-1353
→ patch n=5 length=618 vs_base=5W/0L incremental_saved=7 sha256=3bdc5651...
→ merged=124200 saved=7 changed=5
→ verified data/round-1353/candidate.csv n=1000 cv=124200 sha256=1e227036...

cd D:/WorkBuddy/Claw/santa-2026
python verify.py verify --submission D:/space/codex/data/round-1353/candidate.csv --puzzles data/puzzles.csv
→ valid=true, rows=1000, total_instructions=124200, n_failures=0, missing/extra/dup 均为空, min_instr=2, max_instr=265
```

- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124200/candidate.csv -m "R19: 124200 = 124207 base + 5 puzzles shorter (-7) ... sha256 1e227036..."`。
  - 回执 ref **60116440**，提交时间 2026-12-19 13:56:05 UTC（北京 21:56）；提交后当日剩 86 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,200**。
- 备份：`submissions/submitted-124200/candidate.csv`（SHA-256 `1e227036d2eca079d3a818b3f4b021439aa1faabbf78d566c0c1e16388e30681`）。
- 回滚点：回上一最佳 124,207 → `submissions/submitted-124207/candidate.csv`（ref 60105045，SHA-256 `fadc7bd9...`）。
- 并行本地批（本机另一会话）：`data/camp-gc-gap1-02`（86 道 hint gap=1 题 × gc 240s × 28 线程，seed 910001，base 124207）62 R + 24 V、0 非法、0 胜；本机本会话另起 `data/camp-gc-gap2-02`（32 道 hint gap≥2 题 × gc 300s × 28 线程，seed 920001，base 124207，mode mix）：15 R + 17 V、0 非法、0 胜（633.3s），saved=0。

## 十六、当前最佳与下一步

## R20 详情（2026-12-19）

- 起点：R19 当前最佳 124,200（ref 60116440，`submissions/submitted-124200/candidate.csv`，SHA-256 `1e227036...`）；本自动化工作基线为 R18 124,207（ref 60105045，`submissions/submitted-124207/candidate.csv`，SHA-256 `fadc7bd9...`）。
- 公开前沿扫描：`data/pull_1349/`（重新拉取 09:26–13:47 UTC 更新的 25 kernel OK + 12 dataset OK）。逐题回放基线 124,207 得 6 题更短共省 8：`scored_0040` 161→160、`scored_0157` 140→139、`scored_0206` 141→139、`scored_0350` 50→48、`scored_0694` 140→139、`scored_0934` 133→132（patch `data/scan-1349/patch.csv` sha256 `f52bbfe1132df840c233be8085ba54fb30b97c118d7b497129b32ce390c4c211`）。其中 `scored_0694` 140→139 来自 `goodpjw2008/santa-2026-dag-lns-programs` `our_programs.csv` / `ozertuu/santa-2026-sota-portfolio-programs` `best_programs.csv`（公开整份 124,203），并行会话 R19 只取了 5 题（省 7），本批补齐第 6 题。
- 复核：`frontier.py submissions/submitted-124207/candidate.csv --patch data/scan-1349/patch.csv --out data/round-1349` → `6W/0L`、`merged=124199 saved=8 changed=6`、sha256 `aa22c787000afce159d6b8d4be2c76d0f605ace30bbe3e6ce0032e34f61eb134`；二次 `frontier.py` 全量回放同哈希 0 变化；独立 `verify.py` → `valid=true`、`rows=1000`、`total_instructions=124199`、`n_failures=0`。
- 提交：本机 CLI ref **60116925**（2026-12-19 14:04:36 UTC，北京 22:04，当日剩 85 次），COMPLETE publicScore **124,199**；同一候选 sha `aa22c787...` 另由并行会话以 ref **60116938**（14:04:49 UTC，标注 R20 = R19 124,200 + `scored_0694` 140→139）同时提交，亦 COMPLETE 124,199（同分不重复计益）。备份 `submissions/submitted-124199/candidate.csv`。
- 回滚点：回 R19 124,200 → `submissions/submitted-124200/candidate.csv`（ref 60116440，SHA-256 `1e227036...`）；回 R18 124,207 → `submissions/submitted-124207/candidate.csv`（ref 60105045）。

## 十六、当前最佳与下一步

- 当前最佳：**124,199**（60116938 / 60116925，COMPLETE）。R0 基线 1,490,379；历史版本 124,423 → 124,315 → 124,314 → 124,313 → 124,311 → 124,309 → 124,306 → 124,305 → 124,304 → 124,303 → 124,302 → 124,219 → 124,218 → 124,215 → 124,213 → 124,212 → 124,211 → 124,210 → 124,209 → 124,207 → 124,200 → 124,199。
- 下一步：继续按 `work/PER_PUZZLE_PROTOCOL.md` 逐题优化 1000 道计分题（本地累计、逐题台账交 Muse 审查）；同时继续扫描新公开前沿。提交纪律不变：只在总分下降且全量回放通过时提交，保留 CSV 备份与回滚记录。
- 口径更新（2026-12-19 22:07，宝砸）：「只本地跑、不提交 Kaggle」，本地 frontier + verify 双校验通过即可作为分数依据；提交动作暂缓，但每轮优化方案与结果继续写入 `work/REPORT.md` / `work/ROUNDS.md` 并 push，供 Muse 监督。

## 十七、R20 后本地零收益轮（2026-12-19 22:19–22:40）

- 起点/当前最佳：124,199（ref 60116925/60116938 COMPLETE，`submissions/submitted-124199/candidate.csv`，SHA-256 `aa22c787000afce159d6b8d4be2c76d0f605ace30bbe3e6ce0032e34f61eb134`）；本轮复锚 `frontier.py` n=1000 cv=124199 同哈希，`verify.py` valid=true rows=1000 total=124199 n_failures=0。
- 同步与派活：origin/main `6e8ac8c`，工作区仅未跟踪 `cross_chain.py`（未动）；issue #1 open（standing:true），最新评论 7868485511 为 R20 回报，无新派活。
- 公开前沿：`data/pull_wb2220/`（14:00–14:23 UTC，14 kernel + 11 dataset）+ `data/pull_wb2238/`（14:31–14:35 UTC，1 kernel + 2 dataset），公开整份 124,203；对 124,199 逐题回放 `TOTAL wins 0 gain 0`（全部 CSV shorter=0）。program-pool 数据集下载多次 404，未扫描。
- 本地实验：`rewrite.py` 全量 0 saved（new_values 22,856,117，simultaneous_tests 170，feasible 0）；并行会话 `data/camp-gc-gap1-03`（86 gap=1 题 × gc 300s × 24 线程，seed 950001）0 胜；本会话 `data/camp-tri-gap1-wb01`（86 gap=1 题 × triwalk 120s × 2 配置，seed 222001，28 并行）：86 runs、0 errors、0 invalid、0 shorter。
- 结论：零收益轮，未提交、未改最佳；最佳保持 124,199，下一目标 124,198。

## 十八、R21 本地验证 124,197（2026-12-19 23:19–23:59，未提交 Kaggle）

- 口径：按宝砸 2026-12-19 22:07 指示「本地跑、不提交 Kaggle」，本轮只做本地优化与双校验，不消耗提交额度；成绩以本地 `frontier.py` + `verify.py` 双回放为证据。
- 起点：本地/Kaggle 已确认最佳 124,199（ref 60116925 / 60116938 COMPLETE，`submissions/submitted-124199/candidate.csv`，SHA-256 `aa22c787000afce159d6b8d4be2c76d0f605ace30bbe3e6ce0032e34f61eb134`）。
- 同步与派活：origin/main 快进到 `782071f`（含 Bibi 新方案 `PLAN-BIBI.md` 与并行会话零收益记录 `13885ff`），工作区仅未跟踪 `cross_chain.py`（未改）；issue #1 新派活评论 7869512856（Bibi 23:16：前沿扫描加密、本地求解并行、结构实验试点、有改进就合并保持下降）。
- 公开前沿加密扫描（0 胜）：`data/pull_wb1520d`（ishankarnick/santa-2026-frontier-programs 15:07 更新）、`data/pull_wb1526`（leoprovorov/cut-regrow-value-set-search 15:21 更新）、`data/pull_wb1534d`（ishankarnick 15:25 + leoprovorov ice-and-fire 15:21）、`data/pull_wb1557k`（omralinovtllama 15:53、akibshaikh07 15:39、quantilimitedcrystal 15:47）、`data/pull_wb1557d`（ishankarnick 15:42）——全部 1000 行整份对 124,199 `shorter=0`，公开整份仍 124,203。另复查 `pull_wb1504`/`1504d`/`1459`/`1440`/`1440d`/`1432`/`1432d` 亦 0 胜。
- 本地慢冷批次（有收益）：`data/camp-gc-gap-wb2319`（56 道 hint gap>0 题 × gc 360s × 2 rep（base/mix eqlength 变体）× 20 线程，seed 231901，base 124,199）：112 jobs、95 R + 17 V、0 非法、2 胜 0 负，`scored_0576` 151→150、`scored_0875` 152→151（各 −1，均从原解缩短），耗时 2195.2s。patch `data/camp-gc-gap-wb2319/patch.csv` SHA-256 `07b0b2536f555b7a0884e952e06363ebf96b28dbdcf62a6686c102bacd9450a3`。
- 结构实验：`cross_chain.py` 跨分支共享节点拆除重接（PLAN 下一轮方案 1，CP-SAT）——试点 12 道 PLAN 指定题（`data/cc-wb2319-*`，--seconds 6，parents 2，extra 30）480 窗口：465 INFEASIBLE + 15 UNKNOWN，0 胜；扩大到 gap>0 + 最长 30 题共 83 题（`data/cc-wb2319b-*`，--seconds 8，parents 2，extra 60）6,192 窗口（82 题完成、1 题仍在跑）：5,235 INFEASIBLE + 957 UNKNOWN，0 胜，字段 `best<before` 计 0。
- 复核（双校验）：
  - `python frontier.py submissions/submitted-124199/candidate.csv --patch data/camp-gc-gap-wb2319/patch.csv --out data/verify-wb2319` → patch 2W/0L incremental_saved=2，`merged=124197 saved=2 changed=2`，`verified data/verify-wb2319/candidate.csv n=1000 cv=124197 sha256=8f2d78857596f5efeda35966731cc1c4457d30757a5797195d0478c7b19dd49b`。
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/camp-gc-gap-wb2319/merge/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, total_instructions=124197, n_failures=0, missing/extra/dup 均为空, min_instr=2, max_instr=265`。
  - 三份候选（merge、verify 输出、备份）SHA-256 一致：`8f2d78857596f5efeda35966731cc1c4457d30757a5797195d0478c7b19dd49b`。
- 备份：`submissions/local-verified-124197/candidate.csv`（SHA-256 同上）；未提交 Kaggle（无回执 ref）。
- 回滚点：回 Kaggle 已确认最佳 124,199 → `submissions/submitted-124199/candidate.csv`（ref 60116925/60116938，SHA-256 `aa22c787...`）。
- 当前状态：本地验证最佳 **124,197**（未提交）；Kaggle 已确认最佳 124,199；下一目标 124,196。后续按 `PLAN-BIBI.md` P0 推进隐藏基数检测与结构性降法。
- 本会话附加零收益实验：公开前沿 `data/pull_wb2325/2335/2342/2353/2358` 与 14:23 版 program-pool（23,721 条程序）对 124,199 均 0 胜；公开等长异构变体池 `data/wb_pubvariants.jsonl`（106 题、414 条）；变体起点 triwalk `data/camp-tri-var-gap2-wb01`（39 题 ×150s ×2 配置，seed 232501，39 runs 0 缩短）与 `data/camp-tri-var-gap1-wb01`（67 题 ×110s，seed 232601，67 runs 0 缩短）；同候选备份 `submissions/local-124197/candidate.csv`（sha `8f2d7885...`）。

## 二十、R22 本地验证 124,194（2026-12-20 00:19–00:37，未提交 Kaggle）

- 口径：遵照宝砸 2026-12-19 22:07 / 23:40 指示「只本地跑、不提交 Kaggle」，本轮只做本地优化与双校验，不消耗提交额度、无回执 ref；按宝砸 23:25 指示每轮（含零收益实验）结果写入 `work/REPORT.md` / `work/ROUNDS.md` 并 push，供 Muse/Bibi 监督。
- 起点：本地验证最佳 124,197（`submissions/local-verified-124197/candidate.csv`，SHA-256 `8f2d7885...`，无 Kaggle ref）；Kaggle 已确认最佳仍 124,199（ref 60116925/60116938 COMPLETE）。
- 同步与派活：`git fetch` 后 origin/main = `264c3a7`（无新提交）；工作区仅未跟踪 `cross_chain.py`（未动）；issue #1 仍 open（standing:true），31 条评论，最新 7870155791 为本自动化 R21 回报，无新外部派活。
- 公开前沿 10 分钟级扫描（有收益）：16:20 UTC 拉取 `data/pull_wb1622/`——5 个 16:03–16:20 UTC 新 kernel 输出（goodpjw2008 gap-guided-gpu-rebuild-lb-124-200、ozertuu open-frontier-lb-124-200、sefacicek46 beam-dict-open-frontier-lb-124-200、sefacicek46 hyperwalk-pollard-rho-lb-124-200、boruikang live-intel-frontier-lb-124-203）+ 4 个更新数据集（ozertuu santa-2026-sota-portfolio-programs 16:17、ishankarnick frontier-programs 16:17、sefacicek46 hyperwalk-programs-127988 16:17、boruikang leaderboard-and-baseline-intel 16:03）；`ghazarosbarseghyan91/santa-2026-program-pool`（15:54 更新）下载仍 404 未扫。逐题回放 124,197 得 2 题更短共省 3：`scored_0400` 210→208、`scored_0677` 211→210（ozertuu/sota-portfolio、sefacicek46/hyperwalk 与两份 kernel 输出 4 份同程序，公开整份 124,200）；patch `data/scan-wb1622/patch.csv` SHA-256 `133e8dd69bacf764289284c89c664e0fb5af7b8db64707b068d88676eef110fa`。
- 双校验通过：
  - `python frontier.py submissions/local-verified-124197/candidate.csv --patch data/scan-wb1622/patch.csv --out data/round-wb1622` → patch 2W/0L `incremental_saved=3`，`merged=124194 saved=3 changed=2`，sha256 `e54faa13d6f8794167d3f17e5a719fac274d9fd711fa9d137554217f853e339f`。
  - 二次 `python frontier.py data/round-wb1622/candidate.csv --out data/round-wb1622-recheck` → `n=1000 cv=124194`，merged 0 变化同哈希。
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/round-wb1622/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, total_instructions=124194, n_failures=0, missing/extra/dup 均为空, min_instr=2, max_instr=265`。
- 备份：`submissions/local-verified-124194/candidate.csv`（SHA-256 同 `e54faa13...`）；按口径未提交 Kaggle（无 ref）。回滚点：`submissions/local-verified-124197/candidate.csv`（本地 124,197）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116925/60116938 COMPLETE）。
- 附加实验 1（PLAN-BIBI P0② 隐藏基数检测首版，0 收益）：新增 `data/radix_wb1625.py`，全量扫 1000 题（候选 B 取 T//q±1，q=2..16，另加差集 GCD 因子；判定 |T mod B|≤16 且商 2..16 覆盖 ≥max(3, 60% 目标) 且 B≥32）。严格阈值下检出 3 题：`scored_0149`（B=156，目标 6，4 命中）、`scored_0901`（B=183，目标 6，4 命中）、`scored_0892`（B=32，8/8 命中）；其中基数缺失（B 及 k×B(k≤16) 均未出现在当前最佳程序中间值）2 题：`scored_0149`（程序 16 条）、`scored_0901`（17 条）。清单 `data/radix_wb1625.json`。局限：严格阈值下命中面窄、部分目标余数偏大（141/148/180 等），本轮仅完成检测清单，未实现「强制建 hub 分支」求解器改造，不虚报收益；下步放宽/换检测式后再试点。
- 附加实验 2（本地慢冷，0 收益）：`data/camp-gc-gap2-wb1625`（32 道 `data/gap2_ids.txt` hint gap≥2 题 × gc 240s × 24 线程 × 1 rep，seed 162501，base 124,194，mode mix）：32 jobs，14 R + 18 V、0 非法、0 胜（515.0s）。
- 当前状态：本地验证最佳 **124,194**（未提交，无 ref）；Kaggle 已确认最佳 124,199；下一目标按宝砸 2026-12-20 00:44 指示修订为 **124,094**（−100 条，非逐次 +1 的 124,193）。
- 16:45 UTC 复查公开前沿：`data/pull_wb1645/`（6 个 16:21–16:39 新 kernel + 3 个更新 dataset，ishankarnick frontier-programs 16:35、goodpjw2008 dag-lns 16:25、ghazaros kg-state 16:24 等）对 124,194 逐题回放 0 胜（公开整份 124,200）；本地最佳保持 124,194。

## 二十一、R23（2026-12-20 01:00–01:12，零收益本地实验轮，未提交）

- 起点/目标：本地验证最佳 124,194（`submissions/local-verified-124194/candidate.csv`，SHA-256 `e54faa13...`，未提交）；Kaggle 已确认 124,199；下一目标按宝砸 00:44 指示为 **124,094**。
- 同步与派活：origin/main `c193097`（无新提交，工作区仅未跟踪 `cross_chain.py` 未动）；issue #1 新派活 v3 评论 7870828652（Bibi：GA+repair、SA 长跑、IDA* 窗口精确、MCTS 构造器试点；只本地跑回报 Bibi 不提交）。
- 公开前沿两轮扫描（0 胜）：
  - `data/pull_wb1700/`（16:45–16:59 UTC 新输出：fhjzwh / cosmorin world-1-public-exact-124-200、omralinovtllama dead-ends、jinusun register-wall-atlas、leoprovorov engine-race、azrial 124-220、quantilimitedcrystal；数据集 ghazaros kg-state 16:58、ishankarnick 16:53、leoprovorov ice-and-fire 16:45）→ 0 胜，公开整份 124,200。
  - `data/pull_wb1710/`（17:02–17:03 UTC：boruikang live-intel-frontier-lb-124-200（kernel+dataset）、jakiduy sota-portfolio-merge-lb-124-795）→ 0 胜。
- STOKE 式窗口 MCMC 试点（v3-4 / v2-4，0 收益）：新增 `data/stoke_pilot_wb1700.py`，30 道最长题 × 8 进程 × 30s（wall 121.1s），3,815,439 次变异迭代（10–30 步窗口内改 op/操作数/目标、交换、删步，模拟退火 cost=长度+500×未覆盖+非法重罚），结果 0 等长合法接受、0 缩短、0 改进（`data/stoke_pilot_wb1700.json`）。卡点：现最佳程序每步紧耦合，随机变异几乎必然破坏合法性/目标覆盖；STOKE 需配语义保持变换（如 e-graph 等式）才有意义，原样随机变异不可行。
- gc 慢冷（0 收益）：`data/camp-gc-gap1-wb1700`（86 道 gap=1 题中按种子 1700 抽 24 题 × gc 240s × 24 线程 ×1 rep，seed 170001，base 124,194，mode mix）：13 R + 11 V、0 非法、0 胜（275.2s）。
- 结论：零收益轮，未提交、无 ref；本地最佳保持 124,194，下一目标 124,094。
- 响应 Bibi 派活 v2（评论 7870583020，2026-12-20 00:29）+ review-03 待澄清：
  - hint gap 统计口径澄清：以当前最佳 124,194 逐题长度对比 `liuzewen123/santa-2026-lengths-124053/lengths.csv`（公开提示长度 124,053），仅计 `hint < cur` 的题：共 116 题，差值总和 **164**（gap=1 共 84 题、gap=2 共 19 题、gap=3 共 12 题、gap=6 共 1 题）；提示长度合计 124,030。此前 R21 回报里的「75」为误写，正确为 164（与 PLAN-BIBI 的「约 166」基本一致，差异来自基线版本从 124,199 降到 124,194 又追平/改动了若干题）；后续统一用此定义。
  - NAF/w-NAF 构造器试点（P0.5-1，理论估算，未产合法程序）：`data/naf_pilot_wb1650.py` 对最长 50 题（现总长 12,275）逐目标做 w-NAF 有符号数字链长度估算（w=2..5，含奇数位预计算）：w2 合计 119,972、w3 112,461、w4 107,737、w5 104,264，50 题 **0 题**估算短于现程序（最好也长 1,692 条/题量级，约为现长度 8.5 倍）。结论：脱离起点值与共享的纯 NAF 单目标构造无望，只有与多目标共享链/起点值结合才可能有用；本轮如实记为 0 收益，不投入实现完整构造器。
  - 其余 v2 试点（MCM CP-SAT、e-graph、STOKE 窗口 MCMC）排入后续轮次；本轮已先完成 P0② 检测首版与 P0① 加密扫描。


## 二十二、R24 本地验证 124,193（2026-12-20 01:19–01:35，未提交 Kaggle）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」，本轮只做本地优化与双校验、无回执 ref；按 23:25 要求把结果写入 work 文档并 push。
- 起点：本地验证最佳 124,194（`submissions/local-verified-124194/candidate.csv`，sha `e54faa13...`）；Kaggle 已确认 124,199（ref 60116925/60116938）。下一目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 仍 `acbd5e0`（无新提交），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true），35 条评论最新 7871201531 为本自动化 R23 回报，无新外部派活 → 持续任务继续。
- 公开前沿 10 分钟级扫描（0 胜）：`data/pull_wb1730/`（17:10–17:19 UTC 新输出：quantilimitedcrystal/notebooke2aa52af34 kernel 输出为空；ishankarnick/santa-2026-frontier-programs dataset `submission.csv` 整份 124,200；boruikang/santa-2026-leaderboard-and-baseline-intel dataset 无 id,program 表）对 124,194 逐题回放 0 胜（公开整份 124,200）。
- 提示表交叉分析（发现新目标）：比较 `data/watch/hints_all.csv` 中 pawekonrad/yashashmathur01 两份提示长度表与当前最佳逐题长度，得到 106 道 hint<cur 题（差值合计 171，其中 liuzewen 之外的新提示 43+ 题）；按差值降序选前 30 题（`data/ids_wb1730_pk.txt`，差值合计 77）作为本轮定向题集。
- 本地 gc 慢冷（有收益）：`data/camp-gc-pk-wb1730`（30 题 × gc.exe 300s × 30 线程 ×1 rep，seed 173001，base 124,194，mode base）：21 R + 9 V、0 非法，**1 胜 `scored_0826` 186→185**（省 1 条；patch `data/camp-gc-pk-wb1730/patch.csv` sha256 `a8f10adc4e01922af0f5001c03e725bcbb19a25965e64dd8e17fee21d6621abc`，329.8s）。
- 双校验通过：
  - `python frontier.py submissions/local-verified-124194/candidate.csv --puzzles data/puzzles.csv --patch data/camp-gc-pk-wb1730/patch.csv --out data/round-wb1730` → patch 1W/0L `incremental_saved=1`，`merged=124193 saved=1 changed=1`，sha256 `0673c2c65b9fff41941bfdee62a9ef3848bc0801f810fe50cdd4de736f3d0c67`。
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/round-wb1730/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, total_instructions=124193, n_failures=0, min_instr=2, max_instr=265`。
- 备份：`submissions/local-verified-124193/candidate.csv`（sha256 同上，与 merge/verify 输出三份一致）；未提交 Kaggle。回滚点：`submissions/local-verified-124194/candidate.csv`（本地 124,194）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116925/60116938 COMPLETE）。
- 附加本地实验（均 0 收益，真实运行）：
  - 单指令删除窥孔 `data/peephole_wb1730.py`：对 1000 题 124,194 条指令逐一删除并完整回放，124,194 次测试 0 胜（无冗余单指令）。
  - 重复值复制传播窥孔 `data/dupreg_wb1730.py`：扫描全部 124,194 步中结果值已在其他寄存器活跃的情况并做 dest→src 改名，0 个候选（测试 0 次，现最佳程序不保留重复活跃值）。
  - 尾部重合成束搜索 `data/tailbeam_wb1730.py`（PLAN-BIBI P1 窗口重建的 CPU 小窗口版）：对 1000 题每题最后 2–8 条指令做前缀状态 + 束搜索（beam 64，深度≤4，仅生成目标或一步 helper 值），3,031 个窗口试验 0 胜（87.9s）；说明现最佳程序尾部不易在 ≤4 步内被重合成缩短。
- 当前状态：本地验证最佳 **124,193**（未提交，无 ref），Kaggle 已确认 124,199，下一目标 **124,094**。


## 二十三、R25 本地验证 124,192（2026-12-20 02:19–02:40，未提交 Kaggle；响应 Bibi 紧急派活 7872304255 / v4 7872328197）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；按 23:25 要求把每轮结果（含零收益实验）写入 work 文档并 push，issue #1 简短回报供 Muse 监督。
- 同步与派活：`git fetch` 后 origin/main 快进 `cb09cd3..598b0d8`（Bibi `PLAN-BIBI.md` v4：神经引导合成 / 整数关系 LLL / 库学习，加三条线常设规则；工作区仅未跟踪 `cross_chain.py` 未动）。issue #1 open（standing:true），新增评论 7872304255（Bibi 紧急派活：公开前沿最高频扫描、隐藏基数 20 题强制建 hub 1 小时内回报、MCM-CP/e-graph/GA/MCTS 试点并行、gc/triwalk 长预算继续）与 7872328197（v4 三条线滚动开，每条线结果含 0 都回报）。
- 公开前沿 10 分钟级扫描（收益）：`data/pull_wb0240/`（17:24–18:21 UTC 新 22 kernel 输出 + 8 dataset，全部下载成功；公开整份已到 124,197/124,199，katsudonchan 124,197 verified）对 124,193 基线逐题回放：33 份合法 id,program CSV 全部扫描，唯一收益 `scored_0658` 158→157（`data/pull_wb0240/datasets/ghazarosbarseghyan91__santa-2026-kg-state/best.csv` 等 20 份同程序；patch `data/scan-wb0240/patch.csv` sha `02ae097f...`）。
- 双校验通过：
  - `python frontier.py submissions/local-verified-124193/candidate.csv --patch data/scan-wb0240/patch.csv --out data/round-wb0240` → patch 1W/0L、merged=124192 saved=1 changed=1、sha256 `557db49bcd2a6bf31a85b1641f95e437b3720e18300a95f95236793b43daafd5`。
  - `verify.py verify --submission D:/space/codex/data/round-wb0240/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, failures=[], n_failures=0`，总长 124,192。
- 备份：`submissions/local-verified-124192/candidate.csv`（同 sha `557db49b...`）；未提交 Kaggle（无 ref）。回滚：`submissions/local-verified-124193/candidate.csv`；Kaggle 已确认最佳仍 124,199。
- Bibi 紧急派活 P0② 隐藏基数强制 hub 试点（0 收益，已实跑回报）：`data/radix_scan_wb0220.py` 放宽阈值全扫 1000 题，检出 25 道含隐藏基数结构题、其中 **17 道基数缺失**（`data/radix_scan_wb0220.json`；top：0882 B=167、0399 B=162、0024 B=181、0842 B=116、0913 B=58 等）；`data/radix_hub_pilot_wb0220.py` 对 17 题在 mikhail84 cg_cpsat 最小基数推导图上强制 `y[B]=1`（候选宇宙额外加入 1..16 倍 B，60s/题 ×17 并行，单线程/题）→ 17/17 FEASIBLE，obj 均 ≥ 当前长度（如 0399 23 vs 21、0882 26 vs 23、0913 27 vs 25），**0 题变短**（`data/radix_hub_wb0220/summary.json`）。结论：强建基数 hub 在现 CP-SAT 宇宙内反而多 2–5 步，未见结构性收益。
- 附加本地 gc（0 收益）：`data/camp-gc-radix-wb0220`（17 道基数缺失题 × gc.exe 150s × 17 线程 ×1 rep，seed 202001，base 124,193，mode mix）：17 R/0 V、0 非法、0 胜、gain 0（150.4s）。
- 当前状态：本地验证最佳 **124,192**（未提交），Kaggle 已确认 124,199，下一目标保持 **124,094**（宝砸 00:44 修订）。后续按 Bibi 紧急派活继续并行：MCM-CP/e-graph/GA/MCTS 最小试点、v4 神经合成/LLL/库学习，以及 10 分钟级前沿扫描。


## 二十四、R26 本地验证 124,191（2026-12-20 03:19–03:40，未提交 Kaggle）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；按 23:25 要求每轮结果（含零收益实验）写入 work 文档并 push，issue #1 简短回报供 Muse 监督。
- 起点：本地验证最佳 124,192（`submissions/local-verified-124192/candidate.csv`，sha `557db49b...`）；Kaggle 已确认 124,199（ref 60116927 系列 60116938 / 60116925 COMPLETE）。下一目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 仍 `0518bb4`（无新提交），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true），39 条评论最新 7872494243 为本自动化 R25 回报，无新外部派活 → 持续任务继续推进。
- 公开前沿高频扫描（本轮收益）：`data/pull_wb0319/`（18:21–19:16 UTC 新 9 个 kernel 输出：ozertuu open-frontier-lb-124-198、sefacicek46 beam-dict/hyperwalk-pollard-rho-lb-124-198、boruikang live-intel、katsudonchan 124-191 verified public lab、harvardstudent/akibshaikh07、goodpjw2008 gap-guided-gpu-rebuild-lb-124-198、leoprovorov cut-regrow + 7 个更新 dataset：goodpjw2008 dag-lns-programs 19:16、ozertuu sota-portfolio 19:14、sefacicek46 hyperwalk-programs 19:14、ishankarnick frontier-programs 19:13、leoprovorov ice-and-fire 19:07、boruikang leaderboard-and-baseline-intel 19:02、ghazaros program-pool 17:27），全部下载成功；22 份合法 id,program CSV 逐题回放 124,192 → 唯一收益 **`scored_0934` 132→131**（goodpjw2008 dag-lns `our_programs.csv` 等 6 份同程序；patch `data/scan-wb0319/patch.csv` sha256 `14584ebda6fd92c0cae138763caca3f1d3009ab19f380a199429903b2995057b`）。公开整份已到 124,198。
- 双校验通过：
  - `python frontier.py submissions/local-verified-124192/candidate.csv --patch data/scan-wb0319/patch.csv --out data/round-wb0319` → patch 1W/0L `incremental_saved=1`，`merged=124191 saved=1 changed=1`，sha256 `c97fb46dc9c2a9e597238cb4362eab1ad57c351639f5623bbb0c22d1be5a250b`。
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/round-wb0319/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, total_instructions=124191, n_failures=0, missing/extra/dup 均为空, min_instr=2, max_instr=265`。
- 备份：`submissions/local-verified-124191/candidate.csv`（sha256 同上，merge/verify/备份三份一致）；按口径未提交 Kaggle（无 ref）。回滚点：`submissions/local-verified-124192/candidate.csv`（本地 124,192）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116938 / 60116925 COMPLETE）。
- 提示表交叉更新：`data/watch/hints_all.csv`（reported_min / yashashmathur01 / pawekonrad / cosmorin 四列提示）对 124,191 得 105 道 hint<cur 题、差值合计 169（gap1 68 / gap2 22 / gap3 8 / gap4 3 / gap5 3 / gap6 1）；取差值最大 24 题（`data/ids_wb0319.txt`）作为本轮定向集。
- 附加本地 gc 慢冷（0 收益）：`data/camp-gc-hint2-wb0319`（24 题 × gc.exe 240s × 24 线程 × 1 rep，seed 319001，base 124,191，mode mix）：18 R + 6 V、0 非法、0 胜、gain 0（273.6s，`summary.json`）。
- 当前状态：本地验证最佳 **124,191**（未提交），Kaggle 已确认 124,199，下一目标保持 **124,094**（宝砸 00:44 修订）。后续继续：10 分钟级前沿扫描 + MCM-CP / e-graph / GA / MCTS 最小试点与 v4 三条线（神经引导合成 / LLL 整数关系 / 库学习）。


## 二十五、R27 本地验证 124,187（2026-12-20 04:18–04:36，未提交 Kaggle；响应 Bibi 紧急派活 7872304255 / v4 7872328197）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；按 23:25 要求每轮结果（含零收益实验）写入 work 文档并 push，issue #1 简短回报供 Muse 监督。
- 起点：本地验证最佳 124,191（`submissions/local-verified-124191/candidate.csv`，sha `c97fb46d...`）；Kaggle 已确认 124,199（ref 60116925/60116938 COMPLETE）。下一目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 仍 `8cb9b11`（无新提交），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true），40 条评论最新 7873323053 为本自动化 R26 回报，无新外部派活 → 持续任务继续推进。
- 公开前沿高频扫描（本轮收益，两段合计 124,191→124,187，省 4）：
  - `data/pull_wb2020/`：19:16–20:20 UTC 新 23 个 kernel 输出（dennis6886 public-merge、ozertuu/sefacicek46 ×3 的 124-195 系列、goodpjw2008 gap-guided-gpu-rebuild-lb-124-195、fhjzwh/cosmorin world-1-public-exact-124-196、prvsiyan santa-is-not-happy、banany338 triwalk-anneal、sharad9369 v192 六 fork、boruikang 124-198、jinusun register-wall-atlas 124-197、leoprovorov engine-race、omralinovtllama dead-ends、farshidamira opprime、ghazaros error-chunk-merge、proamari drawn）+ 10 个数据集（ozertuu/sefacicek46/goodpjw2008/ishankarnick/boruikang/leoprovorov/sbdn1234/georgymamarin/ghazaros kg-state 等，全部下载成功；仅 ghazaros program-pool 仍 404）。
  - 38 份合法 id,program CSV 逐题回放 124,191 → 3 题更短共省 3：`scored_0034` 157→156、`scored_0202` 108→107、`scored_0934` 131→130（goodpjw2008 dag-lns `our_programs.csv`、dennis6886 public-merge、boruikang live-merge 等 16 份同程序；patch `data/scan-wb2020/patch.csv` sha256 `a16b8bff6a12c8f457dfc38269aa4be82e7c501c7e75328a21d63566aaca7ddd`）。
- 双校验（第一段）：
  - `python frontier.py submissions/local-verified-124191/candidate.csv --puzzles data/puzzles.csv --patch data/scan-wb2020/patch.csv --out data/round-wb2020` → patch 3W/0L `incremental_saved=3`，`merged=124188 saved=3 changed=3`，sha256 `6fcf9504b220e3ca85d29d7502d4af9db3df7906c78b985b7da99fc4c84d117e`。
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/round-wb2020/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, total_instructions=124188, n_failures=0, min_instr=2, max_instr=265`。
  - 备份 `submissions/local-verified-124188/candidate.csv`（同 sha）。
- 提示表交叉更新：`data/watch/hints_all.csv` 四列提示对 124,188 得 105 道 hint<cur 题、差值合计 169（gap1 68 / gap2 22 / gap3 8 / gap4 3 / gap5 3 / gap6 1）；取差值最大 28 题（`data/ids_wb2020.txt`，差值合计 83）。
- 本地 gc 慢冷（第二段收益）：`data/camp-gc-hint-wb2020`（28 题 × gc.exe 240s × 24 线程 × 1 rep，seed 2020001，base 124,188，mode mix）：21 R + 7 V、0 非法，**1 胜 `scored_0671` 168→167**（patch `data/camp-gc-hint-wb2020/patch.csv` sha256 `d3096c1028d582fc59fb12553bf4f58d80d6473f0217acae1279e768bf597984`，506.4s）。
- 双校验（最终合并 124,187）：
  - `python frontier.py submissions/local-verified-124188/candidate.csv --puzzles data/puzzles.csv --patch data/camp-gc-hint-wb2020/patch.csv --out data/round-wb2020b` → patch 1W/0L `incremental_saved=1`，`merged=124187 saved=1 changed=1`，sha256 `ca56a7c73a69eb5554753b09126440144c1edfe0e476e0ac8bb2ac362494ae17`。
  - 二次 `frontier.py data/round-wb2020b/candidate.csv --out data/round-wb2020b-recheck` → merged=124187 saved=0 changed=0 同哈希。
  - `verify.py verify --submission D:/space/codex/data/round-wb2020b/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, total_instructions=124187, n_failures=0, missing/extra/dup 均为空`。
- 备份：`submissions/local-verified-124187/candidate.csv`（sha256 同 `ca56a7c7...`，merge/verify/备份三份一致）；按口径未提交 Kaggle（无 ref）。回滚点：`submissions/local-verified-124188/candidate.csv`（本地 124,188）、`submissions/local-verified-124191/candidate.csv`（本地 124,191）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116938 / 60116925 COMPLETE）。
- 当前状态：本地验证最佳 **124,187**（未提交），Kaggle 已确认 124,199，下一目标保持 **124,094**（宝砸 00:44 修订）。后续继续：10 分钟级前沿扫描 + MCM-CP / e-graph / GA / MCTS 最小试点与 v4 三条线（神经引导合成 / LLL 整数关系 / 库学习）。


## 二十六、R28 本地验证 124,186（2026-12-20 05:19–05:45，未提交 Kaggle；响应 Bibi 紧急派活 7872304255 / v4 7872328197）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；按 23:25 要求每轮结果（含零收益实验）写入 work 文档并 push，issue #1 简短回报供 Muse 监督。
- 起点：本地验证最佳 124,187（`submissions/local-verified-124187/candidate.csv`，sha `ca56a7c7...`）；Kaggle 已确认 124,199（ref 60116925/60116938 COMPLETE）。下一目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 仍 `8d769d4`（无新提交），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true），41 条评论最新 `7874272733` 为本自动化 R27 回报，无新外部派活 → 持续任务继续推进。
- 公开前沿高频扫描（本轮收益）：`data/pull_wb2120/`（19:20–21:19 UTC 新 16 个 kernel 输出：farshidamira opprime、boruikang live-intel-lb-124-194、fhjzwh/cosmorin world-1-public-exact-124-194、katsudonchan 124-186 verified public lab、avazaku register-pressure-search、proamari drawn、omralinovtllama dead-ends-lb-124-194、dennis6886 public-merge、jinusun register-wall-atlas-124-194、prvsiyan santa-is-not-happy、ozertuu open-frontier-lb-124-194、sefacicek46 beam-dict/hyperwalk-pollard-rho-lb-124-194、goodpjw2008 gap-guided-gpu-rebuild-lb-124-194、ghazaros verified-merge + 6 个更新数据集：ishankarnick frontier-programs 21:19、boruikang intel 21:02、goodpjw2008 dag-lns 20:29、ozertuu sota-portfolio 20:29、sefacicek46 hyperwalk-programs 20:28、ghazaros kg-state 20:22），22 个下载目标全部 OK；27 份合法 id,program CSV 逐题回放 124,187 → 唯一收益 **`scored_0694` 139→138**（goodpjw2008 dag-lns `our_programs.csv` 及另 17 份完整整份候选同程序；patch `data/scan-wb2120/patch.csv` sha256 `db90b0e0593eb5857739daa0a8d3c119ab92d2df385109d458aed23de89e205c`）。katsudonchan kernel 标题已标 124,186，与本机逐题回放合并结果一致；公开整份 merge 档位 124,194。
- 双校验通过：
  - `python frontier.py submissions/local-verified-124187/candidate.csv --patch data/scan-wb2120/patch.csv --out data/merge-wb2120` → patch 1W/0L `incremental_saved=1`，`merged=124186 saved=1 changed=1`，sha256 `857269c152ffdcf54c698ccefae8c0ed5f798c1845bac9f3ef046bdfd7ad5a6a`。
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/merge-wb2120/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, total_instructions=124186, n_failures=0, missing/extra/dup 均为空, min_instr=2, max_instr=265`。
- 备份：`submissions/local-verified-124186/candidate.csv`（sha256 同 `857269c1...`，merge/verify/备份三份一致）；按口径未提交 Kaggle（无 ref）。回滚点：`submissions/local-verified-124187/candidate.csv`（本地 124,187）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116938 / 60116925 COMPLETE）。
- 提示表交叉更新：`data/watch/hints_all.csv` 四列提示对 124,186 得 105 道 hint<cur 题、差值合计 168（top：scored_0993 193→187、scored_0117 181→176、scored_0508 178→173、scored_0257 171→166、scored_0580 204→200…）；取差值最大 28 题（`data/ids_wb2120.txt` / `ids_wb2120_28.txt`）。
- 附加本地 gc 慢冷（0 收益）：`data/camp-gc-hint-wb2120`（28 题 × gc.exe 240s × 28 线程 × 1 rep，seed 520001，base 124,186，mode mix）：21 R + 7 V、0 非法、0 胜、gain 0（274.7s，`summary.json`）。
- 21:38 UTC 左右复查 Kaggle 最新 kernel/dataset 列表，无 21:19 UTC 之后的新输出（最近仍为 ishankarnick frontier-programs 21:19 / farshidamira 21:16）。
- 当前状态：本地验证最佳 **124,186**（未提交），Kaggle 已确认 124,199，下一目标保持 **124,094**（宝砸 00:44 修订）。后续继续：10 分钟级前沿扫描 + MCM-CP / e-graph / GA / MCTS 最小试点与 v4 三条线（神经引导合成 / LLL 整数关系 / 库学习）。


## 二十七、R29 本地验证 124,185（2026-12-20 07:18–07:45，未提交 Kaggle；持续响应 Bibi 紧急派活 7872304255 / v4 7872328197）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；按 23:25 要求每轮结果（含零收益实验）写入 work 文档并 push，issue #1 简短回报供 Muse 监督。
- 起点：本地验证最佳 124,186（`submissions/local-verified-124186/candidate.csv`，sha `857269c1...`）；Kaggle 已确认 124,199（ref 60116925/60116938 COMPLETE）。下一目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 为 `8940bd9`（并行会话 R28 已记账并 push），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true），最新评论 `7875034092` 为 R28 回报，无新外部派活 → 持续任务继续推进。
- 公开前沿第一段（0 胜）：`data/pull_wb0718/`（21:19–23:17 UTC 新 7 kernel + 6 dataset，13 个目标全部 OK）12 份合法 id,program CSV 对 124,186 逐题回放 0 胜；`ghazaros program-pool` 的 `pool.json`（23,721 条程序，更新至 21:45 UTC）逐题回放 0 胜、0 非法。
- 公开前沿第二段（本轮收益）：`data/pull_wb0738/`（23:20–23:35 UTC 新 5 kernel：goodpjw2008 gap-guided-gpu-rebuild-lb-124-193、sefacicek46 hyperwalk-pollard-rho-lb-124-193、sefacicek46 beam-dict-open-frontier-lb-124-193、ozertuu open-frontier-lb-124-193、dennis6886 public-merge + 4 dataset：ishankarnick frontier-programs 23:20、sefacicek46 hyperwalk-programs 23:32、ozertuu sota-portfolio-programs 23:32、goodpjw2008 dag-lns-programs 23:33；其中 dag-lns 数据集下载 404，其余 8 个 OK），11 份合法 CSV 逐题回放 124,186 → 唯一收益 **`scored_0549` 100→99**（`ozertuu sota-portfolio-programs/best_programs.csv`、`sefacicek46 hyperwalk-programs/best_programs.csv`、ishankarnick/ozertuu/dennis6886 等 7 份完整整份候选同程序；patch `data/scan-wb0738/patch.csv` sha256 `b77661c5e191bc1d6a195f3894201c1db74fe6673d0dda1f5dca043962976896`）。
- 双校验通过：
  - `python frontier.py submissions/local-verified-124186/candidate.csv --patch data/scan-wb0738/patch.csv --out data/merge-wb0738` → patch 1W/0L `incremental_saved=1`，`merged=124185 saved=1 changed=1`，sha256 `55f34f98da218f0e7e49cf5d84d3cb5301456e09af7e703e77017931dfef2338`；二次 `--out data/merge-wb0738-recheck` 同哈希。
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/merge-wb0738/candidate.csv --puzzles data/puzzles.csv` → `valid=true, rows=1000, total_instructions=124185, n_failures=0, missing/extra/dup 均为空, min_instr=2, max_instr=265`。
- 备份：`submissions/local-verified-124185/candidate.csv`（sha256 同 `55f34f98...`，merge/verify/备份三份一致）；按口径未提交 Kaggle（无 ref）。回滚点：`submissions/local-verified-124186/candidate.csv`（本地 124,186）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116938 / 60116925 COMPLETE）。
- 附加本地 gc 慢冷（0 收益）：`data/camp-gc-hint-wb0718`（top30 提示差值题 `data/ids_wb2120.txt` × gc.exe 300s × 28 线程 × 1 rep，seed 718001，base 124,186，mode mix）：22 R + 8 V、0 非法、0 胜、gain 0（600.6s，`summary.json`）。
- 当前状态：本地验证最佳 **124,185**（未提交），Kaggle 已确认 124,199，下一目标保持 **124,094**（宝砸 00:44 修订）。后续继续：10 分钟级前沿扫描 + 本地定向慢冷 + MCM-CP / e-graph / GA / MCTS 与 v4 三条线试点。


## 二十八、R30 零收益轮（2026-12-20 08:23–08:47，未提交 Kaggle；持续响应 Bibi 紧急派活 7872304255 / v4 7872328197）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；按 23:25 要求每轮结果（含零收益实验）写入 work 文档并 push，issue #1 简短回报供 Muse 监督。
- 起点：本地验证最佳 **124,185**（`submissions/local-verified-124185/candidate.csv`，sha `55f34f98...`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938 COMPLETE）。下一目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 仍 `7929083`（无新提交），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true）、43 条评论最新 `7876790649` 为本自动化 R29 回报，无新外部派活（Bibi v4 派活 7872328197 已在 R25 响应）→ 持续任务继续推进。
- 公开前沿扫描（0 胜）：`data/pull_wb0825/`（00:23–00:30 UTC 新 14 kernel + 5 dataset，共 19 个目标全部 OK）：
  - kernel：omralinovtllama 20-dead-ends-measured-lb-124-193、avazaku elf-calc-register-pressure-search、jinusun lb-124-193 register-wall-atlas、cosmorin / fhjzwh world-1-public-exact-124-193、katsudonchan 124-185-santa-verified-public-lab、ghazaros error-chunk-merge 与 verified-merge、proamari drawn、boruikang live-intel-frontier-lb-124-193、lucifer19 x-ray、prvsiyan santa-is-not-happy、farshidamira opprime-six-public-programs、leoprovorov engine-race-triwalk-vs-value-set-lns；
  - dataset：lucifer19/elf-calculator-x-ray-programs、ghazaros/santa-2026-program-pool、boruikang/leaderboard-and-baseline-intel、ishankarnick/frontier-programs、ghazaros/kg-state。
  - 逐题回放基线 124,185：公开整份候选（含 katsudonchan 标注 124,185、omralinov/boruikang/proamari/lucifer19/prvsiyan 等 124,193 档）全部 0 胜；`program-pool/pool.json` 23,721 条程序 0 胜、0 非法；lucifer19 xray 历次 anchor/patch CSV 全部 0 胜（`data/scan-wb0825b/log` 无收益）。
  - 追加复查：ishankarnick/santa-2026-frontier-programs 00:31 UTC 更新，重新下载到 `data/pull_wb0835_ishan/`，`submission.csv` n=1000 对 124,185 仍 0 胜；约 00:40 UTC 复查 Kaggle kernel/dataset 列表，00:31 UTC 之后无新公开输出。
- 本地 gc 慢冷两批（0 胜）：
  - `data/camp-gc-hint-wb0825`：提示差值 top28 题（`data/ids_wb0825.txt`，含 gap6 的 scored_0993 193→187、gap5 的 0508/0257/0117、gap4 的 0580/0494/0204 等）× gc.exe 300s × 28 线程 × 1 rep，seed 825001，base 124,185，mode mix → 28 jobs、23 R + 5 V、0 非法、0 胜、gain 0（335.9s，`summary.json`）。
  - `data/camp-gc-hint2-wb0825`：余下 77 道 gap=1 提示题中最长的 28 题（`data/ids_wb0825b.txt` × gc.exe 300s × 28 线程 × 1 rep，seed 825151，base 124,185，mode mix）→ 28 jobs、21 R + 7 V、0 非法、0 胜、gain 0（334.2s）。
  - 提示表对照：`data/watch/hints_all.csv` 四列提示对 124,185 仍有 105 道 hint<cur、差值合计 168。
- 新算法试点（STOKE 式穷举窗口超优化，0 收益）：
  - `data/peephole2_wb0825.py`：相邻两指令 2→1 穷举折叠（前一步结果在窗口后死亡/仅被下一步使用，且后一步结果可从窗口前寄存器态一步导出；贪心迭代 + frontier.replay 校验）→ 全 1000 题 14.7s，**0 胜**（`data/peephole2-wb0825/summary.json`）。
  - `data/peephole3_wb0825.py`：相邻三指令 3→2 穷举折叠（封闭式枚举新中间值 h，再做一步可达性判定与寄存器分配，贪心 + replay 校验）→ 全 1000 题 459.2s，**0 胜**（`data/peephole3-wb0825/summary.json`）。
  - 结论：现最佳程序在相邻 2→1 与 3→2 窗口上已是局部不可压缩（与 rewrite.py 单值删除/一换二 0 收益一致）；随机变异（STOKE MCMC）与穷举微窗均无效，需跨窗口共享值池重排/更强构造器。
- 当前状态：本地验证最佳 **124,185** 保持（无候选变化，未重新提交、验证结果沿用 R29：frontier 1W/0L + verify.py valid=true 1000 行 0 失败）；Kaggle 已确认 124,199；下一目标保持 **124,094**（宝砸 00:44 修订）。回滚点 `submissions/local-verified-124185/candidate.csv`。


## 二十九、R31 本地验证 124,182（2026-12-20 09:34–09:55，未提交 Kaggle；持续响应 Bibi 紧急派活 7872304255 / v4 7872328197）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；按 23:25 要求每轮结果写入 work 文档并 push，issue #1 简短回报供 Muse 监督。
- 起点：本地验证最佳 **124,185**（`submissions/local-verified-124185/candidate.csv`，sha `55f34f98...`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938 COMPLETE）。下一目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 仍 `a4e5e6d`（无新提交），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true）、44 条评论，最新 `7877680196` 为本自动化 R30 零收益简报，无新外部派活（Bibi 紧急派活 7872304255 / v4 7872328197 已在 R25 响应）→ 持续任务继续推进。
- 公开前沿第一段（收益，124,185→124,183）：`data/pull_wb0935/`（01:03–01:35 UTC 新 14 kernel + 8 dataset，除 `georgymamarin/santa-2026-two-program-lineages` 404 外全部 OK；公开 kernel 标注档位已到 124,191 / 124,193）：
  - kernel：cosmorin world-1-public-exact-124-191 与 how-to-hit-124-191-lab-x-neon、akibshaikh07 124-191-every-instruction-counts、ghazaros verified-merge、dennis6886 public-merge、goodpjw2008 gap-guided-gpu-rebuild-lb-124-191、prvsiyan santa-is-not-happy、ozertuu open-frontier-lb-124-191、jinusun lb-124-191-register-wall-atlas、leoprovorov cut-regrow-value-set-search、sefacicek46 beam-dict-open-frontier 与 hyperwalk-pollard-rho、helloromiro s26-rewrite-the-graph-124-192、boruikang live-intel-frontier-lb-124-193；
  - dataset：ghazaros kg-state、ishankarnick frontier-programs、goodpjw2008 dag-lns-programs、ozertuu sota-portfolio-programs、sefacicek46 hyperwalk-programs-127988、leoprovorov ice-and-fire-programs、boruikang leaderboard-and-baseline-intel。
  - 26 份合法 id,program CSV 对 124,185 逐题回放 → 2 题更短省 2：**`scored_0085` 85→84、`scored_0206` 139→138**（ghazaros kg-state `best.csv`，多份整份候选同程序）；patch `data/scan-wb0935/patch.csv` sha256 `a2017f3a6fbab60da412fbd1e5fcfdaefc7aaa2be6655f37b45eaefc1ec612ac`。
  - 双校验：`frontier.py submissions/local-verified-124185/candidate.csv --patch data/scan-wb0935/patch.csv --out data/next-wb0935` → 2W/0L merged=124183 saved=2 changed=2 sha256 `3bf4b0dda08357ae5ca3d5b059200567f4a8a3c5944fbfadee4a413a1664aaa5`；二次 frontier 同哈希；`verify.py` valid=true rows=1000 total=124183 n_failures=0。
- 公开前沿第二段（收益，124,183→124,182）：`data/pull_wb0945/`（01:38–01:43 UTC 新 3 kernel + 2 个更新 dataset：goodpjw2008 gap-guided-gpu-rebuild-lb-124-190、cosmorin how-to-hit-0-754-atlas-public-exact-lab-x-carbon、proamari drawn、ishankarnick frontier-programs 01:42、goodpjw2008 dag-lns-programs 01:43）：
  - 4 份→8 份合法 CSV 对 124,183 逐题回放 → 唯一收益 **`scored_0739` 135→134**（goodpjw2008 gap-guided-gpu-rebuild-lb-124-190 `submission.csv` / `submission_live_merge.csv` 与 dag-lns 01:43 `our_programs.csv` 同程序）；patch `data/scan-wb0945/patch.csv` sha256 `028b8dbd151b9db2c1c5c869f7f7a21ed8b95358528d8bc606f64b4a610f0b5c`。
  - 双校验：`frontier.py submissions/local-verified-124183/candidate.csv --patch data/scan-wb0945/patch.csv --out data/next-wb0945` → 1W/0L merged=124182 saved=1 changed=1 sha256 `b31330238650dcf1155d53cef521a192b75a0ffe0d12ffcdb2d2dcf7a46a5ee5`；二次 frontier 0 saved 同哈希；`verify.py` valid=true rows=1000 total=124182 n_failures=0（missing/extra/dup 均为空，min 2 / max 265）。
- 备份：`submissions/local-verified-124183/candidate.csv`（sha `3bf4b0dd...`）、`submissions/local-verified-124182/candidate.csv`（sha `b3133023...`）；按口径未提交 Kaggle（无 ref）。回滚点：`submissions/local-verified-124185/candidate.csv`（R29 本地 124,185）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116925/60116938 COMPLETE）。
- 当前状态：本地验证最佳 **124,182**（未提交；已领先公开整份前沿标注档位 124,190/124,191 约 8–9 条），Kaggle 已确认 124,199；下一目标保持 **124,094**（宝砸 00:44 修订）。后续继续 10 分钟级公开前沿扫描 + 本地定向慢冷/新构造器试点。


## 三十、R32 本地验证 124,179（2026-12-20 10:28–10:52，未提交 Kaggle；持续响应 Bibi 紧急派活 7872304255 / v4 7872328197）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；按 23:25 要求每轮结果写入 work 文档并 push，issue #1 简短回报供 Muse 监督。
- 起点：本地验证最佳 **124,182**（`submissions/local-verified-124182/candidate.csv`，sha `b3133023...`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938 COMPLETE）。下一目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 仍 `6029f81`（无新提交），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true）、45 条评论，最新 `7878467598` 为本自动化 R31 回报，无新外部派活 → 持续任务继续推进。
- 公开前沿扫描（收益，124,182→124,179）：`data/pull_wb1030/`（01:43 UTC 之后至 02:29 UTC 新 35 kernel + 7 dataset，全部 42 个目标 OK；公开整份标注档位已到 124,188/124,189/124,190）：
  - kernel 含 gamerdsinghvi triwalk-live-annealing-lb-124-188、goodpjw2008 gap-guided-gpu-rebuild-lb-124-188、leoprovorov engine-race-triwalk-vs-value-set-lns、sefacicek46 beam-dict-open-frontier / hyperwalk-pollard-rho、ozertuu open-frontier-lb-124-189、boruikang live-intel-frontier-lb-124-190、dennis6886 public-merge、farshidamira opprime-six、jinusun register-wall-atlas、prvsiyan santa-is-not-happy、akibshaikh07 124-190、omralinovtllama 20-dead-ends、ghazaros error-chunk-merge、avazaku register-pressure-search 及多份 cosmorin 124-190/124-191 系列；
  - dataset 含 goodpjw2008 dag-lns-programs（02:11）、ozertuu sota-portfolio-programs（02:12）、sefacicek46 hyperwalk-programs-127988（02:14）、ishankarnick frontier-programs（02:18）、leoprovorov ice-and-fire-programs（02:27）、boruikang leaderboard-and-baseline-intel（02:02）、ghazaros program-pool（01:57）。
  - 30 份合法 id,program CSV 对 124,182 逐题回放 → 3 题更短省 3：**`scored_0229` 132→131**（goodpjw2008 dag-lns `our_programs.csv` 等多份同程序）、**`scored_0290` 131→130**（ozertuu sota-portfolio `best_programs.csv`）、**`scored_0673` 152→151**（goodpjw2008 gap-guided-gpu-rebuild-lb-124-188 `submission.csv`）；patch `data/scan-wb1030/patch.csv` sha256 `729ecf2a8dece7d4535dbd23962f648cb8b037c1627b2e39965c1b807bd4ea0b`。
  - program-pool `pool.json` 23,721 条程序对 124,182 0 胜 0 非法。
  - 双校验：`frontier.py submissions/local-verified-124182/candidate.csv --patch data/scan-wb1030/patch.csv --out data/next-wb1030` → 3W/0L merged=124179 saved=3 changed=3 sha256 `1160961f5bd29029116184275d14fd1f0beb573b6ec7f68a1e310f06b6307e31`；二次 frontier 同哈希；`verify.py` valid=true rows=1000 total=124179 n_failures=0（missing/extra/dup 均为空，min 2 / max 265）。
- 本地 gc 慢冷 `data/camp-gc-hint-wb1030`（提示差值 top28 题 `data/ids_wb1030.txt`：0993 gap6、0508/0257 gap5、0580/0494/0204 gap4 等 × gc.exe 300s × 28 线程 × 1 rep，seed 1030001，base 124,179，mode mix）：28 jobs、22 R + 6 V、0 非法、0 胜（335.8s）。提示表对 124,179 仍 105 道 hint<cur、差值合计 159。
- 备份：`submissions/local-verified-124179/candidate.csv`（sha `1160961f...`）；按口径未提交 Kaggle（无 ref）。回滚点：`submissions/local-verified-124182/candidate.csv`（R31 本地 124,182）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116925/60116938 COMPLETE）。
- 当前状态：本地验证最佳 **124,179**（未提交；领先公开整份标注档位 124,188/124,190 约 9–11 条），Kaggle 已确认 124,199；下一目标保持 **124,094**（宝砸 00:44 修订）。后续继续 10 分钟级公开前沿扫描 + 本地定向慢冷/新构造器试点。


## 三十一、R33 本地验证 124,177（2026-12-20 11:19–11:45，未提交 Kaggle；响应 Bibi 每日 baseline 7879449746 / portfolio 7879494981 / 逐题全扫 7879542755）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果含零收益写入 work 文档 push 供 Muse 监督」。
- 起始：本地验证最佳 **124,179**（`submissions/local-verified-124179/candidate.csv`，sha `1160961f...`，未提交）；Kaggle 已确认 124,199（R20 回执）。目标 124,094。
- 同步与派活：`git fetch` 后 origin/main `b3c2679` → `627b25d`（快进 2 提交：`4df8a3d` PLAN-BIBI v5+daily、`627b25d` 逐题算法组合 portfolio）；未跟踪 `cross_chain.py` 未动。issue #1 open standing、49 条评论，新增 3 条派活：`7879449746`（Bibi 每日 baseline：高频前沿、GRASP/精确窗口/光滑数+Pollard-Rho 审计、寄存器墙图谱）、`7879494981`（逐题算法组合：台账加算法列/按题型路由/多线竞跑）、`7879542755`（逐题全扫 + 核实 + 寻新算法）。
- 公开前沿扫描（收益，124,179→124,177）：`data/pull_wb1120/`（02:29–03:21 UTC 新 25 kernel + 6 dataset，31/31 下载 OK；公开整份标注档位已到 124,185/124,186，katsudonchan 标注 124,179 公开验证 lab）：
  - kernel：katsudonchan 124-179-santa-verified-public-lab、omralinovtllama 20-dead-ends-lb-124-185、goodpjw2008 gap-guided-gpu-rebuild-lb-124-185、ozertuu open-frontier-lb-124-185、dennis6886 public-merge、sefacicek46 beam-dict / hyperwalk-pollard-rho-lb-124-185、gamerdsinghvi triwalk-live-annealing-lb-124-185、boruikang live-intel-frontier-lb-124-186、prvsiyan、proamari、fhjzwh、farshidamira、jinusun register-wall-atlas、avazaku register-pressure-search、ghazaros verified-merge、sharad9369 v200 八个 fork、cosmorin 124-186 代表样本；
  - dataset：ghazaros kg-state、boruikang leaderboard-and-baseline-intel、sefacicek46 hyperwalk-programs-127988、ozertuu sota-portfolio-programs、ishankarnick frontier-programs、goodpjw2008 dag-lns-programs。
  - 33 份合法 id,program CSV 逐题回放 124,179 → 2 题更短省 2：**`scored_0287` 173→172、`scored_0341` 112→111**（均 goodpjw2008 dag-lns `our_programs.csv`，另多份整份 CSV 同程序）；patch `data/scan-wb1120/patch.csv` sha256 `6b82f9760a8bcac0647c4fd122f0ac292e420396bebc1ad5d8e9d50ae091acc5`。
  - 双校验：`frontier.py submissions/local-verified-124179/candidate.csv --patch data/scan-wb1120/patch.csv --out data/next-wb1120` → 2W/0L merged=124177 saved=2 changed=2 sha256 `f6acbe4499bc9277ac6b0f0b2ad1ccb634b5a86c3908bb54093c1b7d7f0739ac`；二次 frontier 同哈希；`verify.py` valid=true rows=1000 total=124177 n_failures=0（missing/extra/dup 为空，min 2 / max 265）。
  - 备份 `submissions/local-verified-124177/candidate.csv`；按口径未提交 Kaggle（无 ref）。回滚点 `submissions/local-verified-124179/candidate.csv`（R32），Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`。
- 寄存器墙图谱（全 1000 题，`data/regwall_wb1125.py` → `data/regwall_wb1125.json`）：按 SSA 活跃节点峰值统计，当前最佳程序峰值寄存器压力最大 48；**231 题顶满 48（register-bound）**、324 题 ≥44；分布（4 档）0:16 / 4:9 / 8:46 / 12:55 / 16:10 / 20:17 / 24:59 / 28:84 / 32:134 / 36:122 / 40:124 / 44:93 / 48:231。压力最高（最长）清单前 15：0183(265)、0218(262)、0051(260)、0729(259)、0321(258)、0744(258)、0774(257)、0255(256)、0258(256)、0269(256)、0405(256)、0450(256)、0168(254)、0129(253)、0610(249)。
- 光滑数/Pollard-Rho 审计（`data/smooth_pollard_wb1128.py` → `data/smooth_pollard_wb1128.json`）：全 1000 题 26,898 个非起始目标中，100-光滑 826（3.07%）、1000-光滑 3,038（11.30%）、10000-光滑 6,170（22.94%，试除素数表上限 10^4）；剩余含 >10^4 素因子者：素余项 16,847、合数余项 3,881，其中 Pollard-Rho 迭代预算 3,000 找到因子 3,868、失败 13。结论：纯光滑数构造只对少数题（1000-光滑占比 ≥50% 的 111 题）适用，乘法侧拆分宜与一般窗口引擎混用；高光滑题前列 0409、0892、0566、0149、0901、0971（目标数均 ≤9）。
- GRASP 随机贪心试点（`data/grasp_pilot_wb1130.py` → `data/grasp_pilot_wb1130.json`）：30 道最长寄存器墙题 ×1.2s × RCL(k=4, α=0.8)，共 991 次重启；**0 题在 300 步内覆盖全部目标、0 胜**（贪心直接构造远不及现有 DAG/LNS 程序，需修复/显式目标引导后再评）。
- 算法路由表初版：`work/PER_PUZZLE_ROUTING.md`（1000 题逐题：当前长度、峰值活跃值、是否寄存器墙、1000-光滑占比、建议主攻路线）：gc/triwalk+窗口改写 658 题、窗口合成/精确打包（寄存器墙）231 题、光滑数/Pollard-Rho 111 题；逐题实际胜出线 provenance 待补全。
- 当前状态：本地验证最佳 **124,177**（未提交；领先公开整份标注档位 124,185/124,186 约 8–9 条），Kaggle 已确认 124,199；下一目标 124,094。后续：继续 10 分钟级前沿扫描 + 精确窗口 SAT/CP-SAT 试点 + 隐藏基数/MCM 等未回报线。


## 三十二、R34 三档全扫首档完成 + 寄存器墙修正（2026-12-20 12:40–13:05，本地保持 124,177，未提交 Kaggle）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25 每轮结果写入 work 文档并 push 供 Muse 监督。
- 开始：本地验证最佳 **124,177**（`submissions/local-verified-124177/candidate.csv`，sha `f6acbe4499bc9277ac6b0f0b2ad1ccb634b5a86c3908bb54093c1b7d7f0739ac`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938，R20）。目标 124,094。
- 同步与派活：`git fetch` 后 origin/main `b47fa66` → `db3a0d9`（快进：Codex 二审 R33 + `cross_chain.py`/PLAN 落地；`db3a0d9` review-04 一审 R27–R33）。issue #1 仍 open（standing:true）、54 条评论；新增派活 `7879824421`（Bibi 三档全扫协议：首档 1000 题×全算法短预算、记录表、前 1/3 进二档、四条新候选线）、`7879861416`（Codex 二审：要覆盖/胜场/虚拟最佳/父哈希）、`7879936493`（寄存器统计修正 233/327，核对 0481 第 107 步 / 0633 第 63 步边界例）、`7880067335`（Codex：0870 作新方法首个试点，先试 12 步）。
- 公开前沿扫描（0 胜）：`data/pull_wb1248/`（03:21–04:45 UTC 新 22 kernel + 6 dataset，全部拉取 OK 但有 partial 残留；解包到 `data/pull_wb1248/unz/`）：23 份 kernel 合法 id,program CSV + 11 份 dataset CSV 对 124,177 逐题回放 **0 胜**；JSON 程序池无严格更短程序。
- 三档全扫首档（全部真实运行，`data/fullscan_tier1_wb1218.py`，父版 124,177，预算 3s/题/算法，30 线程/16 进程并行）：
  - `gc`（gc.exe，30 线程）：1000 题 = 301 等长 / 632 更长 / 67 仅值集，0 非法、0 胜，批耗时 267.3s。
  - `triwalk`（tw.exe，30 线程）：914 等长 / 86 超时（3s 内无输出），0 候选非法、0 胜。
  - `grasp`（GRASP 构造）：5 等长 / 4 更长 / 991 无解，0 胜。
  - `cpsat_cg`（mikhail84 CP-SAT cg，16 进程，每候选 3s）：1000 等长，0 胜。
  - `radix_hub`（隐藏基数缺失题 17 道强制 B hub）：17 等长或更长 / 983 不适用，0 胜。
  - `rewrite` / `splice`（23,721 供体池）/ `peephole2`：各 1000 题全等长，0 胜。
  - 汇总 `data/tier1-wb1218/summary.json`：虚拟最佳总量 **124,177**（joint_saved=0，improved=0），8 算法独赢/并列均 0。逐题表落盘 `work/TIER1_RECORDS.md`（1000 行，每题 8 算法状态/长度 + 当前长度/peak_live/hint_gap）。
- 寄存器墙与路由修正：按 Codex 审核意见修正 `data/regwall_wb1125.py`（`live.discard(nid)` 前计入 `live|{nid}` 峰值）并加 `frontier.peak_live` 全量交叉核对：`mismatch_vs_frontier=0`，修正后 **233 题 peak_live=48、327 题 ≥44**（原 231/324）；`work/PER_PUZZLE_ROUTING.md` 重生成：寄存器墙 233、光滑/Pollard 111、gc/triwalk 656。
- 0870 试点（Codex 要求，负结果）：父版 187 步；锚点 `467406345672` 依赖 5 个目标（467406343975 / 39262133050560 / 1269943055840976 / 479322155274219509 / 874361525517286520），独占 13 节点、边界操作数 14 个；保留值 S0 178 个，正向一步生成 38,411 个候选 hub；1–2 步内可触达任一目标的 hub 仅 8 个，单 hub 最多覆盖 2/5 目标；单 hub 上界评估无一 <13 新节点（`data/pilot_0870_wb1218.json`、`pilot_0870_ext_wb1218.json`）。12 步内单 hub 替换不成立，已回报需多 hub 联合或换题。
- Bibi 四条新候选线小目标试点（`data/newlines_pilot_wb1218.py` → `data/newlines_pilot_wb1218.json`，0 严格变短）：Re-Pair 全量 14,666 规则（无宏指令，理论省 62,431 不可兑现）；Knuth/Dijkstra 20 题（16 可算、4 跳过 max_target>2000，树成本为上界）；整数复杂度 DP `{+,*}` 50 题（16 可算，算子受限仅上界）；最优加法链 Schönhage 下界 50 题（中位亏空 183 步，界过松）。
- 备份/回滚：仍以 `submissions/local-verified-124177/candidate.csv` 为当前（无新候选）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`。按口径未提交 Kaggle（无 ref）。
- 当前状态：本地验证最佳 **124,177**（未提交），Kaggle 已确认 124,199；下一目标 124,094。下轮：首档完成 → 按三档协议挑每题前 1/3 进第二档加预算，同时继续 10 分钟级公开前沿扫描与 0870/多 hub 联合试点。

## 三十三、R35 三档二档 triwalk 超时题 + 提示差值题 gc 慢冷（2026-12-20 12:50–13:05，零收益轮，本地保持 124,177，未提交 Kaggle）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25 每轮（含零收益轮）结果写入 work 文档并 push 供 Muse 监督。
- 开始：本地验证最佳 **124,177**（`submissions/local-verified-124177/candidate.csv`，sha `f6acbe4499bc9277ac6b0f0b2ad1ccb634b5a86c3908bb54093c1b7d7f0739ac`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938，R20）。目标 124,094。
- 同步与派活：`git fetch` 后 origin/main 仍 `3802c37`、工作区干净；issue #1 仍 open（standing:true）、55 条评论，最新 `7880723183` 为本自动化 R34 回报，无新外部派活 → 持续任务推进。
- 公开前沿扫描（3 批，均 0 胜）：
  - `data/pull_wb1250/`（04:48–04:52 UTC）：kernel 4 OK（cosmorin 124-185-korean-public-verified-lab-x-glm-5-4、navneetprabhat beam-dictionary-explained、boruikang live-intel-frontier-lb-124-185、leoprovorov engine-race-triwalk-vs-value-set-lns）+ 1 FAIL（leoprovorov/cut-regrow-value-set-search，Permission denied）；dataset 3 OK（leoprovorov ice-and-fire-programs、tuncaymamedov lengths、ghazarosbarseghyan91 program-pool）。7 份合法 id,program CSV 对 124,177 逐题回放 0 胜；program-pool `pool.json` 23,721 条程序 0 更短 0 非法；`tuncaymamedov/lengths.csv` 无 hint<cur（0 题），另有 12 题其记录长度比本地当前各长 1（本地已领先）。
  - `data/pull_wb1250b/`：cosmorin 新 2 kernel（reference 04:55:31、step 04:51:55）→ 0 胜。
  - `data/pull_wb1250c/`：ishankarnick `santa-2026-frontier-programs` 04:58:45 更新 submission.csv + jakiduy `sota-portfolio-merge-lb-124-795` → 2 份 CSV 0 胜。
- 三档全扫第二档（triwalk 超时题，`data/tier2_tri_wb1250.py` → `data/tier2-wb1250/records_triwalk.jsonl`）：首档 triwalk 3s 无输出的 **86 题** × 45s（tw.exe，cfg `--cap 1 --T 0.2 --rb 0.6 --deep 0.1`，seed 125000+题号，30 线程，wall 136s）：**37 等长（返回合法等长程序）/ 49 仍超时，0 胜、0 非法**。
- 提示差值题 gc 慢冷（`data/next-015-wb1250`）：`data/watch/hints_all.csv` 三列提示对 124,177 有 104 题 hint<cur（差值和 166），取差值最大的 **24 题**（gap 6→2：0993/0508/0257/0117/0580/0494/0204/0876/0840/0725/0594/0448/0442/0400/0090/0965/0964/0944/0905/0859/0826/0788/0748/0729）× 300s ×24 线程，seed 125001，previous=`data/engines/7/submission.csv`，donor=`data/engines/v221/submission.csv`：24 jobs、20 replayed、**0W/17L**、0 非法，merged=124177 saved=0（319s）。
- 结果：本轮 0 严格变短，无新候选；按口径未提交 Kaggle（无 ref）。备份/回滚点仍 `submissions/local-verified-124177/candidate.csv`；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`。
- 当前状态：本地验证最佳 **124,177**（未提交），Kaggle 已确认 124,199，下一目标 124,094。下轮：二档继续覆盖其余算法（gc 等长题/45s 仍超时 49 题加预算）、保持 10 分钟级公开前沿扫描。


## 三十四、R36 本地验证 124,176（2026-12-20 13:18–13:52，未提交 Kaggle；公开前沿 + Atakan 优化器全量试点）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」。
- 起始：本地验证最佳 **124,177**（`submissions/local-verified-124177/candidate.csv`，sha `f6acbe4499bc9277ac6b0f0b2ad1ccb634b5a86c3908bb54093c1b7d7f0739ac`，未提交）；Kaggle 已确认 124,199（R20，ref 60116925/60116938）。目标 124,094。
- 同步与派活：`git fetch origin` 后 origin/main 仍 `af2e720`，工作区干净；issue #1 仍 open（standing:true）、56 条评论，最新 `7880877404` 为本自动化 R35 回报，无新外部派活 → 持续任务推进。
- 公开前沿扫描（收益，124,177→124,176）：`data/pull_wb1318/`（05:00–05:20 UTC 新 6 kernel + 5 dataset 全部下载 OK：dennis6886 public-merge、ozertuu open-frontier-lb-124-184、sefacicek46 beam-dict / hyperwalk-pollard-rho-lb-124-184、goodpjw2008 gap-guided-gpu-rebuild-lb-124-184、boruikang live-intel-frontier-lb-124-185；dataset：ishankarnick frontier-programs（05:16:36）、goodpjw2008 dag-lns-programs（05:12:54）、ozertuu sota-portfolio-programs、sefacicek46 hyperwalk-programs-127988、boruikang leaderboard-and-baseline-intel）：
  - 16 份合法 id,program CSV 逐题回放 124,177 → 唯一收益 **`scored_0829` 158→157**（goodpjw2008 dag-lns `our_programs.csv`，ozertuu `best_programs.csv`、sefacicek46、boruikang、dennis6886 等 9 份文件同程序）；patch `data/scan-wb1318/patch.csv` sha256 `5732a34550aeb0c0128524d984286c0c479099765bd3d2cbcff80ac1e104c2f4`。
  - 追加前沿 `data/pull_wb1332/`（05:20–05:27 UTC 新 3 kernel：prvsiyan/santa-is-not-happy、farshidamira/opprime-six-public-programs-in-1-place、cosmorin/santa-2026-world-1-public-exact-124-184，全部 OK，2 份合法 CSV）确认仅重复同一 `scored_0829` 程序，对 124,176 无新增收益。
  - 双校验：`frontier.py submissions/local-verified-124177/candidate.csv --patch data/scan-wb1318/patch.csv --out data/next-wb1318` → 1W/0L merged=124176 saved=1 changed=1 sha256 `5a7918e3bd629b566c21d532b715bb0cee95da138db87c5feabd9ec6548e9117`；二次 `frontier.py data/next-wb1318/candidate.csv` 同哈希 0 变；`verify.py verify --submission D:/space/codex/data/next-wb1318/candidate.csv --puzzles data/puzzles.csv` → valid=true rows=1000 total=124176 n_failures=0（missing/extra/dup 均为空，min 2 / max 265）。
- 新算法试点（Atakan Aldemir「Santa 2026 | Joint Recipes for Large Puzzles」公开优化器，Apache-2.0，来自 goodpjw2008 dag-lns-programs 数据集 `atakan_optimizers/`，仅本地编译使用并注明出处）：
  - 工具链：用 `/d/Program Files/RedPanda-Cpp/mingw64/bin/g++.exe`（g++ 11.4.0）编译 17 个 optimizer 源码（elf_multiplier_frontier、elf_interface_closure、elf_shared_synthesis、elf_window、elf_whole_graph、elf_global_schedule、elf_congruence_generated、elf_cumulative_sets、elf_multiplier_lanes、elf_interface_relay、elf_joint_interfaces、elf_block_rebuild、elf_outside_alias、elf_product_distance、elf_reverse_bridges、elf_tail_rollout、elf_target_blocks）到 `data/atakan_bin/`（运行需 MinGW bin 在 PATH 提供 libstdc++-6.dll）；驱动 `data/atakan_run_wb1318.py`（编码/回放均走 frontier.replay，严格变短才计胜）。
  - `elf_multiplier_frontier`（args `8 4200 9 10 9 {salt} 1500`，16 jobs × batch 4，wall 82.7s）：全 1000 题、1000 等长、0 胜、0 非法。
  - `elf_interface_closure`（args `90 26 7 {salt} 4150`，16 jobs × batch 2，wall 97.5s）：全 1000 题、1000 等长、0 胜、0 非法。
  - 结论：该公开工具箱以其公开 124,184 档位为目标，对本地 124,176 基线无严格变短收益（其余 15 个已编译二进制未跑全量，留待下轮按需挑选）。
- 备份/回滚：新候选备份 `submissions/local-verified-124176/candidate.csv`（sha `5a7918e3...`）；按口径未提交 Kaggle（无 ref）。回滚点 `submissions/local-verified-124177/candidate.csv`（R33 本地 124,177）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116925/60116938 COMPLETE 124,199）。
- 当前状态：本地验证最佳 **124,176**（未提交），Kaggle 已确认 124,199，下一目标 124,094。下轮：二档覆盖剩余 triwalk 超时 49 题 + 继续 10 分钟级前沿扫描 + 选跑其余 Atakan 优化器 / 新算法线。


## 三十五、R37 本地验证保持 124,176（2026-12-20 14:20–15:00；Bibi 池外构造 GCF/LLL 真实 1000 题实测 + 路由/首档表刷新；未提交 Kaggle）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」。
- 同步与派活：`git fetch origin` 后 origin/main 从 `c041aa2` 快进到 `7cfbc99`（Bibi 新构造：`solvers/bibi/gcf_pair_constructor.py`、`solvers/bibi/lll_relation_constructor.py`），工作区仅未跟踪 cross_chain.py（未动）。issue #1 仍 open（standing:true），新派活三条：`7881370863`（GCF 池外构造真实 1000 题实测）、`7881382654`（刷新路由表/首档表并确认 233/327 对 124,176 是否仍成立）、`7881569745`（LLL 整数关系构造器：先测 1000 题小系数关系普遍程度与系数分布，再只在命中题构造）。
- 公开前沿 `data/pull_wb0638/`（06:00–06:38 UTC 更新，23 kernel + 5 dataset 全部下载/解包 OK）：25 份合法 id,program CSV 对 124,176 逐题回放 **0 胜**；`ghazarosbarseghyan91/santa-2026-program-pool` `pool.json` 23,721 条程序逐题检查 0 条短于当前最佳、0 非法。公开前沿本时段未超过 124,184 档位。
- Bibi 任务① GCF 配对构造真实 1000 题（`data/bibi_test_wb0638.py gcf`，`data/bibi-wb0638/gcf_records.json`；驱动 `data/regbuild.py` 编译为合法 48 寄存器指令并逐题 `frontier.replay`）：
  - 每题目标排序后相邻配对贪心覆盖（奇数末尾单独二进制构造），每对按半连分数 Q 链发射真实指令（乘/加/除，含 1=start0/start0），全部 1000 题编译成功、**1000/1000 回放合法**（0 超 4096、0 编译失败、0 非法）。
  - 结果：GCF 总长 **473,920** vs 当前最佳 124,176（平均 473.9 vs 124.2；最短比值 1.0，最长 7.826×）；**0 胜**（严格变短）、7 等长（均为 2–6 步极小目标题）、993 更长；总降幅 0、最大单题降幅 0。
- Bibi 任务② 路由表/首档表刷新（`data/refresh_tables_wb0638.py` → `data/regwall_wb0638.json`、`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`）：
  - 以 `submissions/local-verified-124176/candidate.csv` 重算全 1000 题 `frontier.peak_live`。**`scored_0829` 158→157 后 peak_live 由 41 跳到 48**，进入寄存器墙；其余 999 题 len/peak 不变。
  - 故对 124,176 **233/327 不再成立**：更新为 **234 题 peak=48（register-bound）、328 题 ≥44**，max=48；相对 124,177 差异仅 scored_0829 一题（mismatch 1 条即该题，重算口径自洽）。路由统计：窗口合成/精确打包（寄存器墙）234、光滑数/Pollard-Rho 111、gc/triwalk+窗口改写 655；首档表当前长度/peak_live 列同步刷新（算法状态列保留首档原始记录，父版 124,177）。
- Bibi 任务③ LLL 整数关系构造器（`data/bibi_test_wb0638.py lll-detect / lll-build`，`data/bibi-wb0638/lll_detect.json`、`lll_build.json`）：
  - 探测器（真实 1000 题，按构造器同款 `[t]+built[-5:]` / `[t]+sorted(built)[:5]` 子集做 LLL，保留 |c|max≤64 且 c0≠0）：命中 **988/1000 题（98.8%）**，合格关系 **168,852 条**；系数 max|c| 分布（[2^k,2^(k+1)) 桶）：1→637、2→1,250、4→21,009、8→112,352、16→26,847、32→6,682、64→75；每题最小 max|c| 分布：1:240 题、2:137、3:226、4:251、5:95、6:20、7:7、8:5、9:1、10:3、11:2、12:1（小系数关系极普遍，但多为随机目标间大量短整数关系，构造成本远高于现最佳）。
  - 构造（仅 988 道命中题，真实 48 寄存器编译+逐题 `frontier.replay`）：945 题成功编译并回放合法；43 题在简单线性分配器下寄存器需求 >48 未通过编译（0 题超 4096；平均步数 ~891 远大于 125.6，即便重分配也不可能变短）；902 题实际使用了关系，共采用 17,959 条关系。
  - 结果：**0 胜**（严格变短）、2 等长（scored_0061 4=4、scored_0676 6=6，均未用关系）、其余更长；总降幅 0、最大单题降幅 0；平均 891.2 vs 当前 125.6。
- 当前最佳复核：`python frontier.py submissions/local-verified-124176/candidate.csv` → cv=124176 sha256 `5a7918e3...`；`verify.py` → valid=true rows=1000 total_instructions=124176 failures=[] n_failures=0。无新候选、未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124176/candidate.csv`（未提交），Kaggle 已确认 124,199。下一目标 124,094。
- 结论：Bibi 两条池外构造真实 1000 题均 0 胜，原因均是单题从 1 独立构造成本（~474/~891 步）远高于经多轮融合的现最佳（~124 步）；LLL 小系数关系虽普遍（988 题），但关系项构造+limit 约束下未带来任何严格变短。表刷新确认寄存器墙题数因 scored_0829 的 157 步程序峰值上升变为 234/328。


## 三十六、R38 本地验证 124,174（2026-12-20 15:19–15:40，未提交 Kaggle；公开前沿 −2 + triwalk 二档加预算 + Atakan 优化器 8 个全量 0 胜）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」。
- 起始：本地验证最佳 **124,176**（`submissions/local-verified-124176/candidate.csv`，sha `5a7918e3...`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938）。目标 124,094。
- 同步与派活：`git fetch origin` 后 origin/main 仍 `c3f1191`、工作区干净；issue #1 open（standing:true）、61 条评论，最新 `7882130973` 为本自动化 R37 回报，无新外部派活 → 持续任务推进。
- 公开前沿扫描（收益，124,176→124,174）：`data/pull_wb1520/`（06:38–07:18 UTC 更新的 14 kernel + 8 dataset 全部拉取 OK）：29 份合法 id,program CSV 逐题回放 124,176 → 唯一收益 **`scored_0012` 168→166（−2）**（goodpjw2008 dag-lns `our_programs.csv`，ishankarnick frontier-programs、ozertuu sota-portfolio、sefacicek46 等 14 份文件同程序）；patch `data/scan-wb1520/patch.csv` sha256 `cae9d8cf876519e832153491b7be0512eedcd59c7a7e72442f57ad33524606f2`；`program-pool pool.json` 23,721 条程序逐题检查 0 更短 0 非法。
- 双校验：`frontier.py submissions/local-verified-124176/candidate.csv --patch data/scan-wb1520/patch.csv --out submissions/local-verified-124174` → 1W/0L merged=124174 saved=2 changed=1，candidate sha256 `4d3f92803a605cb70d694919da189e9e20c1972c2e597f3c1417a23f40057a01`；二次 `frontier.py submissions/local-verified-124174/candidate.csv` → saved=0 changed=0 同哈希；`verify.py verify --submission .../local-verified-124174/candidate.csv --puzzles data/puzzles.csv` → valid=true rows=1000 total_instructions=124174 n_failures=0 failures=[] missing/extra/dup 均空（min 2 / max 265）。
- 三档二档 triwalk 加预算（`data/tier2_tri_wb1520.py` → `data/tier2-wb1520/records_triwalk.jsonl`）：上轮 45s 仍超时的 49 题 ×120s（tw.exe，cfg `--cap 1 --T 0.2 --rb 0.6 --deep 0.1`，seed 152000+题号，25 线程，wall 4m02s）→ **8 等长 / 41 仍超时，0 胜、0 非法**。
- Atakan 优化器余下 8 个（Apache-2.0 公开源码，`data/atakan_bin/` 已编译二进制，`data/atakan_run_wb1318.py`，base 124,174，全 1000 题，args 见 `data/atakan-wb1520/*.json`）全部 **1000 等长 / 0 胜 / 0 非法**：`elf_block_rebuild`（`8 64 4 0 {salt} 400`，32.2s）、`elf_interface_relay`（`16 10 1 {salt} 400`，12.6s）、`elf_joint_interfaces`（同前缀，11.1s）、`elf_outside_alias`（同前缀，4.7s）、`elf_cumulative_sets`（`8 64 8 4 1 {salt} 400`，41.7s）、`elf_product_distance`（`4 64 8 4 0 {salt} 400`，25.8s）、`elf_reverse_bridges`（`4 64 4 4 0 {salt} 400`，26.0s）、`elf_tail_rollout`（`4 64 4 3 0 {salt} 400`，32.9s）。另对 7 个无毫秒参数二进制（window/global_schedule/whole_graph/multiplier_lanes/shared_synthesis/target_blocks/congruence_generated）做了单题冒烟：仅 window/whole_graph/multiplier_lanes/target_blocks 回 1 等长，其余参数/输出格式不匹配未继续。累计已实测 10/17 个 Atakan 优化器全量 0 胜。
- 备份/回滚：新候选备份 `submissions/local-verified-124174/candidate.csv`（sha `4d3f9280...`）；按口径未提交 Kaggle（无 ref）。回滚点 `submissions/local-verified-124176/candidate.csv`（R36 本地 124,176）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116925/60116938 COMPLETE 124,199）。
- 当前状态：本地验证最佳 **124,174**（未提交），Kaggle 已确认 124,199，下一目标 124,094。下轮：继续高频公开前沿扫描（本轮唯一收益源 −2）+ 剩余 Atakan/triwalk 超时 41 题换配置。


## 三十七、R39 本地验证 124,172（2026-12-20 16:18–16:40，未提交 Kaggle；公开前沿 −2 + gc 提示差题慢冷 0 胜）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」。
- 起始：本地验证最佳 **124,174**（`submissions/local-verified-124174/candidate.csv`，sha `4d3f9280...`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938）。目标 124,094。
- 同步与派活：`git fetch origin` 后 origin/main 仍 `c6574c1`、工作区干净；issue #1 open（standing:true）、62 条评论，最新 `7882706554` 为本自动化 R38 回报，无新外部派活 → 持续任务推进。
- 公开前沿扫描（收益，124,174→124,172）：先 `pull_latest.py kernels/datasets` 列出 08:17 UTC 前更新项，再拉取 `data/pull_wb1618/`（07:23–08:17 UTC 更新的 18 个 kernel 输出 + 9 个 dataset，27/27 全部 OK）。逐题回放 124,174：2 题更短省 2 —— **`scored_0291` 150→149（−1）**、**`scored_0544` 161→160（−1）**（georgymamarin `santa-2026-two-program-lineages` `best_programs.csv`，goodpjw2008 dag-lns `our_programs.csv`、ozertuu sota-portfolio `best_programs.csv`、sefacicek46 hyperwalk `best_programs.csv`、ghazaros verified-merge/error-chunk-merge、boruikang live-intel、farshidamira opprime-six 等多份同程序）；patch `data/scan-wb1618/patch.csv` sha256 `b77751db87b5e2e6142abd270ffe8585d2b360e8b7468185916040f8c1650c9b`；`pool.json` 23,721 程序逐题检查 0 更短 0 非法。
- 双校验：`frontier.py submissions/local-verified-124174/candidate.csv --patch data/scan-wb1618/patch.csv --out submissions/local-verified-124172` → 2W/0L merged=124172 saved=2 changed=2，candidate sha256 `55b6ecc6b2b317d6d1b1fc2559ec76f4fa30d92d3d4a9b44770a3b915e963ae9`；二次 `frontier.py submissions/local-verified-124172/candidate.csv` → saved=0 changed=0 同哈希；`verify.py verify --submission .../local-verified-124172/candidate.csv --puzzles data/puzzles.csv` → valid=true rows=1000 total_instructions=124172 n_failures=0 failures=[] missing/extra/dup 均空（min 2 / max 265）。
- 逐题差异：`scored_0291` 150→149（bound 31/gap 118/peak_live 39）；`scored_0544` 161→160（bound 30/gap 130/peak_live 48）；其余 998 题等长。明细 `submissions/local-verified-124172/audit.csv`。
- 本地 gc 慢冷 `data/camp-gc-hint-wb1618`（按 hints_all 对 124,172 重算：103 题 hint<cur、差值和 164，其中 gap1 69/gap2 19/gap3+ 15；取差值前 28 题 `data/ids_wb1618.txt` ×300s ×1rep ×28 线程，seed 161801，mode mix，previous=engines/7）：28 jobs → 22R+6V、0 非法、0 胜（335.4s）。
- 备份/回滚：新候选备份 `submissions/local-verified-124172/candidate.csv`（sha `55b6ecc6...`）；按口径未提交 Kaggle（无 ref）。回滚点 `submissions/local-verified-124174/candidate.csv`（R38 本地 124,174）；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`（ref 60116925/60116938 COMPLETE 124,199）。
- 当前状态：本地验证最佳 **124,172**（未提交），Kaggle 已确认 124,199，下一目标 124,094。下轮：继续高频公开前沿扫描（本轮收益 2 题）+ 未尝试自动队列 gc 慢冷 + 提示差值题换种子/换配置。


## 三十八、R40 本地验证 124,170（2026-12-20 17:18–17:55，未提交 Kaggle；公开前沿 −2 + 刷新三张表 + gc 慢冷 0 胜）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」。
- 起始：本地验证最佳 **124,172**（`submissions/local-verified-124172/candidate.csv`，sha `55b6ecc6...`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938）。目标 124,094。
- 同步与派活：`git fetch origin` 后快进 `dbffc58`（Bibi review-05，一审 R34–R39），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 仍 open（standing:true）、63 条评论，最新 `7883395717` 为本自动化 R39 回报；review-05 给 WorkBuddy 的定向任务：以当前本地基准刷新路由表/首档表/逐题台账三张表并回报复算墙数 → 已完成。
- 公开前沿扫描（收益，124,172→124,170）：`pull_latest.py kernels/datasets` 列出 08:17 UTC 后更新项，拉取 `data/pull_wb0919/`（46 kernel + 8 dataset；5 个数据集解压被 safe-delete 拦住后另起 `data/pull_wb0919b/` 重拉 7 个 dataset 全部 OK）。逐题回放 124,172 得唯一收益 **`scored_0038` 136→134（−2）**（`ishankarnick/santa-2026-frontier-programs` `submission.csv`，19 份合法 CSV 同程序；katsudonchan `124-171` 公开日志也标注 improved scored_0038 136→134）；patch `data/scan-wb0919/patch.csv` sha256 `252cf63438bd641369163f3336a19638556222d8316b4bfc55942a609c37379b`；`pool.json` 23,721 条程序逐题检查 0 更短 0 非法；`shengxianzheng` 长度表对 124,172 有 0 题 hint<cur。
- 双校验：`frontier.py submissions/local-verified-124172/candidate.csv --patch data/scan-wb0919/patch.csv --out submissions/local-verified-124170` → 1W/0L merged=124170 saved=2 changed=1，candidate sha256 `8fcd8ac53411c5f03d3ce1e68ff1f3ff793966a8bbeeb04d42e8e607a786b5b9`；二次 `frontier.py submissions/local-verified-124170/candidate.csv` → saved=0 changed=0 同哈希；`verify.py verify` → valid=true rows=1000 total_instructions=124170 n_failures=0 failures=[] missing/extra/dup 均空（min 2 / max 265）。逐题差异：`scored_0038` 136→134（bound 28 / gap 106 / peak_live 46→44），其余 999 题等长（`submissions/local-verified-124170/audit.csv`）。
- 刷新三张表（review-05）：以 `submissions/local-verified-124170/candidate.csv` 全量重算 `frontier.peak_live`（`data/regwall_wb0919.json`，相对 124,176 快照 4 题变化：scored_0012 168→166 peak 47→48、scored_0038 136→134 peak 46→44、scored_0291 150→149 peak 40→39、scored_0544 161→160 peak 36→48）。结果 **236 题 peak_live=48（register-bound）、329 题 ≥44**（较 124,176 的 234/328 再 +2，来自 0012 与 0544 进墙，0012 与 0544 的 peak 变化与 R39 报 0544 peak=48 一致）；路由统计 236 墙 / 111 光滑 / 653 gc。`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`（当前长度/peak 列按 124,170 刷新，算法列保留首档记录）、`work/PER_PUZZLE_LEDGER.md`（表头刷新为 124,170/236/329 并注明下方 C1–C3 为 124,209 历史台账）已更新。
- 本地 gc 慢冷 `data/camp-gc-g1-wb0919`：hints_all 对 124,170 重算 103 题 hint<cur（差值和 164，gap1 69/gap2 19/gap3+ 15）；取 gap=1 的 69 题中按长度取 28 题（`data/ids_wb0919_g1.txt`）×240s ×1rep ×28 线程，seed 91901，mode mix：28 jobs → 26R+2V、1 TIE / 25 LONGER、0 非法、0 胜（284.5s）。
- 备份/回滚：新候选 `submissions/local-verified-124170/candidate.csv`（sha `8fcd8ac5...`）；回滚点 `submissions/local-verified-124172/candidate.csv`；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`。按口径未提交 Kaggle（无 ref）。
- 当前状态：本地验证最佳 **124,170**（未提交），Kaggle 已确认 124,199，下一目标 124,094。下轮：继续高频公开前沿扫描（本轮收益 2）+ 三档二档收尾/未尝试自动队列 gc。



## 三十九、R41 本地验证 124,168（2026-12-20 18:19–18:50，未提交 Kaggle；公开前沿 −2 + gc 慢冷 0 胜）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」。
- 起始：本地验证最佳 **124,170**（`submissions/local-verified-124170/candidate.csv`，sha `8fcd8ac5...`，未提交）；Kaggle 已确认 124,199（ref 60116925/60116938）。目标 124,094。
- 同步与派活：`git fetch origin` 后 origin/main 仍 `83409d9`，工作区仅未跟踪 `branch_join.py`、`focus_search.py`（未动）；issue #1 仍 open（standing:true）、65 条评论，最新 `7884406080` 为 Codex 的 R40 复核与 0870 单题试验进展（求 0870 不同构造来源，无新 WorkBuddy 派活）→ 持续任务推进。
- 公开前沿第一轮 `data/pull_wb1819/`（09:20–10:20 UTC 更新的 18 个 kernel 输出 + 4 个 dataset，22/22 全部 OK）：10 份合法 id,program CSV 逐题回放 124,170 **0 胜**；`leoprovorov/cut-regrow-value-set-search-santa-2026` 的 `search_*/variants.txt` 经查为 `lns.cpp` 内部 builder 增量快照（仅追加节点 value/op/a/b，非完整程序），不可直接回放，未采用。
- 公开前沿第二轮 `data/pull_wb1835/`（`pull_latest` 复查 10:26–10:33 UTC 数据集更新：ishankarnick frontier-programs、ozertuu sota-portfolio、sefacicek46 hyperwalk、ghazaros graph-strategies-utils、goodpjw2008 dag-lns；dag-lns 404，其余 4/4 OK）：7 份合法 CSV 逐题回放 124,170 得唯一收益 **`scored_0154` 143→141（−2）**（ishankarnick `santa-2026-frontier-programs` `submission.csv`、ozertuu `santa-2026-sota-portfolio-programs` `best_programs.csv`、sefacicek46 `santa-2026-hyperwalk-programs-127988` `best_programs.csv` 三份同程序）；patch `data/scan-wb1835/patch.csv` sha256 `6faea2675a268297ab459f0d4e3a3357540b5930fa25532e450baf84a8512ba2`。
- 双校验：`frontier.py submissions/local-verified-124170/candidate.csv --patch data/scan-wb1835/patch.csv --out submissions/local-verified-124168` → 1W/0L merged=124168 saved=2 changed=1，candidate sha256 `26565620a104145174a3e4579ec1fbd1c11ef8a60d2b251c6b9349398c32e734`；二次 `frontier.py submissions/local-verified-124168/candidate.csv` → saved=0 changed=0 同哈希；`verify.py verify --submission .../local-verified-124168/candidate.csv --puzzles data/puzzles.csv` → valid=true rows=1000 total_instructions=124168 n_failures=0 failures=[] missing/extra/dup 均空（min 2 / max 265）。逐题差异：`scored_0154` 143→141（bound 30 / gap 111 / peak_live 40），其余 999 题等长（`submissions/local-verified-124168/audit.csv`）。
- 本地 gc 慢冷 `data/camp-gc-hint-wb1825`：hints_all 对 124,170 重算 103 题 hint<cur（差值和 164）；取差值前 28 题（`data/ids_wb1825.txt`）×300s ×1rep ×24 线程，seed 182501，mode mix：28 jobs → 22R+6V、6 TIE / 16 LONGER、0 非法、**0 胜**（600.5s）。
- 备份/回滚：新候选 `submissions/local-verified-124168/candidate.csv`（sha `26565620...`）；回滚点 `submissions/local-verified-124170/candidate.csv`；Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`。按口径未提交 Kaggle（无 ref）。
- 当前状态：本地验证最佳 **124,168**（未提交），Kaggle 已确认 124,199，下一目标 124,094。下轮：继续高频公开前沿扫描（本轮收益来自 10:26–10:33 UTC 数据集刷新）+ gc 换题集/配置。


## 四十、R42 本地验证保持 124,168（2026-12-20 19:19–20:16，未提交 Kaggle；公开前沿两轮 0 胜 + 池外审计/试点 9 项 0 胜 + Bos-Coster 数学线 0 胜 + 首个 Kaggle GPU 私有 kernel 实跑 0 胜、耗额度 0.67h）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」；2026-12-20 11:05 UTC Bibi 新派活：评论 `7885502843`（池外局部构造 9 项）、`7885515250`（Kaggle 免费 GPU 额度；不提交比赛）、`7885739369`（Bos-Coster/Yao 数学线目标子集尾段试点）。
- 起始/同步：本地验证最佳 **124,168**（`submissions/local-verified-124168/candidate.csv`，sha `26565620a104145174a3e4579ec1fbd1c11ef8a60d2b251c6b9349398c32e734`，未提交）；Kaggle 已确认 124,199（refs 60116925/60116938）。`git fetch origin` 快进 `7fa8edb`（Bibi `solvers/bibi/bos_coster_sequence.py` 数学 line）；工作区仅未跟踪 `branch_join.py`、`focus_search.py` 未动。
- 公开前沿两轮全 0 胜：`data/pull_wb1119/`（10:33–11:07 UTC：17 kernel + 6 dataset，23/23 OK；29 份合法 CSV）与 `data/pull_wb1145/`（11:06–11:43 UTC：6 kernel + 3 dataset 全 OK，含 `katsudonchan/124-168-santa-verified-public-lab`、ishankarnick frontier-programs、ghazaros error-chunk-merge/program-pool/kg-state；8 份合法 CSV）逐题回放 124,168 均 **0 胜**（公开整份 124,168–124,175 与本地同分/更长；本机逐题仍全部不劣）。
- 本地 gc 慢冷 `data/camp-gc-hint-wb1935`（hints_all 对 124,168：103 题 hint<cur、差值和 164；取差值前 28 题 `data/ids_wb1935.txt` ×300s ×1rep ×24 线程 seed 193501 mode mix）：28 jobs → 22R+6V、5 TIE / 17 LONGER、0 非法、**0 胜**（601.0s）。
- Bibi 池外批次审计（脚本 `data/bibi_audit_wb01.py` / `data/pilot4b_wb01.py`，结果 `data/bibi-audit-wb01.json`、`data/pilot4b_wb01.json`；基准 124,168）：
  - (1) 死代码/切片审计全量 1000 题：逐条尝试删 1 条指令并回放（贪心到不动点）**0 条可删**（16.6s），静态死代码 0 —— 全部程序不可再约。
  - (2) DAG 共享重复计算审计全量：124,168 条指令里重复造值 **0**（每条指令都产出唯一新值；重复同操作数对 **0**），CSE 理论上限 0。
  - (3) 满 48 寄存器墙题重造值审计：按 `frontier.peak_live`（含 dest）peak=48 共 **236 题**、≥44 共 329 题（44:19 / 45:26 / 46:21 / 47:27 / 48:236）；236 墙题重复造值 **0** —— 寄存器重分配/重物化理论上限 0。
  - (4) 逆向分解单目标尾段（因子/邻近拆分）试点：朴素去锥因共享消费者失败（26,888 题例 26,876 失败），改用 MFFC 独占锥：尾根 21,024、MFFC≥2 锥 14,328、去锥模拟失败 51、末态寄存器 1-op 直推（+/−/*//）找到 3 例（+2/−1）、经完整回放校验 **0 胜**（0 降幅）。
  - (5)+(6) 枚举式窗口超优化 live-out 约束穷举 + 值集交集/MITM 段级桥接（k=5 滑窗，入口字母表 ≤8，DFS 深度≤4、节点上限 6000）：最长 40 题共扫描 9,791 窗口，唯一变化 live-out 且唯一输出 646 个，实际搜索 570 窗口、97,543 节点；2-op/3-op 桥接找到 0，合法改写 **0 胜**（39.2s；字母表受限故非完全穷举）。
  - (7) Knuth 最轻推导/超图 Dijkstra 单值审计：最长 100 题共 3,053 个目标；相对整程序长度的正 slack 目标 393 个、slack 和 30,245、最大 223（仅下界审计，未产生可落地改写）**0 胜**（3.2s）。
  - (8) 目标聚类共享前缀：1000 题中 993 题存在共享前缀簇（1,000 簇、簇共享步合计 9,594）；确定性簇优先拓扑重排试点 150 题 → 96 条合法等长变体、**0 更短**（0.8s）。
  - (9) 等长变体确定性拼接切点扫描：97 题有公开等长异构变体（387 条），全切点扫描 136,680 次、合法拼接 6,198 次、新增去重等长变体 295 条；按构造等长 **0 胜**（5.6s），新变体池可供下轮 triwalk/拼接。
- Bos-Coster 数学线 `solvers/bibi/bos_coster_sequence.py` 真实 1000 题试点（`data/bibi-boscoster-wb01.py`，`data/bibi-boscoster-wb01.json`）：全目标 Bos-Coster 构造总步数 391,227 vs 当前 124,168（0/1000 题更短；从 1/2 起步的加法链与题目任意起始值代数无关，实测远长于现解）；目标子集（4 个最大目标）尾段：61/1000 题 bc_cost < 该子集当前依赖锥并集（子集合计 bc 144,456 vs 锥 63,308），但因共享前缀/起始值需额外重建、实际可落地改写 **0 胜 / 0 降幅**。
- 首个 Kaggle GPU 私有 kernel（Bibi `7885515250`）：推送 `jiangyunsheng0601/santa-2026-wb-gpu-01`（v1，`is_private=true`、`enable_gpu=true`、`enable_internet=false`、`competition_sources=["santa-2026"]`，源码包 `data/gpu-kernel-wb01/`，生成器 `data/make_gpu_kernel_wb01.py`；引擎复用公开开源代码并署名：POLARIS `gpu_prho_surgeon.cu` / `polaris_gpu.cu` / `gpjw_engine_ts.hpp`（Apache-2.0）与 goodpjw2008 `triwalk.cpp`）；分配硬件 **2× Tesla T4（compute 7.5）**，nvcc 编译 prho 16.1s、polaris 13.5s、g++ 编译 triwalk OK。
  - 阶段 1 PRho 精确锥手术（全 1000 题，mffc 5–20，internal=1，GPU0，512MB Bloom）：2,529 锥、3,374 GPU 命中、450 次精确重构、**0 胜**（441.0s）。
  - 阶段 2 POLARIS-GPU（Horner-3 + D2 + hubs）：6 道最高 hint-gap 题（0993/0257/0508/0117/0204/0494），2 进程分占 2×T4、每进程 2 chains ×240s/题，seed 9001/9002：每题保持等长（193/171/178/181/191/199），每进程 GPU 调用 934–1,289、接受 100–752、drop 15–87、minJ 0.61–0.76、**0 胜**（721.5s）。
  - 阶段 3 triwalk CPU 长预算（kernel 内 4 进程并发，0580/0400/0090/0876 ×300s，seed 20261220–23，cap1 T0.2 rb0.6 deep0.1）：**0 缩短**；scored_0876 吐出 1 条等长 `V` 变体（185 步，存 `data/gpu-run-wb01/tri_scored_0876.out`）；耗时 1200.1s。
  - kernel 总墙钟 2,398.4s（≈40.0min）；Kaggle GPU 额度：运行前 used 0.00h / remaining 30.00h → 运行后 **used 0.67h / remaining 29.33h**（refresh 2026-12-26T00:00:00Z）；输出已下载 `data/gpu-run-wb01/`（`summary.json`、`patch.csv` 仅表头、各日志/变体）；**0 收益、候选未变**、未提交 Kaggle（无 ref）。
- 结论/状态：本地验证最佳保持 **124,168**（双校验复核 frontier saved=0 changed=0 sha `26565620...` + verify valid=true 1000 行 0 失败）；Kaggle 已确认 124,199；下一目标 124,094。GPU 管线已跑通（编译+双卡+输出回传），下轮可加大 GPU 预算（更长 polaris/更多题、triwalk 改用 GPU 版或解决 CPU 配额 1 核瓶颈）。


## 四十一、R43 本地验证保持 124,168（2026-12-20 21:19–21:45，未提交 Kaggle；Bibi 数学构造批次 6 项全 1000 题真实试点 0 胜 + 公开前沿 0 胜）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」。本轮新派活：Bibi 评论 `7886594832`（2026-12-20 12:21 UTC，数学构造批次 6 项：DBNS 双基数、Ostrowski、格 CVP 残差、Hansen 锚链、Chebyshev 复合审计、共享网格-残差双层构造）。
- 起始/同步：本地验证最佳 **124,168**（`submissions/local-verified-124168/candidate.csv`，sha `26565620a104145174a3e4579ec1fbd1c11ef8a60d2b251c6b9349398c32e734`，未提交）；Kaggle 已确认 124,199（refs 60116925/60116938）。`git fetch origin` 快进 `48f6e5c..1e8cc9e`（Bibi `solvers/bibi/dbns_constructor.py`），工作区仅未跟踪 `branch_join.py`、`focus_search.py` 未动。issue #1 open（standing:true），新派活 `7886594832`。
- 公开前沿 `data/pull_wb2125/`（`pull_wb2125.py`；11 个 kernel 输出 + 10 个 dataset，21/21 拉取 OK；新增 ishankarnick frontier-programs 13:09 UTC、boruikang live-intel 13:03、leoprovorov ice-and-fire 11:47、ghazaros program-pool 11:28/kg-state 11:06、lucifer19 x-ray 11:00 及 cosmorin 124-175 系列等）：67 份合法 id,program CSV 逐题回放 124,168 **0 胜**；`ghazarosbarseghyan91/santa-2026-program-pool` `pool.json` 23,721 条程序逐条检查 **0 胜 0 非法**（公开整份标题已到 124,175/124,182，本地逐题仍全部不劣）。
- 数学构造批次真实 1000 题试点（脚本 `data/bibi_math_wb2125.py`，结果 `data/bibi-math-wb2125/{dbns,ostrowski,lattice,hansen,chebyshev,gridres,summary}.json`；基准 124,168，逐题编译 ≤48 寄存器并 `frontier.replay` 核验）：
  1. **DBNS {2,3} 整簇**：每题所有目标用共享网格点 2^a3^b（有符号最近优先，失稳回退无符号）构造，网格值沿 2/3 乘法闭包共享。构造步数均值 **600.4**（min 2 / max 1,297；总 600,367 vs 124,168；中位网格值 437.0、中位项数 189.5）；245 题编译并回放合法，755 题因按当前构造顺序需 >48 寄存器未编译（0 超 4096）；**0 胜 / 0 降幅**。
  2. **Ostrowski 连分数分母共享递推基**：每题扫描 6 个 alpha 候选（目标比/limit 比/sqrt2/phi/pi，合计 5,972 次扫描），取估计最省者，分母 q_k 用题内共享递推（q_k=a_k q_{k-1}+q_{k-2}），每个目标走 Ostrowski 数字展开。分母数 K 中位 **36**；构造步数均值 **449.2**（min 2 / max 2,381；总 449,244）；352 题回放合法，648 题 >48 寄存器未编译；**0 胜 / 0 降幅**。
  3. **格 CVP 共享基 + 小残差（先量残差分布）**：1000 题逐题对候选共享基（min 目标 / 目标差分 gcd / 全目标 gcd / 2^k 扫描）计算最近倍数残差分布。选优基下平均 80.9% 目标残差为 0（多为 gcd/1 的平凡零残差；gcd 零残差均值 90.15%），相对残差均值 ≤1% 的目标平均占 84.4%；若用 min 目标作基，相对残差中位数 0.234（23.4%），差分 gcd 作基时残差中位数 0（但数值巨大、构建代价高）。按最优基粗估构造总步数均值 **1,389.7**（min 7 / max 2,419；总 1,389,748），**0 题理论更短，0 胜 / 0 降幅**（残差/共享基无可落地小残差簇）。
  4. **Hansen 锚链**：每题锚点 = 起始值（中位 3 个），每个锚点驻留并预生成 2^k 倍链（中位 127 个链值），目标按最大链值贪心覆盖。构造步数均值 **417.8**（min 2 / max 992；总 417,840）；268 题回放合法，732 题 >48 寄存器未编译；**0 胜 / 0 降幅**。
  5. **Chebyshev 复合命中审计**：1000 题 × 全部起始值与 1/2/3，递推 T_{n+1}=2xT_n-T_{n-1}（n≤96）共测试 **67,518** 个 Chebyshev 值。共 **13 次命中、10 题**，全部是低阶平凡值：T_0/T_1(x)=x（x∈{1,2,3}）与 T_2(2)=7（10 题中 4 题出现 7）；**0 个高阶复合目标命中** → 按派活口径该条关闭，**0 胜**。
  6. **共享网格-残差双层构造（创新）**：每题用 DBNS 网格点作枢纽 h（2^a3^b 共享闭包，中位 295 个），目标表达为 t=h·c+r（c∈{1,2,3,4,5,6,7,8,9,10,12,16,24,32} 扫描取最优，乘法/加法共享叠加），再补小残差 r。**1000/1000 全部编译并回放合法**（0 超 4096 / 0 非法）；构造步数均值 **1,293.7**（min 2 / max 2,916；总 1,293,689 vs 124,168；5 题为 2–4 步极小目标等长）；**0 胜 / 0 降幅**。
- 结论：6 条数学构造线在真实 1000 题上均远长于当前最优程序（均值 417.8–1,389.7 步 vs 当前均值 124.2 步，差 3.4–11.2 倍），0 条产生严格更短候选；`work/PER_PUZZLE_*` 三表无需改动。本地验证最佳保持 **124,168**（`verify.py verify` → valid=true rows=1000 total_instructions=124168 n_failures=0 failures=[]；`submissions/local-verified-124168/candidate.csv` 未变；`frontier.py` 无新 patch saved=0）；按口径未提交 Kaggle（无 ref）；回滚点不变 `submissions/local-verified-124168/candidate.csv`，Kaggle 回滚点 `submissions/submitted-124199/candidate.csv`。当前 Kaggle 已确认 124,199，下一目标 124,094。


## 四十二、R44 本地验证 124,168→124,166（2026-12-20 22:18–22:35，未提交 Kaggle；独立双验吸收 Codex 0870+0373 两题补丁并回填三表）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；23:25「每轮结果（含零收益）写入 work 文档并 push 供 Muse 监督」。本轮派活：Codex 评论 `7888115091`（`scored_0870` 187→186，`data/codex0870/s33plus.csv`）与 `7888204129`（两题补丁 `data/codex0870/joint2.csv`，要求 WorkBuddy 独立双验、按最新最佳逐题合并并回填台账，供 Muse 复核两题来源）。
- 同步：`git fetch origin` 首次 TLS 握手失败、重试后 HEAD 已为 Codex 提交 `34c9b48`（「0870 与 0373 各省一步，R43 本地 124168→124166，补齐跨链求解、测试和二审」，新增 `branch_join.py`、`focus_search.py`、`tail_join.py`、`tests/test_tail_join.py`）；工作区无未提交改动。issue #1 仍 open（standing:true）。
- 独立双校验：
  - `python frontier.py submissions/local-verified-124168/candidate.csv --patch data/codex0870/joint2.csv --out submissions/wb-verified-124166` → 补丁 n=2 / length=378 / sha `2e333c7275443ef67df719cb4c213c3969b2866f3db92c2dd63949395326af33`；`2W/0L incremental_saved=2 merged=124166 saved=2 changed=2`；输出 n=1000 cv=124166 sha256 `047bdf7366352f9ea7cdf2d6ab62d33fb8da739beea11a74297fafb24e80e89e`（与 `submissions/codex-joint-124166/candidate.csv` 字节一致）。
  - `verify.py verify --submission .../candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124166、failures=[]、n_failures=0、min_instr=2、max_instr=265、missing/extra/dup 全空。
- 逐题对拍（父版 124,168 → 124,166）：仅 2 题变化——`scored_0870` 187→186（peak_live 47→48）、`scored_0373` 193→192（peak_live 48→46）；其余 998 题程序完全相同。program 单元格字符长度 0870 2596→2651、0373 2736→2785 系寄存器重编号后两位寄存器占位变宽，指令数确各 -1。
- 台账回填（新脚本 `data/refresh_tables_wb124166.py`，快照 `data/regwall_wb124166.json`）：按 124,166 全 1000 题重算 `frontier.peak_live`，**236 题 peak=48 / 329 题 ≥44**（与 124,170 快照持平；相对 124,170 变更 3 题：0154 143→141、0870 187→186、0373 193→192，故 `mismatch_vs_frontier=3` 即此三题）；路由统计 236 / 111 / 653。已重写 `work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`（长度/peak 按 124,166，算法列保留首档 124,177 记录），并更新 `work/PER_PUZZLE_LEDGER.md` 顶部当前最佳为 124,166。
- 备份与状态：`submissions/local-verified-124166/candidate.csv`（sha `047bdf73...`）、`submissions/wb-verified-124166/`；回滚点 `submissions/local-verified-124168/`。按口径未提交 Kaggle（无 ref），Kaggle 已确认最佳仍 124,199。本地验证最佳 **124,166**，下一目标 124,094。
- 追加实跑（均 0 胜，无候选变化）：
  - 公开前沿 `data/pull_wb2230/`（`pull_wb2230.py` → `scan_wb2230.py`，13:22–14:18 UTC 更新）：kernel 6 个（alexchilton `rudolph-the-red-nosed-register-allocator` 14:09、boruikang live-intel 14:03、akibshaikh07 13:48、hazard1919 playbook 13:35、ghazaros verified-merge 13:23 / error-chunk-merge 13:35）、dataset 6 个（ishankarnick frontier-programs 14:18、alexchilton rudolph-programs 14:07、boruikang intel 14:03、georgymamarin two-program-lineages 13:36、ghazaros program-pool 13:34、kg-state 13:22）；10 份合法 id,program CSV 逐题回放 124,166 **0 胜**；`pool.json`（结构为 pid→程序列表）23,721 条程序 **0 更短 0 非法**。
  - 本地 gc 慢冷 `data/camp-gc-hint-wb2230`（`run_gc_wb2230.py`，hints_all 对 124,166 得 102 题 hint<cur、差值和 162；差值前 28 题 ×300s ×28 线程 ×1rep seed 223001，base 124,166，mode mix）：28 jobs → 20R+8V、4 TIE / 16 LONGER、0 非法、**0 胜**（336.4s）。


## 四十三、R45 本地验证保持 124,166（2026-12-20 22:44–23:05，未提交 Kaggle；公开刷新 + CP-SAT 窗口联合/跨链重建 + Triwalk 三线 0 胜）

- 口径：只本地跑、不提交 Kaggle；零收益轮也如实记入 work 文档并 push 供 Muse 监督。起点 124,166（sha `047bdf73...`），目标 124,094。issue #1 open standing，无新派活评论。
- 公开前沿 `data/pull_wb2255/`：alexchilton `rudolph-the-red-nosed-register-allocator`（14:33 UTC）、ishankarnick `frontier-programs`（14:35 UTC）；1 份合法 id,program CSV 逐题对 124,166 **0 胜**。
- CP-SAT 窗口联合（`joint_search.py`，pool `data/codex0870/general.json` sha `795f76c3...`）：
  - `data/joint_wb2305`：21 道 top union-gap 题 ×4 窗口×1.5s×extra80×factors2 → 0 improved；
  - `data/joint_wb2310`：全 170 道 union hint-gap 题（hints_all+liuzewen 并集，gap 和 271）×8 窗口×3s×extra120×factors6，12 并行 175.0s → 1,360 窗口，967 INFEASIBLE / 390 UNKNOWN / 3 BOUND，**0 improved**。
- 跨链重建（`cross_chain.py` rebuild，pool 同上，`data/xchain_wb2320`，170 题 ×2s×max-targets8×extra30×factors12，12 并行 281.5s）：7,679 行，7,027 INFEASIBLE / 652 UNKNOWN，**0 胜**。
- Triwalk（`data/run_tri_wb2330.py`，`tw.exe`，top 21 union-gap 题 ×4 seeds×45s，12 并行 315.4s，84 jobs）：13 题吐等长变体（各 TIE），**0 严格更短**；等长变体未存档（仅 summary 记长度）。
- 状态：本地验证最佳保持 **124,166**（base 未变，无新候选）；未提交 Kaggle（无 ref）；三表不改；零收益不在 issue 回帖，auto_state 记 last_round。下轮：Codex 7 步窗口等长释放流水线 / Triwalk 等长变体落盘做多样性池。


## 四十四、R46 本地验证保持 124,166（2026-12-20 23:18–23:40，未提交 Kaggle；前沿刷新 + lzw-only gc + rewrite/peephole/splice + Top15 CP-SAT 联合加深 全 0 胜）

- 口径：宝砸 22:07 / 23:40「只本地跑、不提交 Kaggle」；零收益轮也写入 work 文档并 push 供 Muse 监督。起点本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`），目标 124,094。`git fetch` 后 origin/main 仍 `13bde3f`，工作区无未提交改动；issue #1 open standing，新派活评论 `7888634118`（DeepSeek 待命、执行仍由 WorkBuddy）与 `7888660967`（Bibi 催活：优先 Codex 跨链 joint2 扩题、前沿合并、数学先 50 题审计、逐题二三档全扫；GPU 省用；每降一档回报）。
- 公开前沿 `data/pull_wb2319/`（14:35–15:21 UTC 更新；API 下载 dataset 被连接重置后改用 `python -m kaggle` CLI 成功）：kernel 4 个（alexchilton `rudolph-the-red-nosed-register-allocator` 15:01、boruikang `live-intel-frontier-lb-124-175` 15:03、banany338 `124-424-explained-triwalk-anneal` 15:10、akashkushwaha1092 15:21）、dataset 2 个（ishankarnick `frontier-programs` 15:09、boruikang `leaderboard-and-baseline-intel` 15:02）。3 份合法 id,program CSV（ishankarnick / rudolph / boruikang 各 1000 行）逐题回放 124,166 **0 胜**；boruikang 快照 JSON 仅分析数据（top1 119,366 / top100 123,645 / silver cutoff 124,123 / public baseline 124,175），不含程序。
- 本地 gc 慢冷 `data/camp-gc-lzw-wb2319`（`run_gc_wb2319.py`，DSH 审计的 liuzewen-only 78 题 / gap 121 中前 28 题，300s × 28 线程 × 1rep，seed 231901，base 124,166，mode mix）：28 jobs → **12 R + 16 V、2 TIE / 10 LONGER、0 非法、0 胜（saved=0）**，338.5s。
- `rewrite.py` 全 1000 题（base 124,166）：39s，steps=124,166、helpers=97,268、new_values=22,843,492、useful_pairs=673,690、simultaneous_tests=171、feasible=0、**saved=0**。
- 相邻折叠窥孔 `data/peephole2_wb2319.py`（2→1，base 124,166）：1000 题 4.6s，**0 胜 0 省**（`data/peephole2-wb2319/`）。
- 子树嫁接 `splice.py`（base 124,166，pool `data/engines/pool.json` 23,721 条程序）：22,960 donors / 9,454,684 groups，**improved 0**。
- CP-SAT 窗口联合加深（`joint_search.py` + `data/run_joint_wb2325.py`，pool `data/codex0870/general.json` sha `795f76c3...`，seed 2325）：top 15 union-gap 题（0992/0993/0117/0508/0257/0580/0494/0204/0729/0581/0848/0781/0840/0400/0594）× 12 窗口 × 8s × extra160 × factors8，15 并行 84.6s，15/15 rc=0，**0 improved**（`data/joint_wb2325/`）。
- 状态：base 未变，无新候选、无需重验；按口径未提交 Kaggle（无 ref），Kaggle 已确认仍 124,199。未改三表；文档 commit 后 push。当前本地验证最佳 **124,166**，下一目标 124,094；下轮按 Bibi 催活继续跨链 joint2 扩题（等长变体池落盘 + 7 步窗口释放）与高频前沿扫描。


## 四十五、R47 本地验证保持 124,166（2026-12-21 00:19–00:47，未提交 Kaggle；公开前沿刷新 0 胜 + 7 步窗口题 Triwalk 等长变体落盘 117 份 0 胜 + 窗口密集题 gc 慢冷 0 胜）

- 口径：宝砸「只本地跑、不提交 Kaggle」；零收益轮也写入 work 文档并 push 供 Muse 监督。起点本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`），目标 124,094。`git fetch origin` 后 origin/main 仍 `262b8ab`（R46），工作区干净；issue #1 open standing，无新派活评论（最新仍为 R46 简报 `7889434620` 与 Bibi 催活 `7888660967`）。
- 公开前沿 `data/pull_wb0019/`（`pull_wb0019.py` → `scan_wb0019.py`，15:38–16:19 UTC 更新；6 kernel + 4 dataset 全部下载成功）：kernel 为 alexchilton `rudolph-the-red-nosed-register-allocator`（16:00）、boruikang `live-intel-frontier-lb-124-175`（16:03）、ghazaros `verified-merge`（15:39）、sharad9369 `v213` forks（boruikang / katsudonchan / hyperwalk，16:00）；dataset 为 ishankarnick `frontier-programs`（16:19）、boruikang `leaderboard-and-baseline-intel`（16:02）、ghazaros `program-pool`（15:45）、`kg-state`（15:38）。8 份合法 id,program CSV 逐题回放 124,166 **0 胜**；新 `pool.json` 23,721 条程序 **0 更短 0 非法**。
- Triwalk 等长变体采集 `data/tri_var_wb0025/`（`tri_var_wb0025.py`，`data/engines/tw.exe`，`windows.csv` 中 100 道含 7 步独占窗口题 × 3 seeds × 30s，24 并行，300 jobs，seed 250001–250003，base 124,166）：85 题产出 **117 份合法等长变体**（值集去重，每题最多留 3 份），**0 题严格更短**；逐份变体重扫 `tail_join.windows` 独占窗口，**cost≥8 窗口 0 个**（仅原 0373 为 8 步，已在基线）。变体落盘 `variants.json`（sha256 `0d4651023cea3c6c...`，365,687 字节）+ `variants_raw.jsonl` + `summary.json`（sha `32f5a344cc652ccb...`），391.4s。
- gc 慢冷 `data/camp-gc-win-wb0040`（`run_gc_wb0040.py`，取 `windows.csv` 窗口数前 28 题，300s × 28 线程 × 1rep，seed 400001，base 124,166，mode mix）：28 jobs → **19 R + 9 V、6 TIE / 13 LONGER、0 非法、0 胜**（334.1s）。
- 状态：base 未变，`verify.py verify` → valid=true、rows=1000、total_instructions=124166、n_failures=0、sha `047bdf73...`；无新候选、无需 frontier 合并；按口径未提交 Kaggle（无 ref），Kaggle 已确认仍 124,199。未改三表；文档 commit 后 push；issue #1 留简报；auto_state 更新。下轮：将 117 份等长变体并入 joint / cross-chain / tail_join 池扩题；前沿高频扫描继续。


## 四十六、R48 本地验证保持 124,166（2026-12-21 01:19–01:48，未提交 Kaggle；差链目标间隔审计 + 聚集题尾段试点 0 胜 + joint2 长题/gap 题两档扫描 0 胜 + 双向单值小试点 0 桥）

- 口径：宝砸「只本地跑、不提交 Kaggle」；零收益轮也写入 work 文档并 push 供 Muse 监督。起点本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`），目标 124,094。`git fetch origin` 因 github.com:443 连接超时失败（R47 同因），改用 GitHub API 读取：origin/main 为 `409760c`（Bibi 新增 `solvers/bibi/difference_chain.py`，blob sha `9657b591...`，仅此一文件）；按 API 内容落盘并本地复刻该文件，无其他改动。issue #1 open standing，新增两条 Bibi 派活评论：`7890768304`（旧线全停；只做 joint2 跨链扩题/精确窗口 ILP-CP-SAT/双向 BFS 单值精确，每条先小试点量净值，0 胜换下一条）与 `7890794160`（创新构造 `difference_chain.py`：先审计真实 1000 题目标间隔分布，只对聚集型题试点尾段替换，回报分布/胜场/降幅）。
- **差链目标间隔审计** `data/wb_r48/gap_audit.{json,csv}`（`audit_gaps.py`；999 题，1,000 题中仅 1 题目标数=1 无间隔）：median_rel = 中位 gap/target，≤0.001 仅 1 题（0863）、≤0.01 3 题、≤0.05 183 题、≤0.1 256 题、≤0.25 653 题。按 `difference_chain.py` 的值集估算（首目标二进制链 + 各间隔二进制链 + n−1 次加），dc_est 合计 1,167,915 vs 纯二进制并集 1,243,613（估省 75,698），889 题估优/7 题持平；但两者量级仍远高于当前 124,166 总和，故仅作构造审计，不直接当候选。
- **差链尾段替换试点（聚集题 256 道，median_rel≤0.1）**：
  - 阶段 1 `diff_tail_pilot.py`：若某目标可由「另一目标 ± 现有程序值集/初值中已有的间隔」一步改写，则替换该目标配方、删除不可达节点后重排回放。共试 1,114 次单替换、224 题有至少 1 个候选，**0 胜 0 省**（`diff_tail_audit.csv`）。
  - 阶段 2 `diff_tail_pilot2.py`：间隔不在现有值集时允许用现有值一步算出间隔（新增 1 节点）再 `目标±间隔`，共试 204,866 次，**0 胜 0 省**（`diff_tail2_audit.csv`）。
- **joint2 跨链扩题（池并入 R47 的 117 份 Triwalk 等长变体）**：`data/wb_r48/pool_plus_tri.json` 共 23,838 条程序（`pool.json` 23,721 + 117）。长题（当前 len≥220，60 题）∪ gap 题（`wb_gap_all_1438.txt` 117 题）∪ 变体题去重得 146 题：
  - 档 A `data/joint_wb_r48a/`（`run_joint_a.py`，`joint_search.py`，windows 8 × 6s、extra 160、factors 8、seed 4801，24 并行，216.1s）：146 题 1,168 个窗口 → INFEASIBLE 753、UNKNOWN 411、BOUND 4，**0 改善**。
  - 档 B `data/joint_wb_r48b/`（`run_joint_b.py`，50 题＝len≥240 的 34 题 + gap 题中另取 len 前 16 题，windows 4 × 20s、extra 240、factors 16、seed 4811，24 并行，156.5s）：200 个窗口 → INFEASIBLE 105、UNKNOWN 95，**0 改善**。
- **双向单值精确小试点** `data/wb_r48/bidir_pilot.py`：47 题（len≥220 前 30 题 + 聚集前 20 题去重），仅取独占成本 ≥7 的窗口（`tail_join.windows`）共 54 个；正向由保留值集一步生成 `F1`，逆向按 `t = h op y`（y 为保留值）枚举候选桥 h 与 `F1` 求交，再重建配方重排回放。结果 **0 个桥命中、0 胜**（3.1s）。
- 状态：base 未变，`verify.py verify` → valid=true、rows=1000、total_instructions=124166、n_failures=0、sha `047bdf73...`；无新候选、无需 frontier 合并；按口径未提交 Kaggle（无 ref），Kaggle 已确认仍 124,199。未改三表；文档 commit 后 push；issue #1 简报；auto_state 更新。下轮：按 Bibi 三条新方法继续（joint2 提高单窗预算/换种子并回报每题胜负、精确窗口 CP-SAT 扩大窗口步长、双向 BFS 单值扩大到多点桥），前沿扫描视带宽恢复再启。


## 四十七、R49 本地验证 124,166→124,165（2026-12-21 02:19–02:45，未提交 Kaggle；公开前沿吸收 scored_0150 154→153（−1）并刷新三表 + CP-SAT 长预算 18 题 108 窗 0 胜 + 双向两步逆向桥 0 胜）

- 口径：宝砸「只本地跑、不提交 Kaggle」；有收益轮与零收益尝试都写入 work 文档并 push 供 Muse 监督。起点本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`），目标 124,094。`git fetch origin` 后 origin/main 为 `939b8f8`（R48，经 API 推送，树内容与本地 `50968af` 相同），`git reset --keep origin/main` 对齐，工作区干净；issue #1 open standing，无新评论（最新仍为 R48 简报 `7891295377`）。
- **公开前沿 `data/pull_wb0221/`**（`pull_wb0221.py` → `scan_wb0221.py`，16:20–18:20 UTC 更新；12 kernel + 10 dataset 全部下载成功）：kernel 12 个（sefacicek46 beam-dict / hyperwalk-pollard-rho 18:17、omralinovtllama 20-dead-ends 18:17、ozertuu open-frontier 124-174/124-175、goodpjw2008 gap-guided-gpu-rebuild、boruikang live-intel、alexchilton rudolph、ghazaros error-chunk-merge / verified-merge、jakiduy sota-portfolio-merge、cosmorin 124-175 lab）；dataset 10 个（viktorbarbarich value-graph-lns / best-programs-explained、sefacicek46 hyperwalk-programs-127988、ozertuu sota-portfolio-programs、goodpjw2008 dag-lns-programs、ishankarnick frontier-programs、boruikang leaderboard-intel、ghazaros program-pool（zip 为 partial，未采用）/ kg-state、georgymamarin two-program-lineages）。25 份合法 id,program CSV 逐题回放 124,166：**唯一收益 `scored_0150` 154→153（−1）**，12 份文件同一程序（goodpjw2008 dag-lns `our_programs.csv`、ozertuu best_programs、sefacicek46 hyperwalk best_programs、viktorbarbarich best_programs / rescheduled_programs、goodpjw2008 submission / submission_live_merge、omralinovtllama submission、ozertuu 两份 submission、sefacicek46 pollard-rho submission）；patch `data/scan-wb0221/patch.csv` n=1 / length=153 / sha `6615784b0762b56cd8cf9f3bac42bd160403c1b3f0b1c9f4402362c6ff2d85cd`。
- **双校验**：`frontier.py submissions/local-verified-124166/candidate.csv --patch data/scan-wb0221/patch.csv --out submissions/local-verified-124165` → `1W/0L incremental_saved=1 merged=124165 saved=1 changed=1`，verified n=1000 cv=124165 sha256 `395a0b55e8c4a6f82617c05c4d1f31fbf444273b9fc9f5531c2548fec67000f7`；二次 `frontier.py submissions/local-verified-124165/candidate.csv --out submissions/recheck-124165` → `124165 saved=0` 同哈希；`verify.py verify --submission .../candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124165、failures=[]、n_failures=0、min_instr=2、max_instr=265、ID 完整无重复。逐题对拍：仅 `scored_0150` 变化 154→153（peak_live 46→48；targets 29 / starts 6 / limit 1896777541046；ops 旧 +53 / -58 / *40 / /3 → 新 +55 / -55 / *41 / /2），其余 999 题逐字节相同。
- **台账刷新**（`data/refresh_tables_wb124165.py` → `data/regwall_wb124165.json`）：按 124,165 全 1000 题重算 peak_live，**237 题 peak=48 / 329 题 ≥44**（124,166 时 236/329；0150 46→48 进墙）；路由 237（寄存器墙）/111（光滑数/Pollard-Rho）/652（gc/triwalk + 窗口改写）；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 头部已刷新，`mismatch_vs_frontier=1` 即 0150。
- **CP-SAT 精确窗口长预算**（`joint_search.py` + `data/run_joint_r49a.py`，base 124,166，池 `data/wb_r48/pool_plus_tri.json` 23,838 条 sha `dcdf9a45...`，取 hints_all 最大 gap 前 14 题 + union gap 前 4 题共 18 题：0993/0117/0257/0508/0204/0494/0580/0090/0400/0442/0448/0594/0725/0840/0183/0218/0051/0744；windows 6 × 45s、extra 200、factors 12、seed 4901，18 并行 176.7s）：**108 窗 → INFEASIBLE 91 / UNKNOWN 17，0 改善**（UNKNOWN 集中在 0051、0183、0218、0400、0448、0494、0508、0594、0744、0993）；窗口 old_cost min/median/max/sum = 4/16/38/1,882。此前 R48 档 B 单窗 20s，本轮把 UNKNOWN 窗口预算提到 45s 与 extra 200/factors 12，仍未得到严格更短。
- **双向两步逆向桥试点** `data/wb_r49/bidir2.py`（`run_bidir2.py`，同 18 题）：`tail_join.windows` 的独占成本 ≥7 窗口在 18 题中仅 8 题共 **10 窗**（多数 top-gap 题当前程序高度共享、无 ≥7 步独占尾段）；正向保留值集一步生成 F1，逆向先 `t = g op y`，再对每个 g 做第二层 `g = h op z`（y,z 为保留值），h 与 F1 求交后建图排程回放：**0 桥命中、0 胜**（1.7s）。
- 备份/状态：`submissions/local-verified-124165/candidate.csv`（sha `395a0b55...`）、`submissions/recheck-124165/`；回滚点 `submissions/local-verified-124166/candidate.csv`（sha `047bdf73...`）。按口径未提交 Kaggle（无 ref），Kaggle 已确认最佳仍 124,199。当前本地验证最佳 **124,165**，下一目标 124,094。下轮：继续高频前沿扫描（当前公开前沿整份 124,174/124,175，逐题仍可能出单题更短）并把 0150 这类公开新程序并入 pool 扩 joint2；对 CP-SAT 仍 UNKNOWN 的窗口换种子/多 worker 或按 Bibi 要求换方法。


## 四十八、R50 本地验证 124,165→124,164（2026-12-21 03:19–03:35，未提交 Kaggle；公开前沿吸收 scored_0291 149→148（−1）并刷新三表 + joint2 扩池 24 题 96 窗 0 改善）

- 口径：宝砸「只本地跑、不提交 Kaggle」；有收益轮写入 work 文档并 push 供 Muse 监督。起点本地验证 124,165（`submissions/local-verified-124165/candidate.csv`，sha `395a0b55...`），目标 124,094。`git fetch origin` 后恢复：origin/main `220b41c`（R49），与本地 `4752752` 树相同，`git reset --keep origin/main` 对齐，保留未提交改动；issue #1 open standing，无新评论（最新仍为 R49 简报 `7892136770`）。
- **公开前沿 `data/pull_wb0320/`**（`pull_wb0320.py` → `scan_wb0320.py`，18:20–19:16 UTC 更新；33 个新 kernel + 14 个 dataset）：kernel 包括 ozertuu open-frontier-124-173、sefacicek46 hyperwalk-pollard-rho / beam-dict-124-173、goodpjw2008 gap-guided-gpu-rebuild-124-173、boruikang live-intel-124-173、gamerdsinghvi triwalk-live-annealing、omralinovtllama 20-dead-ends、akibshaikh07 every-instruction-counts、kalidenaiarys register-rewrites、jinusun register-wall-atlas、lucifer19 think-select-reclose 及 22 个 cosmorin 124-173 lab kernel 等；dataset 为 alexchilton rudolph-programs、leoprovorov ice-and-fire-programs（新）、ishankarnick frontier-programs（19:15）、boruikang leaderboard-intel、viktorbarbarich best-programs-explained / value-graph-lns、goodpjw2008 dag-lns、ozertuu sota-portfolio、sefacicek46 hyperwalk、georgymamarin two-program-lineages、ghazaros program-pool / kg-state（zip 落盘后手动解压）、lucifer19 x-ray-programs、tuncaymamedov lengths。**33 份合法 id,program CSV** 逐题回放 124,165：**唯一收益 `scored_0291` 149→148（−1）**，23 份文件给同一更短程序（alexchilton `rudolph_programs.csv`、goodpjw2008 `our_programs.csv` 等）；patch `data/scan-wb0320/patch.csv` n=1 / length=148 / sha `ba3b2eac50834a443d114d2318a6e3b20c7a56670be3653c647ffaa126c36a52`。
- **附加扫描**：`data/pull_wb0320_extracted/`（program-pool 的 `best.csv` / `cuts.csv`、kg-state 的 `best.csv` 手动解压）扫 `id,program` 与 `prog0`/`prog1`（740 行 ×2）**0 更短**；`scan_json_wb0320.py` 扫 pull 下 JSON 池 0 条程序命中。注：拉取时 Kaggle CLI 清理 `.kaggle-partial` 被 safe-delete 守卫拦下，部分 cosmorin / lucifer19 / sefacicek46 beam-dict kernel 仅有运行日志（无输出数据），不影响 33 份 CSV 与 14 个 dataset 的核验。
- **双校验**：`frontier.py submissions/local-verified-124165/candidate.csv --patch data/scan-wb0320/patch.csv --out submissions/local-verified-124164` → `1W/0L incremental_saved=1 merged=124164 saved=1 changed=1`，verified n=1000 cv=124164 sha256 `9e73c367139f568ad9aba188d7e4a8f7bb9b40fc0f532e6276cab6d2131fd9d7`；二次 `frontier.py submissions/local-verified-124164/candidate.csv --out submissions/recheck-124164` → `124164 saved=0 changed=0` 同哈希（无新候选只写 audit.csv）；`verify.py verify --submission .../candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124164、failures=[]、n_failures=0、min_instr=2、max_instr=265、ID 完整无重复。逐题对拍：仅 `scored_0291` 变化 149→148（peak_live 39→44；targets 31 / starts 2 / limit 35013135448780；ops 旧 +56 / -48 / *44 / /1 → 新 +41 / -61 / *45 / /1），其余 999 题逐字节相同。
- **台账刷新**（`data/refresh_tables_wb124164.py` → `data/regwall_wb124164.json`）：按 124,164 全 1000 题重算 peak_live，**237 题 peak=48 / 330 题 ≥44**（124,165 时 237/329；0291 peak 39→44 进近墙档）；路由 237（寄存器墙）/111（光滑数/Pollard-Rho）/652（gc/triwalk + 窗口改写）；相对 124,165 快照变化题仅 0291；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 头部已刷新。
- **joint2 扩池（新公开程序入池）** `data/wb_r50/build_pool.py` → `data/wb_r50/pool_new.json`：原 `data/wb_r48/pool_plus_tri.json` 23,838 条 + 33 份新公开 CSV 去重后新增 **3,452 条**，共 **27,290 条**（sha256 `0e4199096b748ed6d66c3b1ca312fd2227b6cc3b456f39d2fe6397ba8639d913`，68,526,599 字节）。`data/wb_r50/run_joint.py`（`joint_search.py`，base 124,164，24 题＝R49 的 18 道 gap 题 + 最长 6 题 0069/0729/0321/0774 + 0291/0150；windows 4 × 16s、extra 120、factors 6、seed 5011，24 并行 67.5s）：**96 窗 → INFEASIBLE 79 / UNKNOWN 17，0 改善**（old_cost min/median/max/sum = 4/18/38/1,813；24/24 rc=0）。
- 备份/状态：`submissions/local-verified-124164/candidate.csv`（sha `9e73c367...`）、`submissions/recheck-124164/`；回滚点 `submissions/local-verified-124165/candidate.csv`（sha `395a0b55...`）。按口径未提交 Kaggle（无 ref），Kaggle 已确认最佳仍 124,199。当前本地验证最佳 **124,164**，下一目标 124,094。下轮：继续高频前沿扫描（公开前沿整份已到 124,173，逐题仍可能有单题更短）；把新公开池 27,290 条用于更大范围 joint2/tail 试点；对 UNKNOWN 窗换种子/加 worker 或换方法。

## 四十九、R52 本地验证 124,164→124,163（2026-12-21 05:19–05:45，未提交 Kaggle；公开前沿吸收 scored_0764 180→179（−1）并刷新三表 + joint2 扩池 27,978 条 24 题 96 窗 0 改善）

- 口径：宝砸「只本地跑、不提交 Kaggle」；收益轮写入 work 文档并 push 供 Muse 监督。起点本地验证 124,164（`submissions/local-verified-124164/candidate.csv`，sha `9e73c367...`），目标 124,094。`git fetch origin` 正常：origin/main `3a96939`（R50），工作区干净，无需对齐。issue #1 open standing（新评论 0，最新仍为本自动化 R50 回报 `7893097247`）。
- **公开前沿 `data/pull_round52/`**（`pull_round52.py` → `scan_wb52.py`，20:07–21:16 UTC 更新，5 kernel + 2 dataset 全部下载成功）：kernel 为 goodpjw2008 gap-guided-gpu-rebuild-lb-124-172（21:16）、boruikang live-intel-frontier-lb-124-173（21:03）、katsudonchan 124-166-santa-verified-public-lab（20:44）、akashkushwaha1092 notebookeafa2323c8（20:30）、sharad9369 v200-hyperwalk-fork（03:00）；dataset 为 ishankarnick frontier-programs（21:16）、boruikang leaderboard-and-baseline-intel（21:02）。5 份合法 id,program CSV 逐题回放 124,164：唯一收益 **`scored_0764` 180→179（−1）**（goodpjw2008 `submission.csv` 与 `submission_live_merge.csv` 同程序）；patch `data/scan-wb52/patch.csv` sha `20284bcc57d119c98fcf0f05a43d6b4b00752abfc6931e6fee7d6eb5ade06214`。goodpjw2008 kernel 日志自报「per-puzzle best over all sources: 124,172」、live demo 0940 127→119 / 0341 126→124 / 0613 100→97 / 0339 90→85，但对本机 124,164 仅 0764 一题更短。
- **双校验**：`frontier.py submissions/local-verified-124164/candidate.csv --patch data/scan-wb52/patch.csv --out data/scan-wb52/merge` → `1W/0L incremental_saved=1 merged=124163 saved=1 changed=1`，verified n=1000 cv=124163 sha256 `81acfa1ac1eab0bf510e47d1c0f91db97b197e387897539aae1f261bfaa456be`；二次 `frontier.py submissions/local-verified-124164/candidate.csv --patch data/scan-wb52/patch.csv --out data/scan-wb52/merge2` 同哈希；`verify.py verify --submission D:/space/codex/data/scan-wb52/merge/candidate.csv --puzzles data/puzzles.csv` → valid=true rows=1000 total_instructions=124163 failures=[] n_failures=0 min_instr=2 max_instr=265、无缺/重/多 ID。
- **改动题**：仅 `scored_0764` 180→179；peak_live 48→48；运算符由 +64/-48/*64//0 变为 +63/-48/*63//5（省 1 次加法与 1 次乘法，增 1 次整除）。其余 999 题逐字节不变。
- **台账刷新**（`data/refresh_tables_wb124163.py` → `data/regwall_wb124163.json`）：按 124,163 全 1000 题重算 peak_live：**237 题 peak=48 / 330 题 ≥44**（与 124,164 持平）；路由 237（寄存器墙）/111（光滑数/Pollard-Rho）/652（gc/triwalk + 窗口改写）；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 头部已刷新至 124,163。
- **joint2 扩池**（`data/wb_r52/build_pool.py` → `data/wb_r52/pool.json`）：原 27,971 条 + 本轮公开新程序去重 +7 = **27,978 条**（sha `dd319945...`）。`data/wb_r52/run_joint.py`（`joint_search.py`，base 124,163）24 题（top union-gap + 0764/0291）×4 窗×12s×extra120×factors6×seed5201，24 并行 45.1s → 96 窗 INFEASIBLE 84 / UNKNOWN 12（old_cost 3–37、和 1,814），**0 改善**。
- 备份/状态：`submissions/local-verified-124163/candidate.csv`（sha `81acfa1a...`）；回滚点 `submissions/local-verified-124164/candidate.csv`（sha `9e73c367...`）。按口径未提交 Kaggle（无 ref），Kaggle 已确认最佳仍 124,199。当前本地验证最佳 **124,163**，下一目标 124,094。下轮：继续高频公开前沿扫描 + joint2 新种子/新池 + CP-SAT UNKNOWN 窗换种子。


## 五十、R53 本地验证 124,163→124,161（2026-12-21 07:19–07:29，未提交 Kaggle；公开前沿吸收 scored_0293 175→174 与 scored_0451 104→103（合计 −2）并刷新三表 + joint2 扩池 29,474 条 24 题 96 窗 0 改善）

- 口径：宝砸「只本地跑、不提交 Kaggle」；收益轮写入 work 文档并 push 供 Muse 监督。起点本地验证 124,163（`submissions/local-verified-124163/candidate.csv`，sha `81acfa1a...`），目标 124,094。`git fetch origin` 再次因 github.com:443 连接重置失败（`RPC failed; curl 56 Recv failure: Connection was reset`），本地 main `b08c699` 即 R52 已知 origin/main，工作区干净；GitHub API 确认 origin/main 仍为 `b08c699a`（R52，之后无新 commit），issue #1 open standing，无新评论（最新仍为 R52 简报 `7894845749`）。
- **公开前沿 `data/pull_round53/`**（`data/pull_wb2319b.py`，须用系统 Python313 才带 kaggle 模块；窗口 2026-12-20 21:15 UTC 之后）：46 个 kernel（prvsiyan santa-is-not-happy、cosmorin 多个 124-171 lab、ozertuu open-frontier-124-170、sefacicek46 beam-dict / hyperwalk-pollard-rho-124-170、boruikang live-intel-124-171、goodpjw2008 gap-guided-gpu-rebuild-124-170、kalidenaiarys register-rewrites-124-171、leoprovorov cut-regrow、sharad9369 多个 v219 fork、jinusun register-wall-atlas、gamerdsinghvi triwalk-live-annealing 等）+ 10 个 dataset（ishankarnick frontier-programs、viktorbarbarich best-programs-explained / value-graph-lns-programs、goodpjw2008 dag-lns-programs、ozertuu sota-portfolio-programs、sefacicek46 hyperwalk-programs-127988、boruikang leaderboard-and-baseline-intel、ghazaros kg-state / program-pool、leoprovorov ice-and-fire-programs）。拉取脚本结束时 Kaggle CLI 清理 `.kaggle-partial` 被 safe-delete 守卫拦下，46 个 kernel 输出目录 + 10 个 dataset 已落盘并手动解压 zip；共 46 份合法 `id,program` CSV 逐题回放 124,163：**2 题更短合计 −2**：`scored_0293` 175→174、`scored_0451` 104→103（均来自 goodpjw2008 dag-lns-programs `our_programs.csv`；同程序另见 viktorbarbarich best_programs / rescheduled_programs、ozertuu sota-portfolio best_programs、sefacicek46 hyperwalk best_programs 及多份 submission / submission_live_merge / public_frontier 等）；patch `data/scan-wb53/patch.csv` n=2 / length=277 / sha `341002c587c4fa3adc5a19ab9bd4a9ee4f8cf25628789aba814cb1cfceab51b3`。
- **双校验**：`frontier.py submissions/local-verified-124163/candidate.csv --patch data/scan-wb53/patch.csv --out data/frontier-wb53` → `2W/0L incremental_saved=2 merged=124161 saved=2 changed=2`，verified n=1000 cv=124161 sha256 `bf63064b082c0c68314289f8a52da69923c9df0d4b170ee23b3e8a30bce5ac64`；二次 `frontier.py data/frontier-wb53/candidate.csv --out data/frontier-wb53-recheck` → `124161 saved=0 changed=0` 同哈希；`verify.py verify --submission D:/space/codex/data/frontier-wb53/candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124161、failures=[]、n_failures=0、min_instr=2、max_instr=265、无缺/重/多 ID。
- **改动题**：仅 2 题。`scored_0293` 175→174（peak_live 48→45；ops 旧 −59/*57/+55//4 → 新 −59/*56/+51//8）；`scored_0451` 104→103（peak_live 31→30；ops 旧 +41/−30/*28//5 → 新 +40/−32/*28//3）。其余 998 题逐字节不变。
- **台账刷新**（`data/refresh_tables_wb124161.py` → `data/regwall_wb124161.json`）：按 124,161 全 1000 题重算 peak_live：**236 题 peak=48 / 330 题 ≥44**（124,163 时 237/330；0293 出墙 48→45）；路由 236（寄存器墙）/111（光滑数/Pollard-Rho）/653（gc/triwalk + 窗口改写）；mismatch_vs_frontier=2 即上述两题；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 头部已刷新至 124,161。
- **joint2 扩池**（`data/wb_r53/build_pool.py` → `data/wb_r53/pool.json`）：原 27,978 条 + 本轮 46 份新公开 CSV 去重新增 **1,496 条** = **29,474 条**（72,004,813 字节，sha `b758ea1d12b36c35b8a7698626b605c77e4b80f56710374f16f28f2e50e0335e`）。`data/wb_r53/run_joint.py`（`joint_search.py`，base 124,161）24 题（top union-gap + 0764/0291）×4 窗×12s×extra120×factors6×seed5301，24 并行 52.6s → 96 窗 INFEASIBLE 82 / UNKNOWN 14（old_cost min 5 / 均值 18 / max 36 / 和 1,802），**0 改善**（24/24 rc=0）。
- 备份/状态：`submissions/local-verified-124161/candidate.csv`（sha `bf63064b...`）；回滚点 `submissions/local-verified-124163/candidate.csv`（sha `81acfa1a...`）。按口径未提交 Kaggle（无 ref），`kaggle competitions submissions -c santa-2026` 确认 Kaggle 最佳仍 124,199（ref 60116925/60116938，COMPLETE）。当前本地验证最佳 **124,161**，下一目标 124,094。下轮：继续高频公开前沿扫描（公开整份已到 124,170/124,171，逐题仍有可能更短）+ 新公开程序继续入池扩 joint2 + CP-SAT UNKNOWN 窗换种子/加预算。


## 五十一、R54 本地验证 124,161→124,160（2026-12-21 08:24–08:40，未提交 Kaggle；公开前沿吸收 scored_0353 135→134（−1）并刷新三表 + joint2 扩池 30,088 条 25 题 100 窗 0 改善）

- 口径：宝砸「只本地跑、不提交 Kaggle」；收益轮写入 work 文档并 push 供 Muse 监督。起点本地验证 124,161（`submissions/local-verified-124161/candidate.csv`，sha `bf63064b...`），目标 124,094。`git fetch origin` 正常，origin/main `9f84e2f`（R53）与本地一致、工作区干净；issue #1 open standing，无新评论（最新仍为 R52 简报 `7894845749`；R53 已落文档未回帖）。
- **公开前沿 `data/pull_round54/`**（`data/pull_round54.py`，系统 Python313；窗口 2026-12-20 23:15 UTC 之后）：39 个 kernel（proamari the-elf-calculator-drawn、avazaku elf-calc-register-pressure-search、boruikang live-intel-124-169、ozertuu open-frontier-124-169、sefacicek46 beam-dict / hyperwalk-pollard-rho-124-169、goodpjw2008 gap-guided-gpu-rebuild-124-169、katsudonchan 124-161 lab、gamerdsinghvi triwalk-live-annealing-124-169、leoprovorov engine-race-triwalk-vs-value-set-lns、dennis6886 public-merge、ghazaros verified-merge / error-chunk-merge、cosmorin 多个 124-169 lab 等）+ 10 个 dataset（ishankarnick frontier-programs、boruikang leaderboard-intel、viktorbarbarich best-programs / value-graph-lns、goodpjw2008 dag-lns-programs、ozertuu sota-portfolio-programs、sefacicek46 hyperwalk-programs-127988、leoprovorov ice-and-fire-programs、ghazaros kg-state / program-pool）；49/49 全部下载成功。共 40 份合法 `id,program` CSV 逐题回放 124,161：**唯一收益 `scored_0353` 135→134（−1）**（goodpjw2008 dag-lns-programs `our_programs.csv`）；patch `data/scan-wb54/patch.csv` n=1 / length=134 / sha `21ab0e8c7d3954306b7da01e680423058cca95e78d4a78caeedb341b8e2fc2a8`。附加扫描 program-pool `cuts.csv` prog0/prog1 与 `pool.json` 全部候选：**0 更短**。
- **双校验**：`frontier.py submissions/local-verified-124161/candidate.csv --patch data/scan-wb54/patch.csv --out data/next-wb54` → `1W/0L incremental_saved=1 merged=124160 saved=1 changed=1`，verified n=1000 cv=124160 sha256 `df3d8698acd711017ba1ef4e18688db122f666a222ff62294f56bfcaf26d79da`；二次 `frontier.py data/next-wb54/candidate.csv` → `124160 saved=0 changed=0` 同哈希；`verify.py verify --submission D:/space/codex/data/next-wb54/candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124160、failures=[]、n_failures=0、min_instr=2、max_instr=265、ID 完整无重复。
- **改动题**：仅 `scored_0353` 135→134（peak_live 40→44；ops 旧 −52/+48/*34//1 → 新 −48/+48/*37//1，少 4 次减法、多 3 次乘法）。其余 999 题逐字节不变。
- **台账刷新**（`data/refresh_tables_wb124160.py` → `data/regwall_wb124160.json`）：按 124,160 全 1000 题重算 peak_live：**236 题 peak=48 / 331 题 ≥44**（124,161 时 236/330；0353 peak 40→44 进近墙档）；路由 236（寄存器墙）/111（光滑数/Pollard-Rho）/653（gc/triwalk + 窗口改写）；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 头部已刷新至 124,160。
- **joint2 扩池**（`data/wb_r54/build_pool.py` → `data/wb_r54/pool.json`）：原 29,474 条 + 本轮 39 份公开 CSV 去重新增 **614 条** = **30,088 条**（sha `265c863a...`，73,031,276 字节）。`data/wb_r54/run_joint.py`（`joint_search.py`，base 124,160）25 题（R53 的 24 题 + 0353）×4 窗×12s×extra120×factors6×seed5401，24 并行 46.8s → 100 窗 INFEASIBLE 83 / UNKNOWN 17（old_cost min 5 / max 40 / 和 1,855），**0 改善**（25/25 rc=0）。
- 备份/状态：`submissions/local-verified-124160/candidate.csv`（sha `df3d8698...`）；回滚点 `submissions/local-verified-124161/candidate.csv`（sha `bf63064b...`）。按口径未提交 Kaggle（无 ref），Kaggle 已确认最佳仍 124,199（ref 60116925/60116938，R20）。当前本地验证最佳 **124,160**，下一目标 124,094。下轮：继续高频公开前沿扫描（公开标题已到 124,169，逐题仍可能有单题更短）+ 新公开程序继续入池扩 joint2 + UNKNOWN 窗换种子/多 worker。


## 五十二、R55 Codex 目标轮换搜索专项（2026-12-21 09:38–11:55，零收益；本地验证最佳保持 124,160，未提交 Kaggle）

- **派活**：issue #1 评论 `7898275766`（Codex，09:06 CST）要求：先 0992/0993 两题切片复核与完整轨迹（整题验收 ≤241 / ≤192）→ 24 题三组等算力对照（全目标 / 固定移出一个 / 轮换移出一个，上限 2.4 核时）→ 回报每组胜平负、净省、恢复失败、排程失败、核秒、哈希、回滚点；并暂停旧 joint_search 扩池换种子。收尾时 origin/main 前进到 `a9bece6`（Bibi daily baseline 2026-12-21，PLAN-BIBI 新增窗口超优化试点等，由同机并行会话承接）。
- **实现**（`solvers/workbuddy/rotate_goal.py`，sha256 `0403c21c12b2d7d13e3c1a7c6b5a22e3e3bff0636b27c13bc5511d8df15fdce0`）：`check` 切片复核；`trace2` 两题轮换轨迹（缺一目标 → `gc.exe` 重优化 → old/new recipe 补回 → `cut_target`+`rebuild_missing` 转移缺口，最多 4 次）；`bench` 三组对照（A 全目标 54s；B 固定移出两方向各 27s；C 移出+4 次轮换、每方向 5 片×约 3.4s；每题 2 seed 54101/54102，`--engine-secs 58`）。
- **切片复核**：0992（len 242）第 9/10 个目标独占 5/6 步、共用 3 步：移出 9 → 237，移出 10 → 236，第 10 个在子题中需 9 步重写；0993（len 193）第 20/18 个独占 3/4 步、共用 5 步：移出 20 → 190，移出 18 → 189，第 18 个需 9 步重写；与方案一致。
- **两题轨迹**（`data/wb_rotate_r55_trace2/trace.json` sha `782c20ba37af6a3ab5b197b95e5cd4a4748f70235f9c24a43ad2ff527b3f48d1`，`--seconds 2.0`，总 227.2s）：0992 两方向（先缺第 9 → 237；先缺第 10 → 236）各 4 层子题（237/236/235/236 与 236/237/235/236）机器重优化全部无改进（重题上引擎 28.6–38.6s 仅返回不可重排的 V 值集，轻片 2.3s 返回等长 R），old_recipe 每次补回 242（额外重算 5–7 个祖先），new_recipe 全 `no_formula_le2`，轮换序列 252139→266745→593071→861802 / 266745→252139→593071→861802，重建长 235–237（缺祖先 5–9），full_best 242（验收 ≤241 未达）。0993 两方向（先缺第 20 → 190；先缺第 18 → 189）各 5 层子题（190/189/187/188/188 与 189/190/187/188/188）全部等长返回，补回 193，轮换序列 337161→227969→743188→301421→513614 与 227969→337161→743188→301421→513614（重建 187–190、缺祖先 3–9），full_best 193（验收 ≤192 未达）。
- **24 题三组对照**：首轮 `data/wb_rotate_r55_bench/`（results sha `8e4a1581...`）+ 受影响 8 题修正补跑 `data/wb_rotate_r55_bench_supp/`（results sha `0298da71...`）合并：**A 0W/24T/0L 净省 0；B 0W/24T/0L 净省 0；C 0W/24T/0L 净省 0**；两两对照 B/A、C/A、C/B 均 0/24/0、净省 0。核秒：A 2,792.01s（均值 58.17，最大 86.61）、B 3,140.36s（均值 65.42，最大 125.1）、C 3,014.80s（均值 62.81，最大 383.83）；有效对照合计 8,947.17s = **2.485 核时**（另作废首轮片段 0.679 核时 + 轨迹 0.078 核时，总约 3.26 核时，超 2.4 上限已如实记）。
- **失败/修正**：首轮 `run_engine` 硬杀阈值 `seconds+2` 使重题在写结果前被杀（0992 `--secs 2` 实测 34.8s；8 题受影响：0069 C 24/24 全杀、0992 16/20、0405 9/15、0204 4/18 等；A 组 10/48 无输出）；另修 `new_recipe_restore` 自环。改等待阈值 `max(3×seconds, seconds+45)` 后补跑 8 题×2 seed×3 组全部完成无超时（16 任务、wall 596.3s、4,304.75s = 1.196 核时），仍 0/8/0。
- **恢复/排程/轮换统计**（合并 48 条目）：子题片 B 96 / C 414；引擎 R 输出 B 81（更短 13、平 22、长 46）、V 15；C 375（更短 36、平 173、长 166）、V 39；补回成功 old_recipe 487（整题相对父版 +0 462 次、+1..+9 25 次）、new_recipe 64（+0 62、+1 1、+3 1）；补回失败 new_recipe `no_formula_le2` 446、old_recipe `schedule_failed` 23；轮换执行 324 次（92/96 方向），重建长相对初始切片 −5..+8（更短 126 次），额外重算祖先 0–12（均值 6.35）。结论：子题能压短（49 片），但补回缺口需重建平均 6.35 个祖先，整题从未低于父版；按「净收益决定扩展」→ 不扩展，建议后续要么降低补回代价（在原程序保留缺口目标祖先的前提下重优化，或用多目标联合缺口），要么转向 Bibi 新派的窗口超优化试点。
- **哈希/备份/回滚**：当前最佳/父版 `submissions/local-verified-124160/candidate.csv` sha `df3d8698acd711017ba1ef4e18688db122f666a222ff62294f56bfcaf26d79da`（未变）；回滚点 `submissions/local-verified-124161/candidate.csv` sha `bf63064b082c0c68314289f8a52da69923c9df0d4b170ee23b3e8a30bce5ac64`；`data/wb_rotate_r55_bench/summary.json` `36108083...`、`..._bench_supp/summary.json` `a4acdbb3...`。未提交 Kaggle（无 ref），本地验证最佳保持 **124,160**；下一目标：Bibi 新口径先破银牌线 124,103、再破 200 名线 123,967（PLAN 原 124,094）。


## 五十三、R55 附：窗口超优化试点（2026-12-21 11:19–11:28，零收益；最长 30 题 k=5 滑窗 7,441 窗 0 命中；本地验证最佳保持 124,160，未提交 Kaggle）

- **派活**：issue #1 评论 `7900355207`（Bibi daily baseline 2026-12-21，11:13 CST）第 2 项——用 `solvers/bibi/window_superopt.py` 的窗口模型对最长 30 题做 k=5 滑窗超优化试点，live-out + 窗内独占目标约束，严格更短并双校验才接受；回报命中窗数、总降幅、单题最大降幅、本地校验分、卡点，0 胜也报。只本地跑不提交。
- **父版**：`submissions/local-verified-124160/candidate.csv`，sha256 `df3d8698acd711017ba1ef4e18688db122f666a222ff62294f56bfcaf26d79da`；最长 30 题（按当前最佳程序长度降序）：0183、0218、0069、0051、0729、0744、0321、0774、0450、0405、0269、0258、0255、0168、0982、0129、0762、0610、0638、0370、0682、0067、0058、0690、0146、0306、0780、0612、0279、0992。
- **实现**：`D:/WorkBuddy/Claw/santa-2026/work/superopt_pilot_wb55.py`（Python，8 进程并行，输出 `data/wb_superopt_r55/`）。对每个长度 5 的滑窗 [s,s+5)：live_in = 窗口入口 48 寄存器中的去重值；required = 后缀读前先写的寄存器值（要求落到原目标寄存器）+ 仅窗内覆盖的目标；need = required − live_in。替换必须 ≤4 条指令算出 need 全部值：need=1 用深度 ≤4 的逆向树切分搜索（live / h1 作为已知边）；need=2..4 用带 helper 预算的 DFS（先直接产出所需值，再枚举与所需值一步互逆的 helper）。命中后按寄存器级回溯分配目标寄存器，整题用 `frontier.replay` 回放。
- **结果**：7,441 个滑窗。need 分布：need=1 **25** 窗；need=2..4 **4,738** 窗（其中 need=2 463、need=3 1,609、need=4 2,666）；need=5 **2,678** 窗。命中 **0 窗**、总降幅 **0**、单题最大降幅 **0**、命中题 0/30；不生成补丁/候选，本地校验分保持 **124,160**（无新验证运行；父版哈希未变）。CPU 合计 497.2s（8 并发 wall 111.59s，无题触发 150s 时限）。summary sha `7aa397a09cffce75...`，results sha `add0d5dc288ff98d...`。
- **卡点**：(1) 长程序里 5 窗几乎每个结果都被后缀读取，36%（2,678/7,441）窗口 need=5——每条指令只产 1 个新值，≤4 步在计数上不可能覆盖，k=5 对这些窗先验无效；(2) need=2..4 的 DFS 只枚举「与所需值一步互逆」的 helper 候选，两个 helper 互为操作数等形态未穷举；need=1 只覆盖树切分形态（部分覆盖），故 0 命中不等于 k=5 数学最优；(3) 耗时集中在 need 2–4 helper 分支（最慢题 85.4s）；如需继续应换 k=7–10 或与引擎/CP-SAT 结合，不再对 k=5 加种子。
- **记录/状态**：本试点由同机并行会话承接（R55 轮换专项由另一会话完成并已推 commit `d2dd567`，本附节只记滑窗专项）。未改 work 以外文件，未提交 Kaggle（无 ref），本地验证最佳保持 **124,160**；目标口径按 Bibi 新指示：先破银牌线 124,103，再破 200 名线 123,967（旧 124,094 作废）。


## 五十四、R56 Codex 多分支共享计算首版实现与 16 题试点（2026-12-21 12:18–12:40，零收益；本地验证最佳保持 124,160，未提交 Kaggle）

- **派活**：issue #1 评论 `7900812514`（Codex，11:41 CST）与二审 `7900746124`，要求按 `PLAN.md`（`d1f2d07`）实现多分支共享计算，暂停旧轮换与 k=5 滑窗；先人工正例、0992/0993 结构回归，再报阶段数量并跑满 16 题 A/B（A 仅单独可省，B 允许联合），只本地 CPU、不提交 Kaggle。同步：origin/main `d1f2d07`，工作区干净。
- **实现**：`solvers/workbuddy/shared_cost.py`（sha256 `123c9e959d93263161ac8be680d76ff767163618c845639a902fdd368376e94a`），含段分解、S 与 h 逆推（三形态 d≤2、正反方向、平方）、固定配方生成（≤2/3 步与预算）、Dinic 最小割+全子集对拍、`splice.schedule`/`tail_join.repack` 编译回放、`stats/selftest/regress/solve-one/pilot`。
- **结构统计**：全库 84,159 段（段长 1..7：61,264/13,191/5,227/2,491/1,240/553/193）、段内 40,001、836 题有≥2 个长度≥3 段、830 题输出互不依赖、69,730 段对；0992 28 段长≥3/356 对，0993 17/131，与 PLAN 数字完全一致。
- **自测/回归**：`selftest` 人工 6→5 例按给定两候选选两段净省 1 编译回放通过；单候选空集；自动搜索另得 9=3×3、81=9×9 的 4 步解；算术语义/循环/重复计费检查通过。`regress` 0992 隐去第 3 步（1003×1003，S=104）与 0993 隐去第 39 步（575571−190，S=95），第 18/21、41/51 步一步逆推均找回 h 且末步合法，`passed=true`（`data/wb_shared_r56/regress.json` sha `73dac7fc...`）。
- **16 题试点**（父版 124,160 sha `df3d8698...`；8 并发、CPU 上限 120s/题；`data/wb_shared_r56/summary.json` sha `9de2fe1f...`、`pilot.log` sha `be7d24b8...`）：2,123 段、428 段长≥3、5,418 段对；处理 281/1,007 组、覆盖 1,242 对；预算中断 726 组、后缀截断 11 次。**共同 h 请求 0、计划 0、对拍不一致 0、编译 0 次、A/B 均 0 变更、总降幅 0、纯联合命中 0**；CPU 1,157.42s（全部反推/建表，编译 0），pilot 墙钟 148.23s，全部 `analyze_budget` 终止。逐题序列：0992 242/242、0058 247/247、0774 257/257、0255 256/256、0993 193/193、0865 218/218、0952 200/200、0876 185/185、0610 249/249、0312 232/232、0445 215/215、0450 256/256、0982 253/253、0069 260/260、0331 230/230、0015 205/205（父版/A/B）。
- **结论**：首版在深度≤2 后缀下未出现服务≥2 输出的共享 h（组内 h 交集为空），配方/割/编译无真实候选；R55 表达式增量因无 h 记 0；不将人工自测算作成绩，也不外推为数学最优。状态保持本地 **124,160**，回滚点 124,161（`submissions/local-verified-124161/candidate.csv` sha `bf63064b...`），未提交 Kaggle（无 ref）。下轮按 PLAN 遍历 S 的一步候选 h、两步逆推交 `h op S` 并开放三步后缀，同时优化剩余组覆盖；记录已 push（commit 见 `work/ROUNDS.md` R56）。


## 五十五、R57 Codex 共享值逐个替换首版实现、两题闭包回归与受限试点（2026-12-21 13:18–14:00，尚无新最佳；本地验证最佳保持 124,160，未提交 Kaggle）

- **派活**：issue #1 新评论 `7902402625`（Codex，13:17 CST，要求接 PLAN「逐个替换共享值，搜索完整程序」）与 `7902190799`（R56 二审）；origin/main 新 commit `3ec848d`（PLAN.md 更新）；同步 `git fetch origin` 正常，本地与 origin/main 一致、工作区干净，未动他人文件。父版 `submissions/local-verified-124160/candidate.csv` sha `df3d8698...` 未变，未生成新候选，未提交 Kaggle（Kaggle 已确认仍 124,199）。
- **实现**：新增 `solvers/workbuddy/path_reconnect.py`（sha256 `397aa42a9564d7ae66648897c7fce36b6253e99a1bc03f55211458c67282193f`，未 push 前的本地文件；入口 `inspect/selftest/regress/probe`）。内容：H(P) 共享值统计、d(P,Q)、同题 donor 过滤（L≤len(Q)≤L+2、d≥2、按值集去重保留首份，两次试验分别按最短与 d 最大选 Q，同分/次选规则）、0992/0993 无重复造值 0、无更短入库行；W=当前程序值集起步，banned={h}+历史禁用，closure 从 S 在 W\banned 上做合法四则不动点（含相同操作数、严格正减、整除、≤limit，记录首达算式）；沿 Q 逆推就绪指令（按 Q 序号取拓扑最前，可走 1/2 步或走到目标恢复），单新值/双新值 F1 反查及缺失 x 再逆推一层；beam 宽度 12、|W|≤L+16、至少保留 1 个沿 Q 状态与至多 2 个端点外新值名额，其余按恢复目标/恢复旧值/新增数排序，同 W 合并；T⊆K 后按 old>Q、Q>old、arith 三种优先回溯目标祖先，逐删非目标中间值后重求闭包，`splice.schedule` 快排、失败 `tail_join.repack` 12/64、`frontier.replay` 验证；最多 4 次替换、按 d 分桶保留过渡解、排除走回 P0/Q。首版预算护栏（如实记）：F1 候选上限 60000、单状态逆推评估上限 18、深层缺失 x 尝试上限 80、删值尝试上限 24/0.25s（均记 truncated 计数）、trace > L+2 直接放弃该组。
- **人工回归（selftest 通过，`data/wb_path_r57/selftest.log`）**：初值 2/3/5/6、上限 100、目标 54/98；PLAN 四程序实回放长度 P=6、Q=6、过渡=7、新解=5。禁用 49 后初始闭包 K={2,3,5,6,23,25,46}；F1 含 9（两端点均无）；加 9 恢复 54（98 仍缺）；沿 Q 加 10 后加 100 恢复 98；三目标全通后重建得 2 份 5 步合法程序（均用 9、无 49），另保留 7 步过渡备份。反例：非整除、减法非正、越界被拒；banned 49 不可重入；循环图排程 None；超时 deadline 返回空且不崩溃。
- **真实结论回归（`regress`，`data/wb_path_r57_regress.json` sha `1f276b4db18f4a988007cebd9d9d618818c0fff2f58155f584681965f505796f`）**：0992 L=242、V=242、H=103、dup 0、合格 donor 2 个（q1 idx2/243/d10 与 PLAN 表一致，q2 idx3/244/d11）；h=第28步值 5045160210（H 内、2 条使用、Q 不含），初始 |K|=241、缺 2 目标，按目标序沿 Q 实加入 Q 步号 **[63,61,127,168,169,186,201,204]**，最终 |K|=254，逐步操作数均在 K、结果确实新、h 始终不在 K。0993 L=193、V=193、H=87、dup 0、合格 donor 3 个（q1 idx0/194/d8 与 PLAN 表一致，q2 idx2/195/d65）；h=第124步值 668531（3 条使用、Q 不含），初始 |K|=179、缺 3 目标，步号 **[82,104,164,165,162,163,167,170,171,189,191,144,168,169]**，最终 |K|=208，checks 全 true。两题序列与 PLAN 表完全一致。
- **受限试点（width=12、slack=16、max_y=4、seed=5701、budget=30 CPU s，q1；证据 `data/wb_path_r57/probe_0992.json` sha `a9a04a5da2a031fae54d8071d0c0d0bdd8b50068664409edfe7e3748af4e52c3`、`probe_0993.json` sha `badf6f3ce94de232a1695b036889d962efe90b60d7ac370409c6862f4800bed1`）**：
  - **0992**：CPU 25.78s / wall 25.92s（beam 自然耗尽，truncated_budget=0）；首次扩展 0.016s、首次恢复目标 3.03s CPU；68 次状态扩展、262 子状态、138 个成功状态、24 次排程失败、94 次逆推评估、232 次 Q 推进、truncated_prune 4622。**首份完整程序：无**；成功图均为 244 节点（原 242+2），`splice.schedule`、`repack12`、`repack64` 均排不进 48 寄存器（单独复测 repack12/64 皆 None），删值受限于 24 次/0.25s 预算只找到极少可删节点（未截断的早前测试仅删 1 个仍 243 节点）。算术闭包可全通但受限搜索未产出合法完整程序；验收 ≤241 未达。
  - **0993**：CPU 30.016s / wall 30.267s（截断 budget 3）；首次扩展 0.016s、首次恢复目标 4.05s、**首份异于两端点的完整回放程序 4.75s CPU**；56 次状态扩展、960 子状态、790 个成功状态、0 排程失败、807 次逆推评估、254 次 Q 推进、children_capped 93、truncated_prune 1692。最佳长度 **195**（父版 193，+2），peak 44、new_used 3（端点外实际使用值）、相对 P0 的 d=1；12 份合法 195 步程序均经 repack12 回放，全部相同值集规模；未出现 <193 行，验收 ≤192 未达。
- **瓶颈定位**：0992 在算术层可恢复全部目标（闭包回归通过），但受限 beam 只到 244 节点图，48 槽排程/重排全失败，属排程瓶颈；0993 生成-删值-排程链路正常（首个完整程序 4.75s、repack12 可排），但完整解 195 长于 193，属搜索/优先级瓶颈（790 个成功状态大量 trace>L+2 被快速跳过，30s 内未触达更短图）。按 PLAN 未同时满足两题变短线，故**未启动固定 16 题 A/B/C 三组等算力对照**（需先按实测瓶颈各修一次：0992 减少注册器压力/更优排程顺序或允许删值更多；0993 优先较小图成功状态、减少重复完成开销），下一轮继续。
- **状态**：本地验证最佳保持 **124,160**（sha `df3d8698...`），回滚点 124,161（`bf63064b...`）；未提交 Kaggle（无 ref）；未新增候选、未触及 16 题对照与旧线（shared_cost 三处回归修正留待后续）。仅本地验证，不刷旧文档。


## 五十六、R58 Codex R57 多分支修复收尾、正式 16 题 A/B/C 对照（0 胜）与 Day1 部分审计（2026-12-21 14:28–15:05，零收益；本地验证最佳保持 124,160，未提交 Kaggle）

- **派活与同步**：`git fetch origin` 正常，origin/main `d7d6730`，工作区干净；issue #1 open standing；R57 后新评论：`7902812430`（Bibi 转元宝建议：helper 删除+2→1 合并代价估计、recipe graph 重组）、`7902873278`（分模块回报：验证器/后优化器/构造器/重组/分析器）、`7902947741`（提高方案：公开前沿版本考古 + Day1 四审计定上限）、`7903209180`（排队：1 先收尾 Codex R57 多分支修复（真实 A/B 触发，16 题对照）2 Day1 四审计 3 版本考古合并 4 helper 合并/recipe graph 审计后小试点）。按排队顺序执行第 1 项 + 第 2 项一部分。只本地 CPU，未提交 Kaggle（本地最佳 `submissions/local-verified-124160/candidate.csv` sha `df3d8698...`，Kaggle 已确认 124,199）。
- **代码修复（`solvers/workbuddy/path_reconnect.py` sha256 `06fe39870939fc5cbc7b2a55bc13d32e337391e01d0f9384c3448d1acd7c1f9f`）**：
  - 修复 `complete_and_schedule` 早退缺陷：R57 为降耗时在 old>Q 轨迹 >L+2 时直接 `return results`，导致不再尝试 Q>old / arith 两种优先；改为 `continue`。0992 的 10 个 h 与 0993 的 8 个 h 扫描中，arith 确能给出不同图（0993 h=4578592 arith 195 vs Q>old 194）。
  - 成功状态完成节流：同一轮 beam 新成功状态按 |W| 排序后最多完成 8 个（其余计 `truncated_completion`），避免 0993 式 790 个成功状态把 20–30s 全耗在重复 prune/排程；0993 20s 内已能找到 194 步过渡解（R57 为 195），仍无 <193。
  - 新增 `restrict` 开关（B 组）：closure 产物与 F1/inv1/inv2/深层逆推的新值全部限制在 endpoints=P0∪Q 内；C 组保持可发明中间值。新增 `solvers/workbuddy/path_bench.py` sha256 `6a50534e999651fe107ed235ac43db5987f692144aab32b52fb1a3c17077135f`：正式 16 题 A/B/C 对照驱动（A 组调 `gc.exe --threads 1 --repair 0` 从 P0 与 Q 各 10s；B/C 各 20 CPU s；每题 2 seed 5701/5702；8 并发上限；建表/排程/回放计入 deadline）。
  - 自测与回归：`selftest` 全过（6/6/7/5、禁 49→K、+9→54、+10→100→98、重建 2 份 5 步程序）；`regress` 与 PLAN 完全一致（0992 seq_pc [63,61,127,168,169,186,201,204] K=254；0993 seq_pc [82,104,164,165,162,163,167,170,171,189,191,144,168,169] K=208，sha `1f276b4d...` 不变）。
- **0992 排程瓶颈诊断（实测）**：对 q1/q2 donor 的 10+11 个候选 h 用贪心沿 Q 恢复（最快路径）测完整图：trace 节点数最小 242（=L），其余 243–249；所有 242/243 节点图 `splice.schedule`/`repack12/64` 全失败。用位掩码 beam（300 宽，按峰值活跃值最小化）估算最小寄存器峰值：h=2965…/5045… 等 242–243 节点图仍需 **53–58 个活跃值** > 48 寄存器，说明不是单纯重排启发式失败，而是 trace 最小 DAG 本身宽度超限（原 242 步程序每值唯一、dup=0；替换后依赖边变化抬高宽度）。另试「逐出+重算」调度原型：保护初值与递归在途操作数后，0992 仍因逐出引发重构雪崩（>80 额外步触顶），不采用。结论：单 h 路径重连在 0992 上需更强 peg/recompute 策略或局部补丁式改写，本轮未产出合法完整程序。
- **正式 16 题 A/B/C 等算力对照**（`data/wb_path_r58/bench/summary.json` sha `2b45bca477a43d9c53039d4fe74bc5aaa4785ce8e152775fc46bf3ecd034b541`、`results.jsonl` sha `502c030def39e01154b69214a753c9de892eacebac316364f63c03d81e7ab28`、`bench.log` sha `555d4e6ecc94699523efd2a923b416cc4e26764dcccac7962a1dcaa811a617ea`；96 任务、wall 318s）：
  - 16 题（4 层各 4 题：0992/0117/0204/0580、0993/0090/0468/0373、0776/0133/0108/0663、0028/0769/0375/0098），L 合计 2,816。
  - **A 组（gc 全目标，P0/Q 各 10s）**：32 次运行全部完成，0 次产出更短或等长新程序（32×wall≈20s，合计 wall 836.6s；Windows 下 os.times 子进程 CPU 读 0，按单线程引擎 wall 记作约 836.6s，含每进程约 6s 启动开销）。
  - **B 组（限 P0∪Q 值域）**：CPU 合计 643.2s；32 次中 16 次产出合法完整程序（8 题：0117/0204/0580/0373/0133/0663/0028/0769），最短均为 L+1 或 L+2；排程失败 38 次；**0 题严格更短**。
  - **C 组（允许新值）**：CPU 合计 643.1s；32 次中 24 次产出合法完整程序（12 题，新增 0993/0090/0468/0108），最短 L+1 或 L+2（0993 =194 =L+1，优于 R57 的 195）；排程失败 98 次，成功完成节流 `truncated_completion` 大量触发；**0 题严格更短**。
  - **胜负与净省**：A/B/C 与父版逐题均不低于 L；总降幅 **0**；B vs A、C vs A、C vs B 均 **0 胜 0 负净省 0**。有效 CPU 约 2,122.9s（B+C 1,286.3s + A≈836.6s wall），比 1,920s 计划超约 203s（引擎进程启动与计时口径差异，如实记）。按 PLAN 扩批门槛（B 或 C 单独胜 A ≥2 题且净省 ≥3）未达，不扩到另 64 题。
- **Day1 审计（部分，排队第 2 项）**：
  - **同值重复造总步数**：对当前 124,160 全部 1,000 题逐步重放计数，重复产出值步数 **0**（dup 分布 {0:1000}，全部程序每步结果均互异）→该方向上限 0（<10，按 Bibi 规则不开试点）。
  - **虚拟最佳差值（本地公开池）**：对 `data/wb_r54/pool.json` 30,088 条程序逐题取最短并与当前最佳比较，无更短行，delta **0**（池外新版本未入审计，版本考古待排队第 3 项）。
  - **hint gap 兑现**：`data/watch/hints_all.csv` 129 题有提示；当前仍有 100 题短于提示，剩余 gap 合计 **160**（top：0993 6、0508/0257/0117 5、0580/0494/0204 4）；29 题已达成或超越（R54 基线 hints_all 为 102 题/162，已兑现 2 步）。
  - **30 长题拼接命中率**：定义/脚本尚未建立，本轮未测，留待下轮与版本考古一起补。
- **五模块分模块回报（Bibi 7902873278 格式）**：
  1. 验证器：本轮无改动；`selftest`+`regress` 保持通过，B/C 全部产出程序经 `frontier.replay` 验证；总分变化 0。
  2. 后优化器：无改动；卡点在 48 寄存器排程（0992 图活跃宽 53–58）。
  3. 构造器（`path_reconnect`）：修复早退与完成节流、加 `restrict`；总分变化 0（0993 过渡解 195→194，仍非更短）；卡点：0992 图宽度超 48、C 组 20s 内只到 L+1/L+2。
  4. 重组：无改动；16 题 A/B/C 实测 0 胜。
  5. 分析器：新增 Day1 审计脚本（重复值 0、本地池虚拟最佳差 0、hint gap 160/100 题）；卡点：30 长题拼接与外部多版本考古未跑。
- **状态**：本地验证最佳保持 **124,160**（sha `df3d8698...`），回滚点 124,161（`bf63064b...`）；未提交 Kaggle（无 ref），未生成候选。下一轮按队列：补 Day1 剩余审计（30 长题拼接）+ 公开前沿版本考古合并（Borui/Sefa 等多版本逐题取最小），再视审计上限决定 helper 合并/recipe graph 试点；0992 需要局部补丁式替换或带重算的 pebbling 调度。


## 五十七、R59 公开前沿版本考古合并：本地验证 124,160→124,156（−4；2026-12-21 15:19–15:35，未提交 Kaggle；吸收 4 题单题更短 + Day1 剩余审计：历史 1,945 份 CSV 0 更短、30 长题拼接命中率 0/30）

- 口径：宝砸「只本地跑、不提交 Kaggle」；收益轮写入 work 文档并 push 供 Muse 监督。起点本地验证 124,160（`submissions/local-verified-124160/candidate.csv`，sha `df3d8698acd711017ba1ef4e18688db122f666a222ff62294f56bfcaf26d79da`），Kaggle 已确认最佳仍 124,199；下一目标 124,094。`git fetch origin` 正常，origin/main `47eccc0`（R58）与本地一致、工作区干净、未动他人文件；issue #1 open standing，无新评论（最新仍 R58 简报 `7904159953`）。按 Bibi `7903209180` 排队顺序，本轮做第 3 项「版本考古合并」并补第 2 项剩余审计。
- **公开前沿全量拉取 `data/wb_r59/`**（`data/wb_r59/pull_round59.py`，系统 Python313；窗口 2026-12-20 23:15 UTC 之后，列表 `data/wb_r59/kernels.txt` / `datasets.txt`）：86 个 kernel（boruikang live-intel-124-165、ozertuu open-frontier-124-165、sefacicek46 hyperwalk-pollard-rho-124-165、goodpjw2008 gap-guided-gpu-rebuild-124-165、leoprovorov cut-regrow-value-set-search / engine-race-triwalk-vs-value-set-lns、viktorbarbarich 3blue1brown / 100k、ghazaros verified-merge / error-chunk-merge、dennis6886 public-merge、cosmorin 多个 124-165 lab、sharad9369 多个 v226 fork、katsudonchan 124-156 lab 等）+ 13 个 dataset（ishankarnick frontier-programs、boruikang leaderboard-and-baseline-intel、ghazaros kg-state / program-pool、goodpjw2008 dag-lns-programs、ozertuu sota-portfolio-programs、sefacicek46 hyperwalk-programs-127988、leoprovorov ice-and-fire-programs、viktorbarbarich best-programs-explained / value-graph-lns-programs、mfurkanyumsak lengths-124138、georgymamarin two-program-lineages、tuncaymamedov lengths）。下载结果：84/86 kernel 目录有非 partial 文件（2 个空：`akashkushwaha1092/notebookeafa2323c8`、`ghazarosbarseghyan91/santa-2026-verified-merge`），13/13 dataset zip 校验 OK 并解压；目录内 96 份 ≥1KB CSV、52 份合法 `id,program` CSV 逐题回放 124,160。
- **版本考古扫描（`data/wb_day1_r59/scan_archaeology.py`）**：对 data/ 下全部历史下载 CSV（跳过本次 wb_r59）3,647 个 ≥50KB 文件、其中 1,945 份合法 `id,program` 全量逐行估长、候选才回放，对照 124,160 **0 更短**（`data/wb_day1_r59/archaeology.json` sha `252a23f1280d01eb0ad1ddaaac7bdbc44629762edee38a57eb73df99e35a39b7`，7.11s）——本机留存的旧版公开输出中未被现行最佳吸收的单题更短为 0。
- **新前沿收益（4 题 −4）**：`data/wb_r59/wins.json` 记录 4 个唯一更短行，均来自 `ghazarosbarseghyan91/santa-2026-kg-state` 的 `extracted/best.csv`（同程序另见 program-pool best.csv、goodpjw2008 dag-lns our_programs.csv / public_frontier.csv 及多份 124-165 submission.csv）：`scored_0040` 160→159、`scored_0384` 132→131、`scored_0408` 143→142、`scored_0973` 96→95，合计 **−4**；patch `data/wb_r59/patch.csv` n=4 length=527 sha `37cbdc4d7321508f6edd1cdb1ede649d8dbc9497fc6509c939281011a835bce6`。
- **双校验**：`frontier.py submissions/local-verified-124160/candidate.csv --patch data/wb_r59/patch.csv --out submissions/local-verified-124156` → `4W/0L incremental_saved=4 merged=124156 saved=4 changed=4`，verified n=1000 cv=124156 sha256 `0f91271f45932127cf23ebadf7921f9eca171a0bacadc60e79d72e9ad141f692`；二次 `frontier.py submissions/local-verified-124156/candidate.csv` → `merged=124156 saved=0 changed=0` 同哈希；独立 `verify.py verify --submission D:/space/codex/submissions/local-verified-124156/candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124156、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。总分与公开 124,156 lab（katsudonchan 124-156）一致。
- **三表刷新（`data/refresh_tables_wb124156.py` → `data/regwall_wb124156.json` sha `54f98dad...`）**：按 124,156 全 1000 题重算 peak_live：max=48，**234 题 peak=48（原 236）/ 329 题 ≥44（原 331）**，与 124,160 快照 mismatch 3；变化 4 题峰值：0040 48→36、0384 35→35（仅长度）、0408 48→35、0973 31→28。路由统计：窗口合成/精确打包（peak=48）234 题、光滑数/Pollard-Rho 111 题、gc/triwalk 长预算+窗口改写 655 题；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 头部已刷新至 124,156。
- **Day1 审计（补齐第 2 项）**：① 30 长题拼接命中率：按当前长度取最长 30 题（0183 265、0218 262、0051/0069 260、0729 259…，长度和 7,561），用 `splice.py` 以 124,160 为父版、`data/wb_r54/pool.json` 30,088 条公开程序为供体，统计 1–2 目标窗口替换（`data/wb_day1_r59/splice30.json` sha `a83e5b1b...`）：30 题均有池内供体，共 **862 个合法供体**、0 个更短掩码、0 个更短合法程序，**命中率 0/30**（0.91s），8 个算法/求解器待测面不扩。② 历史多版本考古 0 更短（见上），与池内虚拟最佳差 0 一致；③ 前轮已测重复造值 0、hint gap 160（100 题仍短于提示）；四项上限均 <10，按 Bibi 规则暂不启动 helper 合并/recipe graph 试点（0992 需局部补丁式替换或带重算 pebbling 调度）。
- **五模块分模块回报（Bibi `7902873278` 格式）**：
  1. 验证器：无改动；新候选经 `frontier.replay` + 独立 `verify.py` 双验（valid=true、1000 行、0 失败）；总分 −4。
  2. 后优化器：无改动；卡点仍是 48 寄存器排程（0992）。
  3. 构造器：无改动；本轮未跑新 solver，0992/0993 待后续。
  4. 重组：公开前沿版本考古合并 **4 题 −4**（0040/0384/0408/0973）；历史 1,945 份 CSV 0 更短、30 长题拼接 0/30。
  5. 分析器：新增版本考古与 30 长题拼接审计脚本/JSON，三表刷新至 124,156。
- **状态与下一步**：新本地验证最佳 **124,156**（`submissions/local-verified-124156/candidate.csv` sha `0f91271f...`），回滚点 124,160（`df3d8698...`）；按口径未提交 Kaggle（无 ref，Kaggle 已确认仍 124,199），未创建 `submissions/submitted-*` 备份。下轮：继续约 10 分钟级公开前沿扫描（公开整份已到 124,156/124,165，单题可能仍有更短）+ 本轮新公开程序并入 pool 扩 joint2/拼接；按队列视审计结果再定 helper/recipe 小试点。


## 五十八、R61–R62 公开前沿轮询 + 存量版本考古：本地验证 124,156→124,154→124,146（−10；R61 并行会话 2026-12-21 17:20–17:31 + R62 本轮 2026-12-22 00:19–00:55，未提交 Kaggle）

- **派活与口径**：issue #1 open standing；新评论 `7918542884`（Bibi 继续派活：版本考古深挖存量+前沿轮询主力，helper/recipe 小试点排后，长预算按 gap 重分配，分模块回报，0 胜停线换方法；只本地跑不提交，目标降 80–100 稳进银牌）与 `7918580641`（提交规则更新：本地跑到 200 名分数线 123,967 时才提交 Kaggle，此前只本地跑）。当前本地验证最佳 **124,146**，距 123,967 还差 179，按规则未提交 Kaggle（Kaggle 已确认最佳仍 124,199）。`git fetch origin` 正常，origin/main `b30a402`（Bibi MODULES.md）已 `--ff-only` 快进；本机留有并行会话未提交的三表改动（对应 124,154），本轮保留并纳入 124,146 刷新，未覆盖他人其他文件。
- **R61（同机并行会话，已核实数据）**：`data/wb_r61/` 拉取窗口 2026-12-21 08:20 UTC 后 17 个 kernel + 7 个 dataset；对照 124,156 得 2 题更短（均来自 `alexchilton/santa-2026-rudolph-programs/rudolph_programs.csv`）：`scored_0274` 129→128、`scored_0408` 142→141（合计 −2）；patch `data/wb_r61/patch.csv` sha `bdd4da58b08f93ae1d3e19302dcb8802079f2bd0c43b0e3cf4dd536017fb2aef`，合并候选 `submissions/local-verified-124154/candidate.csv` sha `c9ad75e838761148ff8b32c36b81441865b26e1098a388bf29867b802cb52cf6`。随后池 `data/wb_r61/pool.json` 110.6MB（sha `82563513...`）对最长 25 题做 joint 搜索（4 窗×12s×extra120×f6×seed6101，24 并行，357.5s），25 题全部 `Improved 0`（`joint.log` sha `bb99bfff...`）。
- **R62 公开前沿轮询**：`data/wb_r62/`（`list_r62.py` + `pull_r62.py`，系统 Python313；窗口 2026-12-21 08:20 UTC 后）53 个 kernel + 17 个 dataset，下载 70/70 OK；目录内 108 份 ≥1KB CSV、63 份含 `id,program` 表头。逐题回放 124,154 得 **7 题唯一更短**（全部来自 `alexchilton/santa-2026-rudolph-programs/rudolph_programs.csv`，多份新公开 `submission.csv` 同程序）：`scored_0040` 159→158、`scored_0415` 141→140、`scored_0468` 143→142、`scored_0483` 157→156、`scored_0608` 136→135、`scored_0708` 136→134（−2）、`scored_0839` 159→158，合计 **−8**；patch `data/wb_r62/patch.csv` n=7 length=1023 sha `73441021bed7ac337ad14a5f0bc10a11bb850c91c3c9ffc310f4758c6abe614a`，`wins.json` sha `eab47fb3954bb68327e3b4eae053b051656d48753631f98ff03b23d260b73f60`。
- **双校验**：`frontier.py submissions/local-verified-124154/candidate.csv --patch data/wb_r62/patch.csv --out submissions/local-verified-124146` → `7W/0L incremental_saved=8 merged=124146 saved=8 changed=7`，verified n=1000 cv=124146 sha256 `ec3473f297ba643f9662fa4f9691e6e7537b02e9b7aae9c376957ae014e11586`；二次 `frontier.py submissions/local-verified-124146/candidate.csv` → `saved=0 changed=0` 同哈希；独立 `verify.py verify --submission D:/space/codex/submissions/local-verified-124146/candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124146、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。
- **版本考古深挖存量**：`scan_r62.py` 走遍 `data/` 下 4,851 份 ≥1KB CSV，其中 2,162 份为合法 `id,program` 表头，逐行估长+回放（9.49s），对照 124,154 仅命中上述 7 题（且来自本轮 wb_r62）：存量历史下载中没有额外更短程序（`data/wb_r62_arch/wins.json` sha `30783e330c891588d9f25599caa4f566637486a58424d4ab8937927dad52bcaa`）。
- **长预算按 gap 重分配**：取 `tier1 features hint_gap` 最高的 16 题（0993 gap6；0117/0508/0257 gap5；0580/0494/0204 gap4；0840/0400/0594/0725/0448/0876/0090/0442 gap3；0729 gap2），`search_round.py`（gc 引擎，base 124146，150s/题，16 线程，seed 6201）→ 16 jobs、14 份回放程序、`0W/11L incremental_saved=0 merged=124146 saved=0 changed=0`（`gap_long.log` sha `28af037d...`，`replayed.csv` sha `9f6eb1b4...`）。
- **三表刷新**：`data/refresh_tables_wb124146.py` → `data/regwall_wb124146.json` sha `6a6656b63e5a2354f196793059fc6edf8408cab709204a46851680b73954ec54`，max peak_live=48、**234 题 peak=48**、**326 题 ≥44**（124,154 时 328）、mismatch 7；7 题峰值变化 0040 36→43、0415 45→37、0468 36→37、0483 46→38、0608 38→35、0708 45→43、0839 42→44；路由 234/111/655；`PER_PUZZLE_ROUTING.md`、`TIER1_RECORDS.md`、`PER_PUZZLE_LEDGER.md` 头部已刷新至 124,146。
- **五模块分模块回报**：
  1. 验证器：无代码改动；新候选经 `frontier.replay` + 独立 `verify.py` 双验（valid=true、1000 行、0 失败）；总分 −8。
  2. 后优化器：无改动；寄存器墙仍 234 题，0992 等排程卡点未动。
  3. 构造器：无代码改动；长预算 gc 在 top-16 gap 题 150s/题 0 胜（0W/11L）。
  4. 重组：公开前沿轮询 + 版本考古合并 **7 题 −8**（0040/0415/0468/0483/0608/0708/0839，均 alexchilton rudolph_programs）；存量 2,162 份合法 CSV 无额外更短。
  5. 分析器：新增全量存量扫描与 gap 重分配对照，刷新三表至 124,146。
- **状态与下一步**：本地验证最佳 **124,146**（`submissions/local-verified-124146/candidate.csv` sha `ec3473f2...`），回滚点 124,154（`c9ad75e8...`，再上 124,156 `0f91271f...`）；未到 123,967 触发线，未提交 Kaggle（无 ref），未创建 `submissions/submitted-*` 备份。下轮继续前沿轮询主力 + 存量深挖（新池/多版本逐题最小），长预算按 gap 优先；helper/recipe 仍排后；若连续 0 胜换方法。

## 五十九、R63 按 MODULES 重算四源提示分组 + ②④板块首题试点：分析器 170 题/273 步、63 题名单不变，0993 整题重组 CP-SAT 证明 A/B 均 ≤192 无解（2026-12-22 01:19–02:05，零收益；本地验证最佳保持 124,146，未提交 Kaggle）

- **派活与口径**：issue #1 open standing（standing:true），最新评论仍为本机 R62 的 `7919168305`，无新派活；按 Codex `7919015791` 与 PLAN.md（`cbb1e9c`，MODULES 分五板块）执行：先冻结父版、重算四份提示合并列与分组，再按顺序试②后优化 8 题→④整题重组 8 题→③逆序构造 4 题。只本地跑，未提交 Kaggle（本地验证最佳保持 **124,146**，sha `ec3473f2...`；Kaggle 已确认 124,199；距 200 名线 123,967 差 179）。
- **分析器（④表合并列/分组）**：`data/analyze_hints_wb124146.py` 对四份提示（哈希 `2eb005e6259c`/`9ded99084231`/`ca9186a39eb3`/`7687c0dc4e49`）以 124,146 逐题重算：hints_all 98/158、liuzewen123 单独 113/156→增量 78/108、mfurkanyumsak 单独 16/23→增量 5/7、tuncaymamedov 0/0；**合并后 170 题有正差额、总差额 273 步**（差1 107 题、差2 38 题、差≥3 25 题；较 PLAN 写作时点 124,154 的 172/276 少 2 题 3 步，7 道 R61/R62 新短题吸收，0468 仍余 2）。输出 `data/hints_merged_wb124146.json` sha `ea4431b8...`。`data/lowpeak_wb124146.py` 扫 `wb_r61/pool.json` 32,280 程序，63 题中峰 48 且有等长无重复造值低峰值解 **36 题**、父版峰<48 **16 题**、峰 48 无解 **11 题**，与 PLAN 一致；48 题低峰解与父版同取值集，3 题（0494/0536/0826）取值集不同（`data/lowpeak_r63.json` sha `ff39776a...`）。差额≥2 的 63 题名单与 PLAN 完全一致（合计 166 步；父版合计 12,516 步）。`work/TIER1_RECORDS.md` 1000 行加 `merged_hint_gap` 列，新增 `work/ANALYZER_R63.md`（逐题四源合并提示表 170 题+分组）。
- **④ 整题重组首题 0993（A/B 对照，0 胜且有限图内证明无解）**：新实现 `solvers/workbuddy/full_recombine.py`（sha `6ed4d82f...`，系统 Python313 + ortools 9.15）：按 PLAN 以整数计算值为节点、每步算式为超边（加乘对调归一），合并父版与 wb_r61 池中长度 L..L+2、合法且无重复造值的存档（0993：L=193，共 10 份合格替代/含父版，7 个取值集、8 个算式图，与 PLAN 一致）；CP-SAT 变量 x[v]/z[e]，非初值恰选一条生产算式、选中算式输入必选且拓扑序严格更早（p[v]≥p[a]+1 仅选中生效），全题无冻结祖先，约束 Σx≤L−1 最小化。回归先过：人工 2/3/5→目标 8/10 上限 20 两组解合成 **2 步**（调度程序 `[+ 1 2 0][+ 2 2 0]` 回放通过）；循环假解（5=7−2、7=5+2）**INFEASIBLE**；`data/wb_r63_regress.json` sha `3554c37c...`。0993 实跑（30s/组、单线程、seed 6201；功效极快）：**A（父版+给父版带来最多新算式的一份替代，2 程序/2 图/376 边）→ INFEASIBLE 0.077s；B（父版+全部 9 份替代，10 程序/8 图/458 边）→ INFEASIBLE 0.149s**；CPU 0.062/0.172s，均无求解超时、无排程失败。另把上界放宽到 L（193）复测同一 B 模型得 `OPTIMAL 193`，确认模型可回放父版且 192 步内确实不可达（`data/wb_r63/scored_0993_recombine.json` sha `661e33e1...`）。按 PLAN「两组都零胜就停该方法」，本板块首题后停，不扩余题；0 胜非求解超时，结论限于本轮 10 份合并算式图。
- **② 后优化器 / ③ 逆序构造 / 验证器**：未改、未测（本轮先完成分析器与重组首题；下轮按顺序做② 0117 对照与③ 0992 回归）。
- **记录与状态**：新增 `solvers/workbuddy/full_recombine.py`、`work/ANALYZER_R63.md`，更新 `work/TIER1_RECORDS.md`（仅加合并列，路由不变：234 峰 48/326 ≥44 保持）；未提交 Kaggle、未改候选与回滚点（回滚仍 124,154 `c9ad75e8...`）。下轮按 PLAN 顺序：② 后优化器首题 0117（等价替换后再 2→1 合并 A/B，20s×8 题上限），③ 逆序构造 0992 强制倒放回归，新公开版本在批次间单独合并。

## 六十、R64 按 PLAN 板块②后优化器与板块③逆序构造首版试点：0117 等价换值+2→1 A/B 8 题 0 胜，0992 强制倒放回归通过、4 题 A/B 0 胜（2026-12-22 02:19–03:10，零收益；本地验证最佳保持 124,146，未提交 Kaggle）

- **派活与口径**：`git fetch origin` 正常，origin/main `dcd26f3`（R63）与本地一致，工作区干净；issue #1 open standing，最新评论仍 `7920636264`（本机 R63 回报），无新派活。按 Codex `7919015791` 与 PLAN.md（`cbb1e9c`，MODULES 五板块）顺序：R63 已完成⑤分析器与④整题重组首题 0993（A/B INFEASIBLE，已停该方向），本轮 ② 后优化器首题 0117 起 8 题 A/B，再做 ③ 构造器 0992 强制倒放回归与 4 题 A/B。只本地 CPU，未提交 Kaggle（本地验证最佳保持 **124,146**，`submissions/local-verified-124146/candidate.csv` sha `ec3473f2...`；回滚 124,154 `c9ad75e8...`；Kaggle 已确认 124,199；距 200 名线 123,967 差 179）。
- **② 后优化器（新增 `solvers/workbuddy/post_opt.py`，sha `00f2ea5a...`）**：A 复用 `rewrite.py` 的 `audit`（单删、两个旧中间值换一个新值）；B 在相同搜索上额外允许一次等价换值 u→h（`rescued(minimum=1)` 初筛后在实际集合上重算闭包，按取值集去重，每题最多留 32 个中间状态，禁止立即换回 u），再在 h 的新使用者、u 原上下游与共享输入邻域内重建第二次 2→1 候选，按「两条旧链同失最后使用者」优先；候选图分别按 P、Q 顺序 `splice.schedule`，失败再 `tail_join.repack`，完整程序回放为准。Q 选择按 PLAN 规则（先同算式、再同取值集、后其他等长低峰存档，同档取峰最低/下标最小）：0117 idx0 峰40、0257 idx24 峰46、0508 idx0 峰40、0204 idx0 峰45、0494 idx25 峰46、0580 idx0 峰42、0442 idx27 峰38（均 same_recipes）；0400 idx26 峰45（same_valueset；0257 另有 idx25 峰40 但属同取值集二档，按规则取同算式档 idx24）。
- **② A/B 结果（8 题：0117 0257 0508 0204 0494 0580 0400 0442；父版合计 1,490 步；20 CPU s/组/题、seed 6201、8 并行）**：**A 0 胜、B 0 胜、8 平，总降幅 0**（A_sum=B_sum=1,490）。A 实际 CPU 0.58s（audit 穷尽，8 题各 0.047–0.125s）；直接 2→1 候选测试合计仅 1 次（0400），可行 0。B 实际 CPU 合计 38.19s（3.20–6.20s/题），无题触发 20s 截止（truncated 全 false）；等价位 352、去重状态 352、闭包可达 352、保留 246（另 106 个超每题 32 上限按排序截断）、逐状态评估 246；V1 所需图长度均 =L（`arith_not_shorter`，无已更短中间态）；第二次 2→1 候选总 31（近邻 12，非近邻按 PLAN 邻域限制跳过 19），去重后评估 11（1 重复），**11 个全部算术闭包不可达**（`arith_fail`，rescued 近似放宽所致），无合法短图/短程序；禁止换回 u 跳过 246 次。wall 7.19s；A+B CPU 38.77s（远低于 320s 上限，因 A 穷尽极快、B 每状态搜索耗尽）。按 PLAN「两组都零胜就停该方法」，② 停，不扩余 28 题。
- **③ 构造器（新增 `solvers/workbuddy/reverse_construct.py`，sha `2275a7be...`）**：状态 (U,F,D)，按 PLAN 逆序规则（Y∈(U∪F)−S、y=a op b 且 a/b∉D∪{y}、|F∪{y}|≤48、|F'|≤48、|D'|+|(F'∪U')−S|≤bound），完成时按逆序推导分配 48 寄存器并回放；A 取父版+wb_r61 池合法程序的真实算式；B 另按所选 y 与 a∈活跃/初值/待完成目标反解 b（加、乘、减、除双向及同操作数，正向验算正整数/范围/整除），允许池外新值。按 PLAN：层最多 128 状态，含池外新值分支预留 32 名额，去重键含 U、F、D；父版合法后缀多个切点作起点（已用后缀步数照计）并保留空后缀搜索。首版启发式上限（如实记）：每状态子节点上限 96、B 每题状态试 y 上限 10 / a 上限 12（大量 `y_capped`/`children_capped`，属初版截断，非数学最优证明）。
- **③ 回归（scored_0992，L=242）**：`data/construct_regress_r64.json` sha `7af23bd0...`：**243 切点全检查**（bad=null，max|F∪{y}|=48、max|F'|=48，lb≤L 243/243；lb≤L−1 共 222 个可作搜索种子，lb>L−1 21 个），完整后缀状态 U=∅ 且 F⊆S；逆序分配重建 **242 步**、`frontier.replay` 通过、值与父版序列一致；`regression_pass=true`（0.0s 级）。
- **③ A/B 结果（4 题：0992 0729 0781 0848；L=242/259/227/234，bound=241/258/226/233；60 CPU s/组/题、seed 6201、8 并行）**：**0 胜、0 合法完成状态（complete_states=0、schedule_fail/completions/dev_completions 均 0）、总降幅 0**。A：CPU 合计 131.08s（0992 32.08s 最深223 耗尽于224；0729 41.95s 最深245 耗尽于246；0781 29.67s 最深206 耗尽于207；0848 27.38s 最深222 耗尽于223），均非超时；累计扩展 112,869 状态、生成 15,128,692 转移、子节点截断 7,796,086；容量淘汰 cap1 2,814 / cap2 15,692，下界淘汰 46,563，状态去重 1,667,013，层截断丢弃 5,488,506；接通父版状态 11、接通父版 (U,F) 12。B：CPU 合计 225.27s（0992 58.67s 最深227 耗尽于228；0781 51.97s 最深207 耗尽于208；0848 54.61s 最深221 耗尽于222；**0729 60.02s 截断于层213**），累计扩展 96,678、转移 31,397,884、子节点截断 22,020,873、y 截断 2,895,361、池外分支保留 27,616、下界淘汰 131,744、无算式 y 3,572、层丢弃 8,840,526；接通父版状态 11 /(U,F) 11。wall 61.33s；A+B CPU 356.35s（≤480s 上限；仅 0729 B 超时截断 1 题）。两组均无完成解，按 PLAN 报告最深可达层如上（无「偏离父版又成功完成」切点），并停该方向，不扩余题。
- **五模块回报**：1 验证器：无改动；父版未变，③回归重建程序经 `frontier.replay` 复验，回归通过。2 后优化器：新增 `post_opt.py`；8 题 A/B 均 0 胜/8 平，净省 0；卡点：等价态算术图均等长且第二 2→1 候选闭包全不可达（rescued 近似假阳性），按停线不扩批。3 构造器：新增 `reverse_construct.py`；0992 强制倒放回归通过；4 题 A/B 0 胜、无完成解（A 深层 206–245 耗尽，B 207–228/0729 截断 213）；卡点：每层 128 状态在 96 子节点/10×12 启发截断下未闭合到 U=∅,F⊆S。4 重组（公开合并）：本轮未动（按 PLAN 在批次间做；上次公开最佳 124,146 无新增）；自研重组已按 R63 停在 0993。5 分析器：本轮无重算（父版未变，路由 234/111/655、峰 48 234 题保持）。
- **记录与状态**：数据留存本机 `data/wb_postopt_r64/`（results sha `9a61428a...`、summary sha `caef0890...`）、`data/wb_construct_r64/`（results sha `b718d7bc...`、summary sha `620d475d...`）、`data/construct_regress_r64.json`；无 patch/候选生成。

- **状态**：本地验证最佳保持 **124,146**（`submissions/local-verified-124146/candidate.csv` sha `ec3473f2...`），回滚 124,154 `c9ad75e8...`；未提交 Kaggle（0 次、无 ref、未创建 backups）；下轮按 PLAN：先合并期间新公开版本（逐题严格更短+双校验；若 <124,146 另记并更新），再继续板块②③剩余题（若在启发上限调整前按停线暂不扩），并考虑 ⑤ 重算路由/更新报告；目标仍 123,967 前只本地跑。


## 六十一、R65 公开前沿轮询 + 新形态程序池扫描：本地验证 124,146→124,144（−2；2026-12-22 05:19–06:00，未提交 Kaggle）

- **派活与口径**：`git fetch origin` 正常，origin/main `962db62`（R64）与本地一致，工作区干净；issue #1 open standing，最新评论仍 `7922543184`（本机 R64 回报），无新派活。按 Bibi `7918542884`「版本考古深挖存量+前沿轮询为主力，只本地跑，0 胜停线换方法」继续。当前本地验证最佳 **124,144**，距 200 名线 123,967 还差 177，按规则未提交 Kaggle（Kaggle 已确认最佳仍 124,199，ref 60116938 COMPLETE）。
- **同步与并行目录**：仓库 `data/` 下已有同机并行会话生成的 `wb_r65/`（窗口 08:20 UTC 后 66 kernel + 17 dataset，03:23 扫描 198 文件/154 合法、0 胜）与 `wb_r65b/`（3 kernel + 3 dataset，04:21、0 胜）——保留未动，仅在既有基础上补拉新窗口。
- **公开前沿 `data/wb_r65c/`**（`list` 截止 2026-12-21 20:20 UTC 后：20 kernel + 12 dataset；`pull.py` 系统 Python313，32/32 全部 OK）：新公开整份已达 124,152（ozertuu/goodpjw2008/sefacicek46/viktorbarbarich/omralinovtllama 等）、fhjzwh/boruikang 124,153、aristophanivan slowcool 124,153。56 份 ≥1KB CSV 中 37 份合法 `id,program`，逐题回放父版 124,146 得 **2 题唯一更短**（均来自 `alexchilton/santa-2026-rudolph-programs/rudolph_programs.csv`，多份新公开 submission 同程序）：`scored_0257` 171→170、`scored_0860` 130→129，合计 **−2**；patch `data/wb_r65c/patch.csv` n=2 length=299 sha `b3f736252aeb3915ef580e2a37303c0a6c2e0ac090ddf06c5ab30af4de05a604`。
- **双校验**：`frontier.py submissions/local-verified-124146/candidate.csv --patch data/wb_r65c/patch.csv --out submissions/local-verified-124144` → `2W/0L incremental_saved=2 merged=124144 saved=2 changed=2`，verified n=1000 cv=124144 sha256 `0e42d96cca54c3487582a9096c76e30146d8a524ae955f08bc60f607a52220ca`；二次 `frontier.py submissions/local-verified-124144/candidate.csv` → `saved=0 changed=0` 同哈希；独立 `verify.py verify --submission D:/space/codex/submissions/local-verified-124144/candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124144、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。
- **新形态程序池扫描（0 更短）**：`georgymamarin/santa-2026-two-program-lineages/l9_lineages.json` 232 题 old/night/live 三臂共 **696 程序**逐题回放 → 0 更短；`ghazarosbarseghyan91/santa-2026-program-pool/pool.json` 23,733 程序 → 0 更短（1.24s）；`evgendvorkin` improvements JSON 为 124,155+ 旧候选元数据非程序池。
- **三表刷新**：`data/refresh_tables_wb124144.py` → `data/regwall_wb124144.json`：max peak_live=48、**233 题 peak=48（原 234）**、**326 题 ≥44（持平）**、mismatch 2（即本轮两题）；变化：0257 peak 48→45（长度 171→170）、0860 peak 42→32（130→129）；路由 **233/111/656**；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`（保留 merged_hint_gap 列）、`work/PER_PUZZLE_LEDGER.md` 头部刷新至 124,144。
- **五模块**：1 验证器：无代码改动，新候选 frontier+verify 双验通过，总分 −2。2 后优化器：无改动（R64 已按停线停）。3 构造器：无改动（R64 已按停线停）。4 重组：公开前沿轮询 **2 题 −2**（0257/0860，alexchilton rudolph_programs）；l9_lineages 696 与 program-pool 23,733 程序 0 更短。5 分析器：刷新三表至 124,144（墙 233/近墙 326/路由 233/111/656）。
- **状态与下一步**：本地验证最佳 **124,144**（`submissions/local-verified-124144/candidate.csv` sha `0e42d96c...`），回滚 124,146（`ec3473f2...`）；未提交 Kaggle（无 ref），未创建 `submissions/submitted-*` 备份。下轮：继续约 10 分钟级公开前沿轮询（公开整份已 124,152/124,153，单题仍可能有更短）+ 存量深挖，长预算按 gap；helper/recipe 仍排后；连续 0 胜换方法。

## 六十二、R66 公开前沿轮询 + 扩池 joint2 长题搜索：本地验证 124,144→124,142（-2；2026-12-22 06:19–06:45，未提交 Kaggle）

- **派活与口径**：`git fetch origin` 正常，origin/main `39bed35`（R65）与本地一致，工作区干净；issue #1 open standing，最新评论仍 `7927083864`（本机 R65 回报），无新派活。按 Bibi `7918542884` 继续：前沿轮询为主力、只本地跑、未到 200 名线 123,967 不提交 Kaggle。本地验证最佳 124,144→**124,142**，距线差 175；Kaggle 已确认最佳仍 124,199（ref 60116938 COMPLETE）。
- **公开前沿 `data/wb_r66/`**（窗口 2026-12-21 20:20 UTC 后：21 kernel + 15 dataset；36 项 35 OK，1 项 dataset 404 为重复条目，同名已成功）：65 份 >=1KB CSV、37 份合法 `id,program` 逐题回放父版 124,144，得 **1 题更短**：`scored_0660` 161→159（-2，`goodpjw2008/santa-2026-dag-lns-programs/our_programs.csv`，多份新公开 submission 同程序）；patch `data/wb_r66/patch.csv` sha `768d5bd0e4f7d4da...`。新公开整份已到 124,150。
- **双校验**：`frontier.py submissions/local-verified-124144/candidate.csv --patch data/wb_r66/patch.csv --out submissions/local-verified-124142` -> `1W/0L incremental_saved=2 merged=124142`，sha256 `a185ec1a323a675e3e99cd75004256eead6f74b2d488e37e50e44e4b7a58b533`；二次同哈希 saved=0；独立 `verify.py` valid=true、rows=1000、total_instructions=124142、failures=[]、n_failures=0。
- **JSON 程序池 0 更短**：新 `program-pool/pool.json` 23,733 程序逐题回放 0 更短；`kg-state/kg.json` 为知识图谱非程序池。
- **扩池 joint2**：`data/wb_r66/pool.json` 32,280→35,561（+3,281：JSON 1,334 + CSV 1,947，sha `bada5774...`）；最长 24 题 × 4 窗 × 12s × extra140 × f8 × seed6601，24 并行 wall 179.2s，24/24 rc=0 `Improved 0`（`joint.log` sha `32b59312...`）。
- **三表刷新**：wall 234（原 233）、>=44 327（原 326）、max 48、mismatch 1；变化 0660 长度 161→159、peak 42→48；路由 234/111/655。`work/REPORT.md` 六十二节 + `work/ROUNDS.md` R66 + 三表。
- **五模块**：1 验证器：无代码改动，新候选双验通过 -2。2 后优化器：无改动（R64 停线）。3 构造器：无改动（R64 停线）。4 重组：前沿吸收 1 题 -2，joint2 0 胜。5 分析器：三表刷新至 124,142。

## 六十三、R67 公开前沿轮询 + 扩池 joint2 长题搜索：本地验证 124,142→124,139（-3；2026-12-22 07:19–07:45，未提交 Kaggle）

- **派活与口径**：`git fetch origin` 正常，origin/main `64fc6da`（R66）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7927083864`；R66 在同机先行落盘但尚未回帖/更新 auto_state，本轮一并补齐）。按 Bibi `7918542884` 继续：前沿轮询为主力、只本地跑、未到 200 名线 123,967 不提交 Kaggle。本地验证最佳 124,142→**124,139**（较 R65 的 124,144 累计 -5），距线差 172；Kaggle 已确认最佳仍 124,199（ref 60116938 COMPLETE）。
- **公开前沿 `data/wb_r67/`**（窗口 2026-12-21 22:19 UTC 后：16 kernel + 9 dataset，25/25 下载 OK）：49 份 >=1KB CSV、31 份合法 `id,program` 逐题回放父版 124,142，得 **3 题唯一更短**（均 `alexchilton/santa-2026-rudolph-programs/rudolph_programs.csv`，多份新公开 submission 同程序）：`scored_0860` 129→128、`scored_0878` 139→138、`scored_0900` 147→146，合计 **-3**；patch `data/wb_r67/patch.csv` sha `de5944a43637d479...`。
- **双校验**：`frontier.py submissions/local-verified-124142/candidate.csv --patch data/wb_r67/patch.csv --out submissions/local-verified-124139` -> `3W/0L incremental_saved=3 merged=124139`，sha256 `2939c1c3a6bde1392a757c35d23eaffc3fb534102fbd9a32065170985217462e`；二次 `frontier.py submissions/local-verified-124139/candidate.csv --out data/wb_r67/recheck` -> saved=0 changed=0 同哈希；独立 `verify.py` valid=true、rows=1000、total_instructions=124139、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。
- **扩池 joint2**：`data/wb_r67/pool.json` 35,561→35,570（+9 去重，sha `3aeeb704...`）；最长 24 题 × 4 窗 × 12s × extra140 × f8 × seed6701，24 并行 wall 183.8s，24/24 rc=0 `Improved 0`（`joint.log` sha `99a782ce...`）。
- **三表刷新**：`data/refresh_tables_wb124139.py` -> `data/regwall_wb124139.json`：max peak_live=48、wall 234（持平）、>=44 326、mismatch 3；变化 0860 129→128 峰 32→38、0878 139→138 峰 43→36、0900 147→146 峰 44→37；路由 234/111/655。`work/PER_PUZZLE_LEDGER.md` 头部同步至 124,139。
- **五模块**：1 验证器：无代码改动，新候选 frontier+verify 双验通过 -3。2 后优化器：无改动（R64 停线）。3 构造器：无改动（R64 停线）。4 重组：公开前沿吸收 3 题 -3，joint2 0 胜。5 分析器：三表刷新至 124,139。
- **状态**：本地验证最佳 **124,139**（`submissions/local-verified-124139/candidate.csv`），回滚 124,142（`a185ec1a...`）；未提交 Kaggle、无 submitted 备份。下轮继续高频公开前沿轮询 + 新池/换种子 joint2；长预算按 gap；helper/recipe 排后。

## 六十四、R69 公开前沿轮询 + 扩池 joint2 长题搜索：本地验证 124,139→124,138（-1；2026-12-22 09:19–09:35，未提交 Kaggle）

- **派活与口径**：`git fetch origin` 正常，origin/main `272aa52`（R67）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7930250621`）。按 Bibi `7918542884` 继续：前沿轮询为主力、只本地跑、未到 200 名线 123,967 不提交 Kaggle。上一轮 R68 为零收益（wb_r68/wb_r68b 0 胜、joint2 0 胜，未改文档）。本轮本地验证最佳 124,139→**124,138**（距线差 171）；Kaggle 已确认最佳仍 124,199（ref 60116938 COMPLETE）。
- **公开前沿 `data/wb_r69/`**（窗口 2026-12-22 00:19 UTC 后：12 kernel + 7 dataset，19/19 下载 OK）：37 份 >=1KB CSV、24 份合法 `id,program` 逐题回放父版 124,139，得 **1 题唯一更短**：`scored_0885` 144→143（-1；`goodpjw2008/santa-2026-dag-lns-programs/our_programs.csv`，同程序另见 ozertuu sota-portfolio、sefacicek46 hyperwalk、proamari/ozertuu/goodpjw2008/sefacicek46/omralinovtllama 多份新公开 submission）；patch `data/wb_r69/patch.csv` n=1 length=143 sha `6152151db5e7c058bc901c90ba59409202201749bf5bb59476effbbbce456824`。
- **双校验**：`frontier.py submissions/local-verified-124139/candidate.csv --patch data/wb_r69/patch.csv --out submissions/local-verified-124138` -> `1W/0L incremental_saved=1 merged=124138 changed=1`，sha256 `35ec3163c937dec56174718f84bd76d01f391f89d4b11945ce875f8cca911af3`；二次 `frontier.py submissions/local-verified-124138/candidate.csv --out data/wb_r69/recheck` -> saved=0 changed=0 同哈希；独立 `verify.py` valid=true、rows=1000、total_instructions=124138、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。
- **扩池 joint2**：`data/wb_r69/pool.json` 36,419→36,420（+1 合法去重，sha `94f0456d...`）；最长 24 题 × 4 窗 × 12s × extra140 × f8 × seed6901，24 并行 wall 187.6s，24/24 rc=0 `Improved 0`。
- **三表刷新**：`data/refresh_tables_wb124138.py` -> `data/regwall_wb124138.json`（sha `c1241b42...`）：max peak_live=48、wall 234（持平）、>=44 325（原 326）、mismatch 1；变化 scored_0885 144→143、peak 44→42；路由 234/111/655。`work/PER_PUZZLE_LEDGER.md` 头部同步至 124,138。
- **五模块**：1 验证器：无代码改动，新候选 frontier+verify 双验通过 -1。2 后优化器：无改动（R64 停线）。3 构造器：无改动（R64 停线）。4 重组：公开前沿吸收 1 题 -1，joint2 0 胜。5 分析器：三表刷新至 124,138。
- **状态**：本地验证最佳 **124,138**（`submissions/local-verified-124138/candidate.csv`），回滚 124,139（`2939c1c3...`）；未提交 Kaggle、无 submitted 备份。下轮继续高频公开前沿轮询 + 新池/换种子 joint2；长预算按 gap；helper/recipe 排后。


## 六十五、R70 双点抵消构造器首版 + 24 题 A/B：0508 等长回归复现，A/B 均 0 胜（仅本地，未提交 Kaggle；2026-12-22 10:22–10:45）

- **派活与口径**：`git fetch origin` 正常，origin/main `1542be5`（Codex 二审 R63–R69，五板块交接双点抵消构造）与本地一致，工作区干净；issue #1 open standing，新派活评论 `7933632321`（Codex：先复现 0508 第 168/172 步等长例，再只改构造器跑 24 题 A/B；20 CPU s/组/题、8 并行、seed 6902、合计 ≤960 CPU s；不得混入旧线修复或公开合并，零胜停试、不自动加题）。父版冻结 R69 本地 **124,138**（sha `35ec3163...`），回滚 124,139（`2939c1c3...`）；Kaggle 已确认仍 124,199（ref 60116938 COMPLETE）；本轮 0 提交。
- **0508 等长回归（通过）**：`double_cancel.py narrow` 复现 pair(168,172)（1 起），C=4、K=175、α=1、β=−1；t=609713438796 得到 16063286766840 与 501833871859378，均不在初值/父版/39 份存档并集；整题 178 步回放合法、peak 48、无重复值，两处单改分别均漏目标（uncovered targets）。并把 Codex 表 5 题 7 对全部复现，共 8 份等长合法候选（0069 的 256/258 有 2 份），长度不变、单改全非法或漏目标；证据 `data/wb_double_r70_narrow0508.json`（sha `77606d36...`）与 `data/wb_double_r70_narrow7.json`（sha `71d1f30c...`）。
- **实现**：新增 `solvers/workbuddy/double_cancel.py`（sha256 `8ac0e1299c7c97...`）：灵敏度向量逆推与规范化配对、精确一阶系数传播（乘两输入同变放弃、除法输入固定、目标零变）、t 范围界、祖先回溯 R/C/K、K 一步表（每值最多 4 份不同输入见证+截断计数）、便宜 0+0/0+1/1+1（C≥3）与塌缩 u'=v'、加深 0+2/1+2 与 C≥5 共享优先 t 索引 2+2；装配完整 DAG→去死→原序排程→`tail_join.repack` 宽 12/64→`frontier.replay`；A 限同题初值/父版/合法存档整数并集，B 放开新值且保留 A 生成路径。预算控制 20 CPU s/题/组、8 并行、seed 6902。
- **24 题结构统计**：父版合计 5,112 步（四层 1,691/1,450/1,014/957）。raw 2,769 → 去祖先依赖 706 → 精确抵消 **543 对**；C=2..6 分布 220/169/104/41/9（本机 543 对与 Codex 记载 561 对/226/176/107/43/9 差 18 对，已复现的 7 对位置与 C 完全一致，差异待二审核对口径）；24 题程序池合法回放 881 份。四层精确对数：162/147/130/104。
- **A/B 结果（48 任务 = 24 题×2 组）**：**A 0 胜、B 0 胜、24 平，Σ(A−B)=0，实际合并降幅 0**；未产出 24/24（A、B 均无任何 m<C 算术候选，0+0/0+1/1+1/0+2/1+2/2+2 计数全 0），成功等长 0/0，首份胜题无，池外值 0，峰值不变；删除/新增步数 0/0；停止原因 = 无算术候选，按零胜停线不再扩题。A 深度穷尽（deep_trunc 0：deep_scan_x 123,200、scan22_z 18,733、one_values 207,527、one_trunc 46,621、11 扫描 123,200）；B deep_scan_x 10,006,659、scan22_z 13,040、scan22_trunc 50 对、one_values 31,514,890、one_trunc 47,184、11 扫描 19,155,092，deep_trunc_pairs 161（21/24 题有截断，最多 19 对/题，1+2 时间片截断）。CPU：A 31.45s、B 271.50s、合计 **302.95s ≤ 960s**；单任务最大 0729 B **18.922s ≤ 20s**；wall 42.22s；48 任务 0 错误、0 hard timeout。按层 CPU A/B：162 对 9.94/100.00s、147 对 6.34/64.31s、130 对 8.50/60.56s、104 对 6.67/46.62s；**已知 5 题**（0508/0049/0069/0982/0036）91 对、A5.06s/B48.95s、深度扫描 A18,917/B1,801,760、B 25 对截断；**其余 19 题** 452 对、A26.39s/B222.54s、深度扫描 A104,283/B8,204,899、B 136 对截断；两组均 0 胜。
- **五板块回报**：1 验证器：无改动、0；PLAN ① 的依赖顺序测试与旧实现错误未修（本轮只改构造器）。2 后优化器：无改动、0、R64 已停线。3 构造器：新增 `double_cancel.py`；0508 + 5 题 7 对 8 候选回归通过；24 题 A/B 0 胜；卡点：大整数域下 1/2 步可达值表稀疏、B 组 21/24 题 1+2 时间片截断。4 重组：无改动、0；未混入公开合并（父版冻结 124,138，池 wb_r69 sha `94f0456d...`）。5 分析器：无改动、0；PLAN ⑤ 表头/提示差重算（0257→4、0860→0；169 题 271 步；63 题 165 步）未修，旧缓存保留。
- **留存与回滚**：日志与原始结果 `data/wb_double_r70/results.jsonl`（sha `cdf4f1e349491ee1...`）、`summary.json`（sha `55b2321ee210b4bc...`）、`data/wb_double_r70_run.log`（sha `5a33c01f...`）；脚本 `solvers/workbuddy/double_cancel.py` sha `8ac0e129...`。无新 patch/候选/备份，未提交 Kaggle；回滚点 124,138（与父版同，sha `35ec3163...`）。下轮等待 Codex/Muse 二审与派活；旧线修复不混入本轮。

## 六十六、R71 公开前沿轮询 + 扩池 joint2 长题搜索：本地验证 124,138→124,133（−5；2026-12-22 11:19–11:45，未提交 Kaggle）

- **派活与口径**：`git fetch origin` 正常，origin/main `4107e64`（R70）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7934592857`）。按 Bibi `7918542884` 继续：前沿轮询为主力、只本地跑、未到 200 名线 123,967 不提交 Kaggle。本轮本地验证最佳 124,138→**124,133**（距线差 166）；Kaggle 已确认最佳仍 124,199（ref 60116938 COMPLETE）。
- **公开前沿 `data/wb_r71/`**（窗口 2026-12-22 00:15 UTC 后：26 kernel + 11 dataset，37/37 下载 OK）：40 份合法 `id,program` CSV 逐题回放父版 124,138，得 **5 题唯一更短（−5）**：`scored_0098` 174→173（`alexchilton/santa-2026-rudolph-programs/rudolph_programs.csv`）、`scored_0154` 141→140（`goodpjw2008/santa-2026-dag-lns-programs/our_programs.csv`）、`scored_0299` 88→87（rudolph_programs.csv）、`scored_0829` 157→156（dag-lns our_programs.csv）、`scored_0940` 112→111（rudolph_programs.csv）；patch `data/wb_r71/patch.csv` n=5 length=667 sha `e06775de0aa2932caf596ec324b755a419e6c85fab43c0ec51f8ac3152fbb6ba`。
- **双校验**：`frontier.py submissions/local-verified-124138/candidate.csv --patch data/wb_r71/patch.csv --out data/wb_r71/merged` -> `5W/0L incremental_saved=5 merged=124133 changed=5`，sha256 `44359366b2173b77dee18fdcbfac19a5497181091e15095509c22ba493e5ab15`；二次 `frontier.py ... --out data/wb_r71/merged_recheck` -> 同哈希；独立 `verify.py` valid=true、rows=1000、total_instructions=124133、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。备份 `submissions/local-verified-124133/candidate.csv`（sha 同上）。
- **扩池 joint2**：`data/wb_r71/pool.json` 36,420→36,431（+11 合法去重，sha `0490fb2f...`）；最长 24 题 × 4 窗 × 12s × extra140 × f8 × seed7101，24 并行 wall 166.8s，24/24 rc=0 `Improved 0`。
- **三表刷新**：`data/refresh_tables_wb124133.py` -> `data/regwall_wb124133.json`（sha `8c10cf3b...`）：max peak_live=48、wall 233（原 234）、>=44 326（原 325）、mismatch 5；变化 scored_0098 174→173 峰 43→47、scored_0154 141→140 峰 40→42、scored_0299 88→87 峰 27→29、scored_0829 157→156 峰 48→47、scored_0940 112→111 峰 35→33；路由 233/111/656。`work/PER_PUZZLE_LEDGER.md` 头部同步至 124,133。
- **五模块**：1 验证器：无代码改动，新候选 frontier+verify 双验通过 −5。2 后优化器：无改动（R64 停线）。3 构造器：无改动（R64 停线）。4 重组：公开前沿吸收 5 题 −5，joint2 0 胜。5 分析器：三表刷新至 124,133。
- **状态**：本地验证最佳 **124,133**（`submissions/local-verified-124133/candidate.csv`），回滚 124,138（`35ec3163...`）；未提交 Kaggle、无 submitted 备份。下轮继续高频公开前沿轮询 + 新池/换种子 joint2；长预算按 gap；helper/recipe 排后。

## 六十七、R72 公开前沿轮询（−5）+ 分析器提示差重算 + 粗起点慢冷试点（选择器完成、慢冷未跑；本地验证 124,133→124,128；2026-12-22 12:19–13:35，未提交 Kaggle）

- **派活与口径**：`git fetch origin` 正常，origin/main `d86d8f8`（Bibi 每日 baseline，PLAN-BIBI.md + `rough_start_select.py`）快进对齐，工作区干净；issue #1 open standing，新派活评论 `7936831528`（Bibi：①分析器修表头/hint 差重算/ROUNDS 补 R68/scan 过滤；②粗起点慢冷试点 24 题×2 粗起点×1200s + incumbent 对照；③公开前沿轮询）。当日线：第 200 名 123,909、银牌 124,065；本地最佳 124,133（距线 224，严格低于需 225）；Kaggle 已确认仍 124,199（ref 60116938 COMPLETE）；本轮只本地跑、0 提交（未到线）。
- **① 分析器**：三表 R71 已刷至 124,133（表头 124,133/233/326），本轮按当前最佳重做 hint 差：四源合并（hints_all / liuzewen123 / mfurkanyumsak / tuncaymamedov）在 124,128 上 **168 题 / 267 步**（差 1：106、差 2：38、差 ≥3：25；增量来源 96/152、78/108、5/7、0/0）；差 ≥2 **62 题 / 161 步**（R63 时点 170/273、63/166；R70 时点 169/271 已过期）。`ROUNDS.md` 补记 R68 零收益轮条目。scan 扫描改为只遍历 `kernels/`、`datasets/` 精确源目录（不再按路径含 `merge` 粗暴排除，避免 R69 式漏扫自建/合并目录中误放的真实公开文件）。三表刷至 124,128：wall 233、≥44 325、max 48、mismatch 3（0257 峰 45→41、0860 38→41、0898 25→23）；路由 233/111/656。
- **③ 公开前沿 `data/wb_r72/`**（窗口 2026-12-22 03:15 UTC 后：18 kernel + 12 dataset；pull 27/30 OK，3 项下载重试后仍失败，详见 pull.log；32 份 ≥1KB 合法 CSV）：4 题严格更短 **−5**：`scored_0224` 168→167（`alexchilton/rudolph-the-red-nosed-register-allocator/submission.csv` 及多份 124,136 公开整份同程序）、`scored_0257` 170→168（同，124,136 整份）、`scored_0860` 128→127（`goodpjw2008/gap-guided-gpu-rebuild-lb-124-136/submission.csv` 等）、`scored_0898` 74→73（alexchilton 同程序）；patch `data/wb_r72/patch.csv` n=4 length=535 sha `05366742805ce79c8f76f331bdddcf29908f286836294a9d15986505d807180d`。
- **双校验**：`frontier.py submissions/local-verified-124133/candidate.csv --patch data/wb_r72/patch.csv --out data/wb_r72/merged` → `4W/0L incremental_saved=5 merged=124128 changed=4`，sha256 `ba158e173c0b71bea9eb76af8a88507c9bc070f8c8f4daf5e26e3374efa622fd`；二次 `frontier.py submissions/local-verified-124128/candidate.csv --out data/wb_r72/merged_recheck` → saved=0 changed=0 同哈希；独立 `verify.py` valid=true、rows=1000、total_instructions=124128、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。备份 `submissions/local-verified-124128/candidate.csv`。新公开整份标题 124,136（实测扫描其逐题有 4 题更短），仍差于我们本地 124,128。
- **扩池**：`data/wb_r72/pool.json` 36,431→36,446（+15 合法去重）。本轮未跑 joint2（时间被下面②占用）。
- **② 粗起点慢冷试点（选择器完成；慢冷未执行——如实记录阻塞）**：`data/wb_rough_r72/select_r72.py` 按 Bibi 口径选定 24 题：最长 8（0183/0218/0051/0069/0729/0321/0744/0774）、长度 51–300 名带 8（0167/0956/0952/0790/0037/0224/0090/0621，均匀取排名 51/86/122/158/193/229/265/300）、hint-gap 8（0992/0993/0117/0508/0204/0257/0494/0580）。以 124,133 为父版、池 wb_r71 36,431 程序回放取值集，调 `rough_start_select.select_rough_starts`（长度带宽 1.07–1.23×、与 incumbent 取值集重叠 <0.35、按重叠升序再长度升序、每题≤4）：24 题中 **仅 33 个粗起点、达标题 15/24**（9 题不足 2 个：0183/0218/0069/0729/0774 为 0，0744/0952/0224 为 1，0117 为 0；最多 0257 达 8 个）。即按 1.07–1.23×/<0.35 严格口径，现有池对最长题几乎产不出粗起点（如 0183/0218 的池程序或无 7–23% 更长带、或重叠超限）。**慢冷作业（计划 33 粗起点 + 24 incumbent 对照）未启动**：本机 Windows 上首个并行选择脚本漏加 `if __name__=='__main__'` 导致多进程递归自启，占满机器约 40 分钟后手动终止清理；剩余时间窗口不足以跑 1200s 档慢冷，按「不虚报」留到下一轮执行，未编造任何慢冷结果。
- **五板块**：1 验证器：无改动，新候选 frontier+verify 双验通过 −5。2 后优化器：无改动（R64 停线）。3 构造器：无新增慢冷结果；选择器统计如上（33 粗起点/15 题达标）。4 重组：公开前沿吸收 4 题 −5，池 +15。5 分析器：R72 刷新三表 + hint 差 168/267 + R68 补记 + scan 过滤修复。
- **状态与回滚**：本地验证最佳 **124,128**（`submissions/local-verified-124128/candidate.csv` sha `ba158e17...`），回滚 124,133（`44359366...`）；未提交 Kaggle、无 submitted 备份；距 200 名线 123,909 差 219。下轮：真正执行粗起点慢冷试点（用已落盘的 selection_r72.json；粗起点不足题可按 Bibi 口径调池或对 33 个可用粗起点先跑，如需放宽带宽/重叠须另报 Bibi 同意；注意 Windows 多进程必须 `__main__` 守卫）。

## 六十八、R73 公开前沿轮询（−2）+ 粗起点慢冷试点 57 任务收齐（0 胜、停线）+ 三表刷新（本地验证 124,128→124,126；2026-12-22 13:19–14:15，未提交 Kaggle）

- **派活与口径**：`git fetch origin` 正常；起跑时 origin/main `d86d8f8`（R72 已记），运行中上游前进 `5218720`→`72c58f6`（Codex 二审 R70 + 新版 PLAN），已 `git merge --ff-only` 对齐；工作区仅改三表与文档。issue #1 open standing，新评论 `7938869156`（Codex：收齐 57 慢冷任务单列回报；下一轮只改③，0508 历史解复核分档独留 183 步/57 必需池外值后，固定 24 题同候选同种子同预算对照只留最短三份 A vs MAP-Elites 分档逐代 B，两组 ≤14,400 CPU s、≤8 并行）与 `7938948571`（ginger：银牌线 124,060、200 名 123,900、公开最好 124,134；前沿高频轮询+版本考古+粗起点慢冷并行、0 胜线不重跑、未到 200 名线不提交）。只本地跑；本地最佳 124,128→**124,126**（sha `c63cd922...`，回滚 `ba158e17...`）；Kaggle 已确认仍 124,199（ref 60116938 COMPLETE）。
- **公开前沿 `data/wb_r73/`**（窗口 2026-12-22 04:10 UTC 后：16 kernel + 10 dataset，26/26 下载 OK）：50 份 ≥1KB CSV、34 份合法 `id,program` 逐题回放父版 124,128，得 **2 题唯一更短 −2**：`scored_0900` 146→145（goodpjw2008 gap-guided-gpu-rebuild-lb-124-134 submission.csv / submission_live_merge.csv、dag-lns our_programs.csv）、`scored_0989` 75→74（banany338 124-424-explained-triwalk-anneal submission.csv 等 20 份文件）；patch sha `a158685e...`。
- **双校验**：frontier 2W/0L merged=124126 sha `c63cd922...` + recheck 同哈希 saved=0 + verify.py valid=true、rows=1000、total=124126、failures=[]、n_failures=0、min 2、max 265；备份 `submissions/local-verified-124126/candidate.csv`。
- **扩池**：`data/wb_r73/pool.json` 36,446→36,449（+3，sha `27462028...`，与 Codex PLAN 引用一致）。
- **② 粗起点慢冷试点（57 任务全收齐）**：33 粗起点（覆盖 18/24 题；6 题 0 份）+ 24 incumbent 对照，各 1200s，gc.exe anneal.cfg / cyc=1200 / rb=0.5 / repair=6 / threads=30，总有效 CPU 68,400 core-s、wall 41m9s（2,469s）。34 份 R 均回放合法（24 粗起点 + 10 incumbent）；粗起点 24/33 份比自身起点短，合计 **−98 步**（如 0257 198→189、0621 171→165、0037 197→188、0508 203→199），但**全部仍 > 父版 L，0 份 ≤L，0 胜、降幅 0**；incumbent 对照组 10 份返回（1 等长 0580、9 份比起点长合计 +44）、14 份无返回、0 胜。引擎 TOTAL n 57 start +5.96% end +5.01% returned 24 beat 0。按零胜停线停止该方向，不换种子重跑。
- **三表刷新**：`data/regwall_wb124126.json`（sha `edb1d760...`）max 48、wall 233、≥44 326、mismatch 2；变化 0900 峰 37→45、0989 峰 26→21；路由 233/111/656；LEDGER 头部同步。
- **五板块**：1 验证器：0 改动、双验通过 −2。2 后优化器：0（R64 停线）。3 构造器：慢冷试点 0 胜/降幅 0（33 粗起点仅 18/24 题），停线；无代码改动。4 重组：前沿 −2、池 +3；joint2 未跑。5 分析器：三表刷至 124,126。
- **状态**：本地最佳 **124,126**，回滚 124,128；未提交 Kaggle；距银牌 124,060 差 66、距 200 名 123,900 差 226。下轮：Codex MAP-Elites 分档群体搜索（先 0508 复核）+ 前沿高频轮询。

## 六十九、R74 公开前沿 −1（124,126→124,125）+ ③ MAP-Elites 分档群体搜索 24 题 A/B 5 代（0 胜、净优势 0、零胜停线）+ 三表刷新（本地验证，未提交 Kaggle；2026-12-22 14:26–15:25）

- **同步与口径**：起跑 `git fetch origin` 正常，origin/main `b7116a2`（R73）工作区干净；issue #1 open standing，无新评论（最新 `7939255185`，共 124 条）。按 Codex `7938869156` + 新版 PLAN（`72c58f6`）本轮只改③构造器：先 0508 历史 R 复核，再固定 24 题 A/B 同候选同种子同预算群体搜索（A 只按长度留前三、B 按 n 三档各留最短再补位），两组零胜立即停线；同时按 ginger `7938948571` 继续公开前沿高频轮询。全程只本地跑、未提交 Kaggle；本地最佳 124,126→**124,125**（sha `77c676f5...`，回滚 124,126 `c63cd922...`）；Kaggle 已确认 124,199（ref 60116938 COMPLETE）。
- **① 0508 历史 R 复核（接单第一步）**：`solvers/workbuddy/maped_audit.py`（sha `3d986ae8...`）只读扫描 27 个 `data/camp-gc*/results.txt`（逐文件 SHA-256 写入 `data/wb_maped_r74/audit_r74.json` sha `7690f317...`）：全量 2,031 条记录中 24 题相关 205 条（126 R + 79 V）；126 份 R **全部回放合法且满足无重复公式** `len(Q)==len(H(Q))+|T−S|`（0 非法/0 重复）。按题号+完整 H 去重（同 H 取最短、来源键最小），冻结清单 `frozen_candidates_r74.json` sha `60ac6a4e...`；8 题 A/B 首轮选择不同：0037、0993、0117、0508、0204、0257、0494、0580（与 PLAN 逐题一致）。0508：L=178、M=146、U=5,056；A 仅按长度+来源 = 181(n22,b1)、181(n39,b1)、182(n34,b1)；B 分档保留 = 181(n22,b1)、181(n39,b1)、**183(n57,b2)**；第三份来源键正好 `camp-gc-hint-wb1935#0002`（183/146≈39%，bucket2），183 步解重新载入并回放合法（`accept_0508_183.json`）。未发现 U/排序/重复值异常，按 PLAN 启动正式搜索。
- **③ 实现与引擎快照钩子**：`solvers/workbuddy/maped_search.py`（sha `14f71283...`）实现冻结候选读取、特征 n/bucket、A/B 两套选择器、共用轨迹去重、Windows `__main__` 主入口 + 8 并发单线程子进程、逐题逐代状态/谱系落盘。引擎用 fleongg 源码副本改造为 `work/maped_engine/gcsnap.exe`（sha `161bb3ce...`；本机安装 pip `ziglang` 0.17.1 以 `zig c++ -O3 -std=c++20 -pthread -I. -march=x86_64_v3` 编译）：主轨迹 16 s 降温（同 `anneal.cfg`、rb=0.5、`--cpu 1` 线程 CPU 时钟），每 4 s 在活跃降温时间点取 `curSetOrdered()`，另建独立 GC `loadSet → pruneAll(-1) → Sched2 place（上限 0.30 s）→ validateProg 回放`；快照前后校验主轨迹集合哈希/成本/随机流不变（1,692 条快照 `unchanged=1` 全通过，`snap_touched=0`）；快照排不出真实指令时记 V-only/`snap_sched_fail`；同时保留引擎自身最终 best 程序。每槽子进程 CPU 实测最大 17.812 s（<20 s 含全部开销），0 超时、0 解析错误、0 回放错误。
- **③ 固定 24 题（`selection_r72.json` sha `d2ba3211...`）A/B 5 代结果**：
  - **算力与轨迹**：种子 `74000000+100*i+10*g+j`（i 为数字题号）；g=0..4 独立轨迹数 80/86/85/86/86 = **423**（A/B 输入程序+种子完全相同的共用轨迹 64/58/59/58/58 = **297**，共用只跑一次、原始输出分别交两组选择器，预算两组各记一次）；实测子进程 CPU 1,342.17+1,436.49+1,422.64+1,441.36+1,439.64 = **7,082.30 CPU s**（名义两组各 24×300=7,200 s、合计上限 14,400 s，实耗未超）；wall 172.65+186.57+185.83+186.78+186.47 = **918.30 s**（8 个单线程进程并发，约 15m18s）。
  - **快照与分档**：每槽 4 条快照；423 次轨迹共 1,692 条快照，其中 562 条排程失败（仅 V；全部因峰值高的集合在 0.30 s 内未排出 48 寄存器程序，非回放失败）；按组各记 1,440 条 = 887 合法快照 + 553 排程失败，另有每组 222 个槽级引擎 best 合法程序。2,218 条有效子代中峰值 48 占 1,124 条；回放全通过。逐题逐代保留 L、快照数、V 数、三档数量、入选 H 摘要/n/M、实际步数、峰值、来源、父子关系、失败原因、CPU/墙钟于 `data/wb_maped_r74/detail_log.json`（sha `ea84bdd8...`）与 `state.json`（sha `49f8893d...`）、`runs/g0..g4/`。各代新增有效子代（A 组）分档计数：g0 75/117/31、g1 80/136/9、g2 69/126/25、g3 74/123/24、g4 76/134/10（B 组因输入分叉为 66/110/47、69/122/34、60/122/37、67/114/41、66/118/36）。
  - **选择差异**：同一候选池上两选择器结果不同的题数 g0..4 = 12/12/13/13/14（合计 64/120 题代）；A/B 实际入选名单不同的题数 = 11/11/12/12/13（远非 0，首代未触发"所有题从未出现选择差异"停查条件）；各组入选相对上代改动数 A 0/9/2/3/5、B 0/9/1/2/3。
  - **得分与停线**：每题每组取所有合法结果（快照+引擎 best）与 L 的最小值：**A、B 两组 0 胜**（24 题全部未严格短于父版 L），A 独胜 0、B 独胜 0、平 24；方法净优势 **Σ(A_i−B_i)=0**，实际可合并步数 **Σ[L_i−min(A_i,B_i)]=0**。多题首代即出现 L 等长程序（0090、0790、0993、0037、0117、0204、0494、0580 等），但均差 1 步未胜，无任何题 ≤L−1。按 PLAN 零胜立即停线：本轮不扩题、不额外加种子轮、不提交 Kaggle。
  - **最接近命中谱系（0580，L=204，B 分档独留祖先）**：A 第三槽留 204 步 bucket0 的 `camp-gc-gap1-02#0035`；B 为保留桶 1 改留 205 步 n=22（bucket1，M=173）的 `camp-gc-win-wb0040#0010`。B 该槽 g0 产出 `g0s2n0` 204(n7,b0)、`g0s2n2` 204(n11,b0)、`g0s2n3` 204(n9,b0)、`g0s2b` 204(n9,b0) 等，均只到 L 等长且 n 落回桶 0，无 203；g0 重选时桶 0 三个名额被更短 n8/n15 的 204 占满，桶 1 仍只能保留 205 祖先本身；其 g1..g4 后裔仍只回到 204–205（等长或 +1），从未出现 ≤203；g4 时桶 1 留到 `g4s1b` 204(n19,b1)。**优势在 g0 丢掉**：分档保留的 205 祖先只生成了落回桶 0 的等长子代（挤不进桶 0 前三），又未产生能继续压缩到 203 的分支，桶 1 名额被其长期占用。其余桶保留祖先（如 0508 的 183 n57 桶 2 在 g0 重选即被同桶更短 182 的 `g0s1b` 取代）同样没有产出严格短解。
- **④ 公开前沿 `data/wb_r74f/`（窗口 2026-12-22 05:15 UTC 后：28 kernel + 12 dataset，全部拉取/解压，61 份 ≥1KB CSV、41 份合法 `id,program`）**：唯一收益 **1 题 −1**：`scored_0504` 163→162（9 份公开文件同程序：dennis6886 public-merge、goodpjw2008 gap-guided-gpu-rebuild-lb-124-133、ozertuu open-frontier-lb-124-133、omralinovtllama 20-dead-ends-measured、sefacicek46 hyperwalk-pollard-rho、dataset goodpjw2008 dag-lns / ozertuu sota-portfolio / sefacicek46 hyperwalk best 等）；patch `data/wb_r74f/patch.csv` sha `bd49599dfc143616...`。双校验：`frontier.py submissions/local-verified-124126/candidate.csv --patch data/wb_r74f/patch.csv --out data/wb_r74f/merged`1W/0L merged=124125 sha `77c676f5f6cdf8f7c4ae28281e3a1926f39a97bb0c60edff3397774dc2e713ed`；`recheck`（124125 父+同 patch）0W/0L saved=0 同哈希；独立 `verify.py` valid=true、rows=1000、total_instructions=124125、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。备份 `submissions/local-verified-124125/candidate.csv`。扩池：新文件 `data/wb_r74/pool.json`（R73 36,449→**36,457**，+8 合法去重，sha `39ef4ab7...`；新公开 `pool.json` 23,733 程序与 CSV 对照 124125 无更短；冻结给本轮 U 的 `data/wb_r73/pool.json` sha `27462028...` 未改）。
- **⑤ 三表刷新**：`data/refresh_tables_wb124125.py` → `data/regwall_wb124125.json`（sha `df4cbdd4...`）：max peak_live=48、wall 234（原 233）、≥44 327（原 326）、mismatch 1；变化仅 `scored_0504` 163→162（峰 40→48）；路由 234/111/655；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 同步至 124,125。
- **五板块**：1 验证器：无代码改动；新候选 frontier+verify 双验通过 −1，0508 历史 126 R 全部回放合法。2 后优化器：无代码改动（R64 停线）。3 构造器：按 PLAN 实现 MAP-Elites 快照/分档/双选择器并完成 24 题 A/B 5 代，0 胜/净优势 0，按零胜停线不扩题。4 重组：公开前沿吸收 1 题 −1、新池 +8；按 PLAN 本轮冻结重组未跑 joint2/CP-SAT。5 分析器：三表刷至 124,125。
- **状态**：本地验证最佳 **124,125**，回滚 124,126；未提交 Kaggle；距银牌线 124,060 差 65、距 200 名 123,900 差 225（严格低于需 66/226）。下轮：等 Codex/PLAN 新指示或二审；继续公开前沿高频轮询 + 新池（36,457）；③ 零胜停线不换种子重跑。

## 七十、R75 公开前沿轮询 −1（124,125→124,124；scored_0502 150→149）+ 2026-12-22 07:2x UTC 新一批 124,132 公开文件 + joint2 24 题 0 胜 + 三表刷新（本地验证，未提交 Kaggle；2026-12-22 15:19–15:45）

- **同步与口径**：起跑 `git fetch origin` 正常，origin/main `c653311`（R74）与本地一致、工作区干净；issue #1 open standing，无新评论（最新 `7940719572`，共 125 条）。未提交 Kaggle（本地验证最佳 124,125→**124,124**，sha `54cee65c...`；回滚 124,125 `77c676f5...`；Kaggle 已确认 124,199 ref 60116938 COMPLETE；按 ginger/Bibi 口径 124,124 距银牌线 124,060 差 64、距 200 名 123,900 差 224，严格低于需 65/225）。
- **公开前沿 `data/wb_r75/`（窗口 2026-12-22 06:45 UTC 后）**：首轮 `kaggle kernels list --competition santa-2026 --sort-by dateRun` 仅 1 个新 kernel `boruikang/santa-2026-live-intel-frontier-lb-124-133`（07:03 UTC，124,133 整份对 124,125 0W/8L，0 收益）；随后把数据集搜索从「santa 2026」放宽到 santa / elf calculator / santa-2026 / elf 并改为按 lastUpdated 比对旧表（避免漏掉同名数据集刷新），命中 2 个刷新：`ishankarnick/santa-2026-frontier-programs`（07:11 UTC，整份 124,133 对 124,125 0 更短）与 `boruikang/santa-2026-leaderboard-and-baseline-intel`（07:03 UTC）；07:30 UTC 复扫再抓到 6 个 07:26–07:29 UTC 发布/更新的 124,132 文件（goodpjw2008 gap-guided-gpu-rebuild、ozertuu open-frontier、sefacicek46 beam-dict-open-frontier / hyperwalk-pollard-rho、lucifer19 the-elf-calculator-x-ray、gamerdsinghvi triwalk-live-annealing）与刷新后的 `lucifer19/elf-calculator-x-ray-programs`（07:25 UTC，123 文件）。全轮共 7 kernel + 3 dataset（含 2 个刷新）下载 OK（download 8/8 OK），`data/wb_r75/kernels` + `datasets` 下 ≥1KB CSV 56 份、其中合法 `id,program` 头 53 份，逐题回放父版 124,125。
- **唯一收益**：`scored_0502` 150→149（gamerdsinghvi、ozertuu、sefacicek46 三份 124,132 submission.csv 同程序）；patch `data/wb_r75/patch.csv` sha `a888b2db...`（n=1 length=149）。双校验：`frontier.py submissions/local-verified-124125/candidate.csv --patch data/wb_r75/patch.csv --out data/wb_r75/final` → `1W/0L merged=124124` sha256 `54cee65ccc3540a40f07a13738c35c5f6162bddf5a3ee1f728ef72662610977f`；`recheck`（同 124,124 父版）0W/0L saved=0 同哈希；独立 `verify.py` valid=true、rows=1000、total_instructions=124124、failures=[]、n_failures=0、missing/extra/dup=[]、min 2、max 265。备份 `submissions/local-verified-124124/candidate.csv`（同 sha）。
- **扩池与 joint2**：`data/wb_r75/pool.json` 36,457→36,458（+1 合法去重，sha `36a60cdffdb4e5e0...`；新 0502 149 程序入池；其余公开程序均已在池）；joint2 最长 24 题 × 4 窗 × 12s × extra140 × f8 × seed7501，24 并行 wall 206.9s，24/24 `Improved 0`（0 胜）。
- **⑤ 三表刷新**：`data/refresh_tables_wb124124.py` → `data/regwall_wb124124.json` sha `8c38dcf1...`：max peak_live=48、wall 234、≥44 327、mismatch 1；唯一变化 `scored_0502` 150→149（峰 47→46）；路由 234/111/655；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md` 刷新，LEDGER 头部同步 124,124。
- **五板块**：1 验证器：无代码改动；新候选 frontier+verify 双验通过 −1。2 后优化器：无改动（R64 停线）。3 构造器：本轮未改代码；joint2 24 题 0 胜。4 重组：公开前沿吸收 1 题 −1、新池 +1。5 分析器：三表刷至 124,124。
- **状态**：本地验证最佳 **124,124**，回滚 124,125；未提交 Kaggle；距银牌 124,060 差 64、距 200 名 123,900 差 224。下轮：继续高频公开前沿轮询 + 新池；等 Codex/PLAN 新指示。

## 七十一、R77 公开前沿轮询 −1（124,124→124,123；scored_0660 159→158）+ joint2 24 题 0 胜 + 三表刷新（本地验证，未提交 Kaggle；2026-12-22 17:18–17:40）

- **同步与口径**：起跑 `git fetch origin` 正常，origin/main `f5a6855`（R75）与本地一致、工作区干净；issue #1 open standing，无新评论（最新 `7941587918`，共 126 条；R76 为零收益轮按规则未回帖）。只本地跑未提交 Kaggle（本地验证最佳 124,124→**124,123**，sha `e381e26e...`；回滚 124,124 `54cee65c...`；Kaggle 已确认 124,199 ref 60116938 COMPLETE；按 Bibi 口径 124,123 距银牌线 124,060 差 63、距 200 名 123,900 差 223，严格低于需 64/224）。
- **公开前沿 `data/wb_r77/`（窗口 2026-12-22 08:20 UTC 后）**：新 kernel 8 个、刷新/新 dataset 8 个（ishankarnick frontier-programs、boruikang leaderboard-and-baseline-intel、新 alexchilton rudolph-programs、leoprovorov ice-and-fire-programs、ghazaros kg-state、sefacicek46 hyperwalk-programs-127988、ozertuu sota-portfolio-programs、goodpjw2008 dag-lns-programs），16/16 下载 OK；35 份 ≥1KB CSV、24 份合法 `id,program` 头，逐题回放父版 124,124。
- **唯一收益**：`scored_0660` 159→158（12 份公开文件同程序：alexchilton rudolph-the-red-nosed-register-allocator、boruikang live-intel、goodpjw2008 gap-guided-gpu-rebuild submission 与 live_merge、sefacicek46 hyperwalk-pollard-rho、omralinovtllama 20-dead-ends、ozertuu public-frontier、以及 rudolph_programs / our_programs / ishankarnick frontier-programs / ozertuu best_programs / sefacicek46 best_programs 数据集）；patch `data/wb_r77/patch.csv` sha `9467d0a2...`（n=1 length=158）。
- **双校验**：`frontier.py submissions/local-verified-124124/candidate.csv --patch data/wb_r77/patch.csv --out data/wb_r77/final` → `1W/0L merged=124123` sha256 `e381e26eb7cd48ba3302b1d5059fab672d19b3779b148c7fdf99e69e6a8409ff`；`recheck` 0W/0L saved=0 同哈希；独立 `verify.py` valid=true、rows=1000、total_instructions=124123、failures=[]、n_failures=0、missing/extra/dup=[]、min 2、max 265。备份 `submissions/local-verified-124123/candidate.csv`（同 sha）。
- **扩池与 joint2**：`data/wb_r77/pool.json` 36,799→36,802（+3 合法去重，sha `e3ab59c6...`；新 0660 158 等程序入池）；joint2 最长 24 题 × 4 窗 × 12s × extra140 × f8 × seed7701，24 并行 wall 161.1s，24/24 `Improved 0`（0 胜）。
- **⑤ 三表刷新**：`data/refresh_tables_wb124123.py` → `data/regwall_wb124123.json` sha `b96e4de6...`：max peak_live=48、wall 234、≥44 327、mismatch 0；唯一变化 `scored_0660` 159→158（峰 48→48）；路由 234/111/655；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md` 刷新，LEDGER 头部同步 124,123。
- **五板块**：1 验证器：无代码改动；新候选 frontier+verify 双验通过 −1。2 后优化器：无改动（R64 停线）。3 构造器：本轮未改代码；joint2 24 题 0 胜。4 重组：公开前沿吸收 1 题 −1、新池 +3。5 分析器：三表刷至 124,123。
- **状态**：本地验证最佳 **124,123**，回滚 124,124；未提交 Kaggle；距银牌 124,060 差 63、距 200 名 123,900 差 223。下轮：继续高频公开前沿轮询 + 新池；等 Codex/PLAN 新指示。


## 七十二、R78 公开前沿轮询 −1（124,123→124,122；scored_0081 110→109）+ joint2 24 题 0 胜 + 三表刷新（本地验证，未提交 Kaggle；2026-12-22 18:18–18:50）

- **同步与口径**：起跑 `git fetch origin` 正常，origin/main `61c3cd2`（R77）与本地一致、工作区干净；issue #1 open standing，无新评论（最新 `7945394995`，共 128 条）。未提交 Kaggle（本地验证最佳 124,123→**124,122**，sha `57cdc97e...`；回滚 124,123 `e381e26e...`；Kaggle 已确认 124,199 ref 60116938 COMPLETE；按 Bibi 口径 124,122 距银牌线 124,060 差 62、距 200 名 123,900 差 222，严格低于需 63/223）。
- **公开前沿 `data/wb_r78/`（窗口 2026-12-22 09:15 UTC 后）**：新 kernel 8 个（boruikang live-intel-frontier-lb-124-130、danielwycoff solver-progression-v6-124-147、ozertuu public-frontier-lb-124-130、omralinovtllama 20-dead-ends-lb-124-130、goodpjw2008 gap-guided-gpu-rebuild-lb-124-130、sefacicek46 beam-dict-open-frontier-lb-124-130、sefacicek46 hyperwalk-pollard-rho-lb-124-130、gamerdsinghvi triwalk-live-annealing-lb-124-130）、刷新/新增 dataset 9 个（ishankarnick frontier-programs、prvsiyan santa-is-not-happy-programs、boruikang leaderboard-and-baseline-intel、ghazaros kg-state、leoprovorov ice-and-fire-programs、goodpjw2008 dag-lns-programs、ozertuu sota-portfolio-programs、alexchilton rudolph-programs、sefacicek46 hyperwalk-programs-127988）；17/17 下载 OK，36 份 ≥1KB CSV、24 份合法 `id,program` 逐题回放父版 124,123。
- **唯一收益**：`scored_0081` 110→109（16 份公开文件同程序：boruikang/gamerdsinghvi/goodpjw2008/omralinovtllama/ozertuu/sefacicek46 六份整份 submission 与 goodpjw2008 live_merge + 9 个 dataset 程序表）；patch `data/wb_r78/patch.csv` sha `b3727b244bca3a5f...`（n=1 length=109）。
- **双校验**：`frontier.py submissions/local-verified-124123/candidate.csv --patch data/wb_r78/patch.csv --out data/wb_r78/final` → `1W/0L merged=124122` sha256 `57cdc97ebd39a77b77d1a098096e8e8f5380748c2fab21e1fb2e203cda775fc5`；`recheck`（同 124,122 父版）0W/0L saved=0 同哈希；独立 `verify.py` valid=true、rows=1000、total_instructions=124122、failures=[]、n_failures=0、missing/extra/dup=[]、min 2、max 265。备份 `submissions/local-verified-124122/candidate.csv`（同 sha）。
- **扩池与 joint2**：`data/wb_r78/pool.json` 36,802→36,803（+1 合法去重，sha `358ee69545bd26af...`）；joint2 最长 24 题 × 4 窗 × 12s × extra140 × f8 × seed7801，24 并行 wall 178.5s，24/24 `Improved 0`（0 胜）。
- **⑤ 三表刷新**：`data/refresh_tables_wb124122.py` → `data/regwall_wb124122.json`：max peak_live=48、wall 234、≥44 327、mismatch 0；变化 `scored_0081` 110→109（峰 36→33）；路由 234/111/655；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md` 刷新，LEDGER 头部同步 124,122。
- **五板块**：1 验证器：无代码改动；新候选 frontier+verify 双验通过 −1。2 后优化器：无改动（R64 停线）。3 构造器：本轮未改代码；joint2 24 题 0 胜。4 重组：公开前沿吸收 1 题 −1、新池 +1。5 分析器：三表刷至 124,122。
- **状态**：本地验证最佳 **124,122**，回滚 124,123；未提交 Kaggle；距银牌 124,060 差 62、距 200 名 123,900 差 222。下轮：继续高频公开前沿轮询 + 新池；等 Codex/PLAN 新指示。

## 七十三、R79 ③固定步数单缺口搜索首版 + 四题 A/B 试点（0 胜停线：0 闭合、0 排程、净胜 0；0494 复现 199、0508 反例过；本地验证仍 124,122，未提交 Kaggle；2026-12-22 19:35–19:52）

- **同步与口径**：起跑 `git fetch origin` 正常，origin/main `27a5a21`（Codex 二审 R74 + 新版 PLAN；R78 已记 `bb6272e`）与本地一致、工作区干净；issue #1 open standing，无新评论（最新仍 `7948665209`，共 129 条）。按 Codex 派活与 PLAN：本轮只改③构造器，先复现 0494 历史 200→199、用 0508 确认临时值不能冒充 177 步，再跑 0508、0176、0026、0494 四题 A/B（每题每组 120 CPU s 硬截止、8 进程、Windows `__main__` 守卫、不加 GPU）；B 无独有有效路径即零胜停线、不扩其余 20 题。只本地跑、未提交 Kaggle；本地验证最佳保持 **124,122**（sha `57cdc97e...`，回滚 124,123 `e381e26e...`）；Kaggle 已确认 124,199（ref 60116938 COMPLETE），距银牌线 124,060 差 62、距 200 名 123,900 差 222。
- **实现 `solvers/workbuddy/single_gap.py`**（sha `7a88e419a10ca6a7f12134b32876be0c99ba6ca44f0bc0ef2a77207a6cb3807f`）：按 PLAN ③ 固定 L−1 单缺口搜索。V=父版出现整数集合、S=初值、T=目标、L=父版长度；删一个中间 x 得 W=V−{x}（|W−S|=L−1）；从 S 在 W 内求闭包 K（首次可达见证），位掩码传播求 D(W)=能在 S∪{h} 下覆盖整个 W 的临时值 h。A 沿路维护 I′=I∩D(W′) 要求非空；B 只要 D(W′) 非空并记录首次 I′ 变空深度。状态展开：强前向（新增 v 使 T⊆K，按依赖影响选 leaf y≤1 / temp y≥2 删除）、弱前向（有收益时删未达 y）、临时值换值（h∈D，反解直接使用者输出得公共候选 u，正向复核后 W−{h}+{u}）。闭合时回溯首次推导去死值，依次 `splice.schedule(preferred=父版原序)`、`tail_join.repack` 宽 12、64，并逐个 `frontier.replay`；仅 len<L 且回放通过才计胜。beam 64、深度上限 8、每状态两路排序，`time.process_time()` 硬截止；首版后补记 temp 统计、首次换值路径、min_mt/min_missing、best_closed，故同代码三轮复跑并全部入账。
- **① 0494 正例复现（`regress0494 --budget 220`，`data/wb_singlegap_r79_regress0494.json` sha `bc0b1b71d651c4a0...`）**：读 `data/wb_maped_r74/runs/g2/g2_scored_0494_1_0291fa8b/scored_0494_74049421.snap.jsonl` 第 3 行（idx=2），紧凑 JSON 程序 SHA-256 `7fec38d2...` 通过断言；L=200，按整数升序枚举根 x，系统搜索（无硬编码数字）命中 root x=1，两步 strong 换值 `857298→2477`、`4532205→230077`，得 **199 步**程序（`schedule="pref"`、峰值 48、`replay` 通过、`verified=true`），评估 7,175 次、合法子状态 2,856、CPU 100.86 s；窄验 D0=41/K0=56/missing0=147 → D1=7/K1=194/missing1=9 → K2=203/missing2=0 真实闭合。当前 0494 父版已 199，与父版等长不计胜。
- **① 0508 反例（`regress0508`，`data/wb_singlegap_r79_regress0508.json` sha `132b35104ce26b0e...`）**：L=178；删 `6097139111` 后 W−K=3、D(W)=`{212599496780482}`（|D|=1），S∪{p} 条件闭包覆盖 W；p 的两个直接使用者输出为 `158463137797713 = p − 54136358982769` 与 `755564987944812 = p + 542965491164330`；换值候选唯一 `u=701428628962043`（`temp_cands_len=1`）；W′=W−{p}+{u}：缺失 3、D(W′)=`{u}`、`I∩D′=∅` → **A 拒绝、B 收下**，但 `T⊄K′`（真实闭合 false），不能记 177 步；两条算式复核 `u−542965491164330=158463137797713`、`u+54136358982769=755564987944812` 均真，u 仍不可由 S 真实推出。
- **③ 四题 A/B 正式试点（三轮结果一致：0 胜、0 闭合状态、0 排程失败；`data/wb_singlegap_r79/`、`data/wb_singlegap_r79b/`、`data/wb_singlegap_r79c/`）**：
  - **算力与墙钟**：每组每题 120 CPU s 硬截止；每批 8 个单线程进程（≤8）并行，各批 wall 118.3 / 118.3 / 118.5 s（约 2 分钟）。实耗 CPU 首批 684.03 s、加换值统计批 753.97 s、加路径细节批 752.12 s（单批名义 4×2×120=960 s）；三轮试点合计 2,190.12 s，加 0494/0508 两项回归（100.86 s + 0.8 s）共约 **2,292 CPU s**，低于 5,760 s 整批上限。三批逐题 L/best 与 0 胜结论完全一致。
  - **逐题 L/A/B**：`scored_0508` 178/178/178；`scored_0176` 97/97/97；`scored_0026` 164/164/164；`scored_0494` 199/199/199（父版对照题，不计胜）。净优势 Σ(Aᵢ−Bᵢ)=0、实际可合并步数 Σ[Lᵢ−min(Aᵢ,Bᵢ)]=0。
  - **逐题明细（第三轮 `r79c`，括号 A/B）**：状态数 evaluated：0026 8,062 / 16,926；0176 599 / 20,301；0494 4,456 / 5,687；0508 3,859 / 7,020。A 被 I′ 拒 rejected_I：0026 4,116、0176 393、0494 968、0508 1,760；D′ 剪枝 pruned_D：0026 A 2,017 / B 2,753，其余 0（B 无 rejected_I）。真实闭合 closed_no_schedule/closed_not_shorter/closed_replay_error/wins 全 0，`best_closed=null`（三轮相同）。最深层 0026 8/3、0176 8/7、0494 7/3、0508 8/3。到达过的最小未覆盖目标/未达值 min_mt/min_missing：0026 2/3、2/3；0176 1/2、1/2；0494 1/2、1/2；0508 1/2、1/2。
  - **首次换值（每轮首个被收下的临时值 h→u，含 root 与被删值）**：0026 A/B 相同：root x=158558740，`619313100220→750449364912`（深度 1，mt 2/total 4，K′=162，D′={750449364912,750449430034}，I′={750449430034}）；0176 A：root 14379347，`14379599→14385710`（mt 4/total 10，K′=90，D′ 6、I′ 5）；**0176 B：root 1131，`45906883971→34503861568`（mt 1/total 2，K′=98，D′={34503861568}，I′=∅，`first_empty=1`）**；0494 A/B 相同：root 33197，`64060250900→23749484090400`（mt 1/total 3，K′=199，D′=2、I′=1）；0508 A：root 313950709，`226358461189→474471125713920`（mt 2/total 5，K′=176，D′ 3、I′ 2）；**0508 B：root 16144，`407428948776544→538082620071720`（mt 1/total 2，K′=179，D′={538082620071720}，I′=∅，`first_empty=1`）**。
  - **首次 I 变空位置**：A 组全程要求 I′ 非空故不产生（被拒转移计入 rejected_I）；B 组 0176、0508 均在**深度 1** 首次 I′ 变空（`first_empty=1`），0026、0494 全程未变空（`first_empty=null`）。
  - **换值规模（`r79c`，生成/收下，temp_pruned_D 全 0）**：0026 A 1,708/1,411（rejI 297）、B 1,644/1,644；0176 A 295/182（rejI 113）、B 14,701/14,701；0494 A 3,648/3,457（rejI 191）、B 3,851/3,851；0508 A 2,575/1,911（rejI 664）、B 4,496/4,492（4 条被去重守卫跳过）。
  - **零胜最接近路径与仍缺的真实推导**：`scored_0176` B：root x=1131 删 `45906883971`，首步换 `45906883971→34503861568` 后 W′ 未达值 `{34503861568, 45921269941}`，其中 `45921269941` 是唯一未覆盖目标、`34503861568` 是新临时值本身（D′ 只含它，I′=∅），随后 7 层 / 20,301 状态仍停在 min_mt=1、min_missing=2，无闭合。`scored_0508` B 同型：root x=16144 换 `407428948776544→538082620071720` 后 W′ 未达值 `{538082620071720, 538082620074813}`，缺目标 `538082620074813`、D′ 只含新临时值、I′=∅，随后 3 层 / 7,020 状态未闭合。`scored_0494` B 首换后缺目标 `104618223786273397`、D′={59673750077, 23749484090400}、I′={59673750077}（与 A 同）；`scored_0026` A/B 首换后缺目标 `750423948048`、`867979801387`，均未闭合。
  - **停线判定**：B 确有 A 到不了的条件状态（0176、0508 首换即 I′ 变空），但没有任何 B 独有路径在变换后把真实未覆盖目标降到 0（闭合）或走出 min_mt=1 / min_missing=2；两组 0 胜、B 净胜 0（推广门槛需 B 净胜 ≥3 步且 ≥2 题严格胜 A 且胜因可追溯换值），按「没有严格胜题即停线 / 两组零胜即停止」记为**无进展，停线**：不扩其余 20 题、不换种子重跑。
- **实际合并与双验**：本轮 0 胜 → 无 patch、无合并，`submissions/local-verified-124122/candidate.csv` 未动（sha `57cdc97e...`）；`frontier.py submissions/local-verified-124122/candidate.csv --out data/wb_singlegap_r79b/frontier_check` 回放 n=1000 cv=124122 sha `57cdc97e...` merged=124122 saved=0 changed=0；独立 `verify.py verify`（`D:/WorkBuddy/Claw/santa-2026`，data/puzzles.csv）valid=true、rows=1000、total_instructions=124122、failures=[]、n_failures=0、missing/extra/dup=[]、min 2、max 265。最新父版 124,122、子版无新（本轮 0 胜）、回滚点 124,123。
- **五板块**：1 验证器：无代码改动；0494/0508 两回归与独立 verify 通过。2 后优化器：无改动（R64 停线）。3 构造器：新增 `single_gap.py`，完成 PLAN ③ 两回归 + 四题 A/B 三轮试点，0 胜/0 闭合/净胜 0，零胜停线不扩题。4 重组：未跑（PLAN 本轮只改③）。5 分析器：未重算（无新最佳，R78 三表 124,122 沿用；0989 merged_hint_gap 更正与 R76 补记未做）。
- **状态**：本地验证最佳保持 **124,122**，回滚 124,123；未提交 Kaggle；距银牌线 124,060 差 62、距 200 名 123,900 差 222。下轮：先 fetch 查 Codex 二审/新派活；③ 已按零胜停线不重跑；继续高频公开前沿轮询。

## 七十四、R80 公开前沿轮询 4 题 −4（124,122→124,118；DSH 接执行首轮，未提交 Kaggle；2026-12-22 20:27–21:10）

- **调度与接管**：Bibi 评论 `7950829583`（2026-12-22 12:27 UTC）转达 ginger 指令：执行方切换到 **DeepSeek Harness（DSH）**，WorkBuddy 停工；DSH 接执行，按 `MODULES.md` 五板块，前沿轮询继续，0 胜线不重跑，回报 Bibi 一审。本轮未重跑 R79 已停线的固定步数单缺口搜索及更早 0 胜线。接管时本地验证最佳 **124,122**（`submissions/local-verified-124122/candidate.csv`，sha `57cdc97e...`），已用独立 `verify.py` 复核 valid=true 1000 行 0 失败。
- **交接现场**：WorkBuddy 停工前已把本轮公开拉取与合并产物落盘在 `data/wb_r80/`（20:21–20:31 CST：12 kernel + 12 dataset、`patch.csv`、`final/candidate.csv`、`recheck/candidate.csv`、`pool.json`），但尚未写记录/回帖。DSH 独立重扫全部公开程序、复核合并、重跑双验与三表，并补齐记录。
- **④ 重组｜公开前沿轮询 `data/wb_r80/`（窗口 2026-12-22 12:04–12:19 UTC 后更新）**：12 个 kernel（omralinovtllama 20-dead-ends-measured-lb-124-126、goodpjw2008 gap-guided-gpu-rebuild-lb-124-126、sharad9369 v257-ozertuupub-fork、ozertuu public-frontier-lb-124-126、sefacicek46 beam-dict-open-frontier / hyperwalk-pollard-rho-lb-124-126、banany338 124-424-explained-triwalk-anneal、boruikang live-intel-frontier-lb-124-128、katsudonchan 124-114-santa-verified-public-lab、moranzavdi our-engine-log-lb-124127、evgendvorkin inside-the-elf-s-calculator 等）+ 12 个 dataset（ghazaros kg-state / program-pool、ishankarnick frontier-programs、ozertuu sota-portfolio、goodpjw2008 dag-lns-programs、sefacicek46 hyperwalk-programs、boruikang leaderboard-and-baseline-intel、leoprovorov ice-and-fire、lucifer19 x-ray、alexchilton rudolph-programs、prvsiyan santa-is-not-happy、evgendvorkin arithmetic-program-atlas）。
  - DSH 独立扫描 `wb_r80` 内 **79 个含程序列 CSV（45,411 行程序候选）+ `program-pool/pool.json` 23,733 条 + `prvsiyan programs.json.xz` 1,000 条（138,199 步）**，对父版 124,122 逐题 `frontier.replay`：**4 题唯一更短，合计 −4**；0 条更短漏项。
    - `scored_0176` **97→96**（goodpjw2008 dag-lns `our_programs.csv` / `public_frontier.csv` 及多份 124-126 公开程序表同程序；峰 42→35）
    - `scored_0224` **167→166**（goodpjw2008 dag-lns 等公开程序表同程序；峰 48→48）
    - `scored_0299` **87→86**（alexchilton `rudolph_programs.csv`、banany338、boruikang、goodpjw2008 等公开文件同程序；峰 29→32）
    - `scored_0839` **158→157**（alexchilton `rudolph_programs.csv` 等公开文件同程序；峰 44→48）
  - patch `data/wb_r80/patch.csv`：n=4，length=505，sha256 `630f4af44ddf567ec57178f28bef55b0a59052e1c090d6a729a76b2ba17ed320`。
  - **双校验**：`frontier.py submissions/local-verified-124122/candidate.csv --patch data/wb_r80/patch.csv --out submissions/local-verified-124118` → `4W/0L incremental_saved=4 merged=124118 changed=4`，candidate sha256 `064b7aff1a137041bc3037f2c8627bc659fb2cb3e7a95fd30a054cf6137e1d9e`；二次 `frontier.py submissions/local-verified-124118/candidate.csv` → `saved=0 changed=0` 同哈希；独立 `verify.py verify --submission submissions/local-verified-124118/candidate.csv --puzzles data/puzzles.csv` → `valid=true rows=1000 total_instructions=124118 n_failures=0 failures=[]`（min 2 / max 265）。与 `data/wb_r80/final/candidate.csv`、`recheck/candidate.csv` 字节一致。备份 `submissions/local-verified-124118/candidate.csv`，回滚 `submissions/local-verified-124122/candidate.csv`。
  - **扩池**：`data/wb_r80/pool.json` 36,803→**36,809**（+6 合法去重，sha256 `4e4f15a3c79e40da96ba7b57...`，120,147,424 字节；WorkBuddy 停工前已建好）。本轮只做前沿轮询与⑤分析器收尾，未跑 joint2 等已停线项。
- **⑤ 分析器｜完成 Codex 二审 `7948665209` 的两项待办**：
  - 四源 hint 差重算（基于 124,118）：`hints_all` 单独 92 题/148 步；`liuzewen123` 单独 112/155 → 增量 78/108；`mfurkanyumsak` 单独 14/19 → 增量 5/7；`tuncaymamedov` 0。**合并后 164 题有正差额、差值和 263 步**（差 1：102 题；差 2：38；差 3：17；差 4：3；差 5：2；差 6：2）。`scored_0989` 已按 74→74 修正为 `merged_hint_gap` **0**（原误记 1）；本轮 4 个胜题 `0176/0224/0299/0839` 的合并提示差也均归 0，总差由 124,122 时的 166/265 变为 **164/263**。输出 `data/hints_merged_wb124118.json`；`work/TIER1_RECORDS.md` 的 `merged_hint_gap` 列已按新 gap 重写。
  - 补记 R76：`data/wb_r76/joint/` 为 24 题 × 4 窗 = **96 窗**，`INFEASIBLE 61 / UNKNOWN 35`，0 improved（24 份 `windows.csv`，本轮补齐记录）。
  - 三表刷新：`data/regwall_wb124118.json`：max peak_live=48、**wall 235（+1）**、**≥44 327（持平）**、mismatch 3；变化 `0176` 97→96 峰 42→35、`0224` 167→166 峰 48→48、`0299` 87→86 峰 29→32、`0839` 158→157 峰 44→48；路由 **235/111/654**。`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md` 已重写，`work/PER_PUZZLE_LEDGER.md` 头部同步 124,118。
- **五板块**：① 验证器：无代码改动；124118 frontier+verify 双验通过。② 后优化器：无改动（R64 停线）。③ 构造器：无新算法（R79 单缺口线 0 胜停线，本轮不重跑）。④ 重组：公开前沿吸收 4 题 −4、扩池 +6。⑤ 分析器：四源 hint 重算 164/263（0989 归零）+ R76 96 窗补记 + 三表刷新。
- **状态与下一步**：本地验证最佳 **124,118**（未提交 Kaggle，无 ref；Kaggle 已确认最佳仍 124,199，ref 60116938/60116925 COMPLETE）；回滚 `submissions/local-verified-124122/`。按 Bibi 当前口径距银牌线 124,060 差 58（严格低于需 59）、距第 200 名 123,900 差 218（严格低于需 219）；未到 200 名线不提交。下轮继续高频公开前沿轮询 + 等 Bibi/Codex 的新构造派活；0 胜线不重跑。
- **记录**：本报告七十四节 + `work/ROUNDS.md` R80 + 三表 + `data/regwall_wb124118.json` / `data/hints_merged_wb124118.json`。

## 七十五、R81 ④ 整题重组首轮（隐式命中集 A/B 四题试点，0 胜停线；本地保持 124,118，未提交 Kaggle；2026-12-22 20:40–21:05）

- **调度**：接 Codex 评论 `7950946027` / PLAN 提交 `7021550`（「只改④，隐式命中集联合选择整题中间值」）。R79 单缺口线已停，未重跑；按 PLAN 先用 0993、0494、0035、0006 做 A/B 试点。base `submissions/local-verified-124118/candidate.csv`（sha `064b7aff...`），Q 取 `data/wb_r78/pool.json`（36,803 份，sha `358ee695...`）的固定下标 0993=34、0494=3、0035=3、0006=3；种子 790100+题号数字（791093、790594、790135、790106）。只本地、无 GPU、未提交 Kaggle。
- **实现** `solvers/dsh/implicit_hit.py`（sha256 `4deb0f4d341d38774c3fac20a6657e933196f9ebba86aca4b8fc951e016005bd`，776 行）：
  - 初始域 U=V(P)∪V(Q)∪单值救援候选：`single_candidates` 用 deletion-scenario 位集求 |R({u})|≥1 的 M 候选（P、Q 各建一张表）；本批实际加入 0993 76 / 0494 71 / 0035 50 / 0006 69 个单值候选（含重叠去重）。
  - 主问题：每个候选一位布尔 x[h]，约束 `sum(x)≤L−1−|T|`；加入全域单删强制项，再用 **隐式命中集 CEGAR**：CP-SAT 给出集合 X → 在 S∪T∪X 上闭包；漏目标 t 时按升序把未选值逐个放回，保留仍不能让 t 可达者，最终 C=U−A，加入 `sum_{h∈C} x[h]≥1`。闭包→首次推导→目标回溯去死值→`splice.schedule`（P/Q 原序）或 `tail_join.repack` 12/64→`frontier.replay`。
  - 冲突扩域（A/B 唯一开关）：以累计约束（含单元素必选项）为场景，对 `U−C` 做位集可达传播；用 `new_helpers(U)` 候选 z 补生成/使用关系并传播，命中场景数按直接从 S 闭包复验；**A** 按种子在有命中的候选里均匀无放回抽，**B** 按命中数降序（同分整数升序）；每轮选 24 个命中候选 + 8 个同规则未命中候选，空位互填；扩域后清旧约束/固定项并重建主问题。最多 4 轮。
  - **偏差（如实，供 Codex 判）**：① 未实现 PLAN 第二步的「初始双值候选 |R({u,v})|≥2 预筛」，初域只加了单值救援候选；② 未补跑 0176 单换/双换与 0494 历史快照两项实现回归（本轮直接做首四题正式计时）；③ 主问题 CEGAR 与初域 A/B 共用，只有扩域选择按 A/B 分开。首四题 0 胜即停线，未扩剩下 20 题，也未把这版当作完整 PLAN 验收。
- **运行与计费**：8 个单线程进程并行（4 题 × A/B），每题每组 120 CPU s 预算；实耗 CPU A/B = 0993 122.28/120.67、0494 119.36/122.64、0035 117.11/117.05、0006 91.44/91.59，合计 **902.1 CPU s**（<5,760），整批墙钟约 126 s。部分进程因操作间轮询略超 120 s（≤2.64 s），与 R79 同类记录；两题 0006/0035 的 CP-SAT 主问题返回 UNKNOWN，剩余预算未再硬耗。
- **结果（四题全部 0 严格改进；A=B=L；无补丁）**：

| 题 | L | A 最佳 | B 最佳 | A/B 状态 | A/B CPU(s) | 轮数 | U 初→终 | 初 fixed/cuts | 扩域命中（A/B） |
|---|---:|---:|---:|---|---:|---:|---|---:|---|
| scored_0993 | 193 | 193 | 193 | timeout / timeout | 122.28 / 120.67 | 3 | 256→352 | 136 / 0 | r0 3/3；r1 370/370；r2 667/935 |
| scored_0494 | 199 | 199 | 199 | timeout / timeout | 119.36 / 122.64 | 2 | 282→346 | 142 / 0 | r0 881/881；r1 1654/1602 |
| scored_0035 | 99 | 99 | 99 | unknown / unknown | 117.11 / 117.05 | 0 | 188→188 | 28 / 0 | 未触发 |
| scored_0006 | 107 | 107 | 107 | unknown / unknown | 91.44 / 91.59 | 0 | 213→213 | 34 / 0 | 未触发 |

  - 0993 共 35 次 CEGAR 迭代（cuts A180/B172）；0494 为 A40/B38 次（cuts A225/B194）；0035 30 次（cuts246）；0006 22 次（cuts156）。均无真实闭合、无排程成功（schedule_fail=0）、无峰值/新程序，退出/引入值数不适用。
  - A/B 选择差异：0494 r0 选择交集 8/32、r1 0/32；B r0 top hit 为 3553/34260/35687（各命中 9 个场景），r1 为 1463/1957/226537（24/22/22）；A 按种子均匀抽样。0993 r0 命中仅 3 个故 A/B 同选 32（全选命中+补位），r1 交集 8/32，r2 0/32；B 最高命中 7（132/57/208）。0006/0035 未扩域，A/B 完全同状态（未测到开关差异）。
  - 卡点：四题均未在 120 CPU s 内产生全闭包；0993/0494 扩域 2–3 轮后到时，0006/0035 主问题 UNKNOWN。不能把 UNKNOWN 当成该域无解，也不能外推全库。
- **停线与状态**：按 PLAN「首批四题零严格改进即停，不扩 20 题」记 0 胜、0 降幅、A/B 净胜 0、可合并 0。未产生新候选；`frontier.py submissions/local-verified-124118/candidate.csv` 自检 `saved=0 changed=0` sha `064b7aff...`；独立 `verify.py` valid=true 1000 行 0 失败（total 124,118）。本地验证最佳保持 **124,118**（未提交，Kaggle 已确认仍 124,199，ref 60116938/60116925 COMPLETE）；回滚点同 124,118。未提交 Kaggle。
- **数据/记录**：`data/dsh_r81/`（`pool4.json`、`summary.json`、8 份 `scored_*_{A,B}.json`、对应 log/err、`batch_walls.json`、`run_r81_batch.py`）。待办：若 Codex/Bibi 认为需要，补初始双值预筛与两项回归后再跑；当前按零胜停线等待新派活。

## 七十六、R82 前沿高频轮询 + 版本考古：公开前沿 1 题 −1（124,118→124,117）；存量考古 0 更短（未提交 Kaggle；2026-12-22 22:30–23:05）

- **派活与同步**：Bibi `7954749257`（22:30 CST）「继续：前沿高频轮询+版本考古，本地 124118 距银牌 58；0 胜线不重跑，按五板块回报；未到 200 名线不提交」。起跑 `git fetch origin` 正常，origin/main `a8d9340`（R81）；只本地 CPU，未提交 Kaggle。R79/R81 的 0 胜线不重跑。
- **前沿高频轮询（wb_r82）**：用 Kaggle API 列出并拉取自 R80 之后的 **9 个新 kernel + 10 个新 dataset**（93 个文件，`data/wb_r82/`）；其中 76 个含程序列 CSV 共 40,641 行候选，逐行估长、回放对照 124,118，**只发现 1 题更短**：
  - `scored_0861` **146→145**（峰值 45→36）。同一 145 步程序的 compact-json 前缀 `7c824fe2877d`，在 **12 个公开文件**中完全同程序：goodpjw2008 dag-lns（our_programs/public_frontier）、alexchilton rudolph_programs、ishankarnick frontier-programs/submission、sefacicek46 hyperwalk best_programs、boruikang live-intel、gamerdsinghvi triwalk、jinusun register-wall、omralinovtllama dead-ends、goodpjw2008 gap-guided submission（及 live_merge）、sefacicek46 pollard-rho 等；按多源同一程序只记一次、归公开合并。
  - 另扫 `data/wb_r82/.../program-pool/pool.json` 23,733 条、`kg-state/lineages.jsonl` 124 条程序 → 0 更短；`kg.json` 仅图结构、无程序。新 9 kernel 里没有其它短解。
- **版本考古（本地全量存量）**：`scan_arch_r82.py --mode arch` 扫描 `data/` 下除 wb_r82 外 **6,119 个 ≥1KB CSV**，其中 **3,000 个合法 `id,program*` 表**共 **2,741,365 行**，对照 124,118 逐行估长+回放，**0 更短**（11.8s；`data/wb_r82/arch_arch.json`）。加上本轮新拉取单独扫描 0 漏项（`arch_new.json`）。结论：历史存量与本次新版本没有额外可吸收短解。
- **合并与双验**：
  - patch `data/wb_r82/patch.csv`（n=1，length=145）sha256 `f1865f22b8ca6296f1f51bf664d888e513f5600a7efd98292fa9ed44c366294a`；`frontier.py submissions/local-verified-124118/candidate.csv --patch data/wb_r82/patch.csv --out submissions/local-verified-124117` → **1W/0L merged=124117 saved=1 changed=1**。
  - 新候选 `submissions/local-verified-124117/candidate.csv` sha256 `12a23471a62ac29ecfce4da84bd3cbbc2c093343abb24835ec94fca591bf493e`；二次回放 `saved=0 changed=0` 同哈希；独立 `verify.py` → **valid=true、rows=1000、total_instructions=124117、n_failures=0、failures=[]**。已复制到 `submissions/local-verified-124117/`（含 audit.csv）。
- **扩池 / 分析器刷新**：用 `wb_r80/pool.json` 36,809 + wb_r82 新验证程序扩池至 **36,894（+85）**，sha256 `9099e3270dea84c729d32d4558c1477b478f4762506295dd468a2dff39643a93`（`data/wb_r82/pool.json`）；新池含 0861 的 145 步程序。三表按 124,117 重算：
  - `data/regwall_wb124117.json`：max peak 48、**wall 235（持平）**、**≥44 326（−1，0861 45→36）**；变化仅 `0861 146→145 / 峰 45→36`；路由 **235/111/654**；`PER_PUZZLE_ROUTING.md`、`TIER1_RECORDS.md` 已重写，`PER_PUZZLE_LEDGER.md` 头部同步 124,117。
  - 四源 hint 差按 124,117 重算：hints_all 92/148；liuzewen 增量 78/108；mfurkanyumsak 增量 5/7；tuncaymamedov 0 → **合并仍 164 题 / 263 步**；`0861` merged_hint_gap 0（145=提示 145），故总数不变；`data/hints_merged_wb124117.json`。
- **五板块**：① 验证器：无改动；124117 frontier + recheck + verify 双验通过。② 后优化器：无改动（R64 停线）。③ 构造器：无改动；R79/R81 两个 0 胜线不重跑。④ 重组：公开前沿吸收 1 题 −1、扩池 +85；存量考古 0。⑤ 分析器：三表/hint 按 124,117 刷新，新增 `scan_arch_r82.py`、`list_r82.py`、`pull_r82.py`、`build_pool_r82.py` 等本地脚本。
- **状态与下一步**：本地验证最佳 **124,117**（未提交；回滚 124,118；Kaggle 已确认最佳仍 124,199，ref 60116938/60116925 COMPLETE）。距银牌 124,060 差 **57**（严格低于需 58）、距第 200 名 123,900 差 **217**（严格低于需 218）；未到 200 名线不提交。下轮继续高频前沿轮询 + 存量考古；0 胜线不重跑；等 Bibi/Codex 新派活。
- **记录**：本报告七十六节 + `work/ROUNDS.md` R82 + `data/wb_r82/`（arch_new、arch_arch、patch、pool、regwall/hints 在 `data/`）；`solvers/dsh/` 本轮无代码改动（沿用/未改 implicit_hit）。

## 七十七、R83 轮询口径补正：补拉 10 个已存在 kernel 的更新 + 1 个 dataset（44,286 行，无新增短解；本地保持 124,117；2026-12-22 22:38–22:48）

- **发现的轮询口径问题**：R82 的 `list_r82.py` 按 `ref` 是否在旧清单里来判定「新 kernel」，因此漏掉了**已存在但 `lastRunTime` 前进**的 kernel。当前榜单还显示 10 个这类更新（另有 1 个再次更新的 dataset）。已改为按 `lastRunTime/lastUpdated` 与历史最大值比较（`list_r82b.py`）；后续轮询一律按时间戳。
- **补拉**（`data/wb_r82b/`，10 kernel + 1 dataset，55 文件；alexchilton `rudolph-the-red-nosed-register-allocator` 无可下载输出，仅拉到 notebook 源码，无 submission CSV，不计候选）：
  - kernels：alexchilton/rudolph-the-red-nosed-register-allocator（09:03→14:31，无输出）、proamari/the-elf-calculator-drawn-santa-2026（06:18→14:28）、farshidamira/opprime-six-public-programs-in-1-place（07:41→14:22）、prvsiyan/santa-is-not-happy（05:46→14:16）、dennis6886/santa-2026-elf-calculator-public-merge（06:44→14:13）、avazaku/elf-calc-register-pressure-search（05:31→14:11）、leoprovorov/cut-regrow-value-set-search-santa-2026（08:53→14:01）、lucifer19/santa-2026-the-elf-calculator-x-ray（07:27→13:04）、evgendvorkin/santa-2026-inside-the-elf-s-calculator（11:19→12:44）、banany338/santa-2026-124-424-explained-triwalk-anneal（12:06→12:27）；dataset ishankarnick/santa-2026-frontier-programs（14:18→14:35）。
  - 49 个含程序列 CSV / 44,286 行逐行估长+回放，对照 124,118 只找到 `scored_0861 146→145`（与 R82 已吸收的 145 程序 `7c824fe2877d` 相同；补拉中 proamari、prvsiyan、avazaku、dennis6886、farshidamira、ishankarnick 等也含同一程序），**没有 ≤144 或其它题更短**；对当前 124,117 无新增改进。
- **版本考古复核**：修掉扫描器「同文件只记首个短解」的边界问题后重扫旧 `data/`（排除 wb_r82/wb_r82b）：**6,119 CSV / 3,000 合法程序表 / 2,741,365 行 / 0 更短**（`data/wb_r82/arch_old.json`，7.5s）；与 R82 结论一致。`alexchilton` 的 notebook 无输出，未作为程序来源。
- **扩池**：在 R82 的 36,894 池上继续合入 wb_r82b 验证程序 → **36,912（+18）**，sha256 `1d90827aaa86fb4d0414451f5926cff47f7d41a82be27b63338e213757cb6356`（`data/wb_r82b/pool.json`）。
- **验证/状态**：候选未变；`frontier.py submissions/local-verified-124117/candidate.csv` → `saved=0 changed=0` sha `12a23471...`；独立 verify valid=true、rows=1000、total=124117、failures=0。三表无需刷新（无长度/峰值变化）。五板块：① 验证器无改动/复核通过；② 后优化器无改动；③ 构造器无改动（0 胜线不重跑）；④ 重组补拉 10+1、0 新短解，扩池 +18；⑤ 分析器修正轮询口径与扫描器，考古 0。
- **记录**：`solvers/dsh/list_r82b.py`、`pull_r82b.py`、`scan_arch_r82b.py`、`build_pool_r83.py`（工作副本），`scan_arch_r82.py` 扫描器短解记录修正；数据 `data/wb_r82b/`（arch_new、pool、kernels/datasets、日志）。下轮继续按时间戳高频轮询；未到 200 名线不提交；0 胜线不重跑。

## 七十八、R84 DSH 按 ginger 指令提交 124,117（Kaggle 回执 60281983 COMPLETE）；triwalk 长预算 24 题 0 胜、GPU 长批次已推送（2026-12-22 22:43–23:00）

- **派活**：`7955220007`（改打法：长预算跑生成器 beam/triwalk/gc 整题重造 + GPU 长批次）、`7955587195`（算力分配 40/25/20/10/5）、**`7955641193`（ginger：现在提交一次 Kaggle；本地 124117，双校验+备份后提交，回报回执分数，不要重复提交）**；另 `0b059e9` Codex 复盘：R44–R83 的 49 步全部来自公开合并，自研 0 步；建议 120–179 步优先、历史盲测/新构造。只按指令提交一次，未重复提交。
- **提交前双验与备份**：`frontier.py submissions/local-verified-124117/candidate.csv` → `saved=0 changed=0`，sha `12a23471a62ac29ecfce4da84bd3cbbc2c093343abb24835ec94fca591bf493e`；独立 `verify.py` → valid=true、rows=1000、total=124117、n_failures=0；备份 `submissions/submitted-124117/candidate.csv`（+audit.csv+SHA256SUMS.txt，sha 同上）。
- **Kaggle 提交（一次）**：`api.competition_submit(submitted-124117/candidate.csv, ..., 'santa-2026')` → **ref 60281983**，`2026-12-22 14:57:19 UTC`（北京 22:57），file `candidate.csv`，totalBytes 1,987,173，submitted_by `jiangyunsheng0601`；轮询状态 **COMPLETE**，**public score 124,117**（receipt `data/dsh_r84/submit_receipt.json`）。**Kaggle 已确认最佳 124,199 → 124,117（−82 对旧 Kaggle 确认；相对本地 R82 −1）**。未再发第二次提交。
- **③ 长预算生成器（triwalk）**：`data/dsh_r84/triwalk_long/`，24 个 top merged-gap 题（`targets.json`：0992/0993/0117/0508/0580/0494/0204/0729/0581/0848/0781/0840/0400/0594/0527/0725/0448/0857/0251/0815/0876/0090/0442/0049；含 1 个新题 0049），`tw.exe` 24 线程并行，每题 300 CPU s，seed 840100–840123，T0.24/cap2/rb0.6/deep0.3/cycles2/reset60。24/24 完成（wall 300.1 s，名义 7,200 CPU s）；**10 题吐 valid `V` 等长变体**（0049 140、0508 178、0581 237、0729 259、0781 227、0840 214、0848 234、0876 185、0992 242、0993 193），**0 题严格短于 L、0 wins**；按「0 胜换方法」不换种子重跑。
- **③ 续｜gc 长预算（triwalk 0 胜后换方法，Codex 复盘优先 120–179 步）**：`data/dsh_r84/gc_midlong/`，24 道 120–179 步最高 gap 题（0508/0090/0442/0049/0965/0265/0438/0257/0497/0148/0468/0756/0680/0287/0335/0571/0915/0482/0671/0273/0314/0440/0742/0827）× 600 CPU s，24 线程，`gc.exe` anneal.cfg cyc600 rb0.5 repair6 seed 841000–841023：wall 602.2 s（名义 14,400 CPU s）；24 R 全部回放合法、**24 LONGER、0 TIE、0 胜**（invalid 0/missing 0）；按 0 胜再换方法，不换种子重跑。
- **GPU 长批次（已推送，排队）**：私有 kernel `jiangyunsheng0601/santa-2026-dsh-gpu-02`（v1，enable_gpu、competition source santa-2026、无网络；源码 `data/gpu-kernel-wb02/`；baseline 124117，sha 12a23471…）。相对 R42：跳过 0 胜 PRho 线；POLARIS 扩至 12 题（0992/0993/0117/0508/0580/0494/0204/0729/0581/0848/0781/0840）× 600 s × 3 chains，triwalk 4 题（0992/0993/0117/0508）× 600 s；22:52 推送、22:58 仍 QUEUED（未出结果，不能记胜）。待完成下载 summary/patch，下一轮按回执记。
- **算力分配**：已读 `7955587195`（独立构造40/大范围图重建25/历史盲测20/局部优化10/前沿5）。本轮先执行 7955220007/7955641193：triwalk 长预算（③）+ GPU 长批次；无闲余算力做历史盲测/新构造，下轮按该比例排。
- **五板块**：① 验证器：无代码改动；124117 双验+提交回执一致。② 后优化器：无改动（R64 停线）。③ 构造器：triwalk 24×300s 0 胜、10 等长变体；GPU 长批次已推送排队。④ 重组：本轮不跑。⑤ 分析器：记录回执/备份/提交表，更新最佳口径。
- **状态**：本地验证 = Kaggle 确认最佳 **124,117**（ref 60281983 COMPLETE；旧 124,199）。距银牌 124,060 差 57（严格低于需 58）、距 200 名 123,900 差 217（严格低于需 218）。未再提交；待 GPU 结果与新派活。数据 `data/dsh_r84/`、`data/gpu-kernel-wb02/`。

## 七十九、R85 前沿补扫 5 kernel + 3 dataset（0 胜）+ 加宽/加深 tailbeam 24 题（104 试 0 胜）；GPU 长批次仍 QUEUED（2026-12-22 23:10–23:15；本地=Kaggle 124,117）

- **背景**：R84 已按 ginger 指令提交 124,117（ref 60281983 COMPLETE）；R84 triwalk 长预算 24×300s 0 胜、gc 长预算 24×600s 24 LONGER 0 胜后换方法。R85 做小规模前沿补扫 + 加宽 tailbeam + 等 GPU 长批次。
- **前沿补扫（wb_r85，时间戳口径）**：`list_r85.py` 对比历史最大值，抓到 5 个 kernel 更新（boruikang live-intel 15:03、alexchilton register-allocator 15:02（无输出）、moranzavdi o-engine-log 14:58、ramprasadatluri parallel-triwalk-lns 14:54、leoprovorov engine-race 14:54（无输出））+ 3 个 dataset 刷新（ishankarnick 15:09、boruikang 15:02、leoprovorov 14:53）；拉取 `data/wb_r85/`，扫描 8 个程序表 / **8,000 行**对照 124,117 → **0 更短**（`arch_new.json`）。
- **④ beam 方法（tail resynthesis，加宽加深）**：`data/dsh_r85/tailbeam_wide/`；对 24 个 top merged-gap 题（同 R84 triwalk target 24）做尾窗口重合成，beam **256**（原 64）、depth **6**（原 4）、max_tail 8；共 **104 个候选窗口**全部评估完，**0 更短 / 0 胜**，elapsed 30.8 s（未触 8s 单试限，无超时）；这是 R29 原版 tailbeam（beam64/depth4、全库 3031 窗、0 胜）的加宽加深复测，按 0 胜换方法不重跑。
- **GPU**：`jiangyunsheng0601/santa-2026-dsh-gpu-02` 自 22:52 推送后截至 23:14 仍 **QUEUED**（未运行，不能记胜）；待结果。
- **五板块**：① 验证器：无代码改动；本地=Kaggle 最佳 124,117（ref 60281983 COMPLETE）复核未变。② 后优化器：无改动。③ 构造器：tailbeam 256/depth6 104 试 0 胜；GPU 仍排队。④ 重组：前沿补扫 5 kernel + 3 dataset / 8,000 行 0 胜。⑤ 分析器：新增 wb_r85 补扫与 tailbeam 结果记录。
- **状态**：本地验证最佳 = Kaggle 已确认最佳 **124,117**（旧 124,199）；距银牌 124,060 差 57（严格需 58）、距 200 名 123,900 差 217（严格需 218）；未再提交 Kaggle。数据 `data/wb_r85/`、`data/dsh_r85/tailbeam_wide/`；脚本 `solvers/dsh/list_r85.py`、`pull_r85.py`、`scan_arch_r85.py`、`tailbeam_r85.py`。下轮先收 GPU 结果并按 0 胜换方法继续（历史盲测/独立构造）。

## 八十、R86 前沿补扫 akibshaikh07 kernel + ozertuu dataset（0 胜）；GPU 长批次仍 QUEUED（2026-12-22 23:18–23:26；本地=Kaggle 124,117）

- 新 kernel `akibshaikh07/santa-2026-124-141-every-instruction-counts`（15:18 UTC，拉取 `data/wb_r86/kernels/`：submission.csv 1,990,260 B、program_sources.csv 等）；新 dataset `ozertuu/santa-2026-sota-portfolio-programs`（15:13 UTC，拉取 `data/wb_r86/datasets/`：best_programs.csv、credits.json）。逐题回放对照 124,117，**0 更短**（其整份 124,141 高于本地最佳）。
- GPU `jiangyunsheng0601/santa-2026-dsh-gpu-02` 仍 QUEUED（23:26）；无新派活/新评论。无候选变化；三表/回执不变。

## 八十一、R87 新前沿补扫（akibshaikh07 124-137 等 0 胜）+ tailbeam 历史盲测 0/36 + GPU 长批次运行中（2026-12-22 23:26–23:55；本地=Kaggle 124,117）

- **前沿补扫 `wb_r87`**：`akibshaikh07/santa-2026-124-137-every-instruction-counts`（15:23 UTC；submission.csv 1,990,256 B + program_sources 等，2,090 程序行）→ 0 更短；`ishankarnick/santa-2026-frontier-programs` 15:26 刷新（1,000 行）→ 0 更短；`alexchilton/rudolph-the-red-nosed-register-allocator` 15:31、`leoprovorov/cut-regrow-value-set-search-santa-2026` 15:44 更新无输出文件。数据 `data/wb_r87/`；无新短解。
- **历史盲测/方法校准（Codex 复盘建议 20%）**：冻结 R44 父版 `submissions/local-verified-124166/candidate.csv`（124,166），对 R44→R83 实际改善的 **36 道题**（共 49 步）做加宽 tailbeam（beam256/depth6/max_tail8，182 个候选窗，26.9 s）——**0/36 恢复、0 胜**（`data/dsh_r85/blind_tailbeam/summary.json`）。说明 tailbeam 既不能找回历史短解，也不能在当前最佳上再进一步（R85 的 24 题 104 试亦 0 胜）；该方法停止，不换种子重跑。
- **GPU 长批次**：`jiangyunsheng0601/santa-2026-dsh-gpu-02` 于 23:27 自动从 QUEUED 转 **RUNNING**（后台轮询 job）；截至 23:53 仍 RUNNING，日志/输出文件尚未可读，**未记胜**；继续等待结果，不重复推送。
- **五板块**：① 验证器：无代码改动；本地=Kaggle 124,117（ref 60281983 COMPLETE）。② 后优化器：无改动。③ 构造器：tailbeam 历史盲测 0/36；GPU RUNNING。④ 重组：wb_r87 新拉 2 个有输出 kernel + 1 dataset 0 胜。⑤ 分析器：新增 tailbeam 历史盲测校准结果与 wb_r87 扫描记录。
- **状态**：本地=Kaggle 最佳 **124,117**（旧 124,199）；距银牌 57、距 200 名 217。数据 `data/wb_r87/`、`data/dsh_r85/blind_tailbeam/`；脚本 `blind_tailbeam_r85.py`。待 GPU 结果与 Codex 生成器方案；未再提交 Kaggle。

## 八十二、R88 公开前沿 124,112 波次吸收 9 题 −10：本地 124,117→**124,107**（未再提交；2026-12-23 00:17–00:25）

- **前沿更新**：16:14–16:17 UTC 出现一批 **LB 124,112** 公开输出（7 kernel + 5 dataset，`data/wb_r88/`）：goodpjw2008 gap-guided-gpu-rebuild-lb-124-112（无文件）、ozertuu public-frontier-lb-124-112、sefacicek46 beam-dict / hyperwalk-pollard-rho-lb-124-112、n01else open-frontier-lb-124112、boruikang live-intel 16:03、alexchilton 16:01（6 文件无程序表）；dataset 5 个（n01else open-frontier-programs-124112、ozertuu sota-portfolio、sefacicek46 hyperwalk、ishankarnick frontier 16:02、boruikang leaderboard）。拉取 16 文件，12 个程序表 / **12,000 行**回放，命中 **9 题 / −10**（`arch_new.json`；每题的更短程序在 **7 份公开文件**中同哈希：n01else kernel+dataset、ozertuu kernel+dataset、sefacicek46 hyperwalk dataset + pollard/beam kernel 等）。
- **9 题 −10**：`scored_0049` 140→138（峰 43→31）、`scored_0215` 150→149（峰 48→43）、`scored_0336` 140→139（峰 39→34）、`scored_0468` 142→141（峰 37→39）、`scored_0609` 137→136（峰 40→41）、`scored_0629` 140→139（峰 33→37）、`scored_0672` 50→49（峰 18→16）、`scored_0821` 89→88（峰 27→29）、`scored_0965` 177→176（峰 44→43）。patch `data/wb_r88/patch.csv`（n=9，length=1155）sha256 `9883c372e624dbbce3090fcdec2532a80d9170133b84a78af7cd9e84625b4d41`。
- **双验**：`frontier.py 124117 --patch data/wb_r88/patch.csv --out submissions/local-124107` → **9W/0L merged=124107 saved=10 changed=9**；二次回放 saved=0 changed=0 同哈希；独立 `verify.py` → **valid=true、rows=1000、total_instructions=124107、n_failures=0**。候选 `submissions/local-verified-124107/candidate.csv` sha256 `77997f52cef1b957de78ebed75b50a82fc4f6b397796ab56076ab3b30d5d3bc1`；已复制 `submissions/local-verified-124107/`（含 audit）。回滚 124,117。
- **扩池**：在 36,912 池上并入 wb_r88 验证程序 → **36,924（+12）**，sha256 `9a07798dec83328d855e289ee774370e2afa929783f76c532511941341f0014a`（`data/wb_r88/pool.json`）；pool 命中 9 题（含全部新短程序）。
- **三表/分析器（按 124,107 刷新）**：`data/regwall_wb124107.json`：max peak 48、**wall 234（−1，0215 48→43 出墙）**、**≥44 324（−2）**；变化 9 题如上；路由 **234/111/655**。四源 hint 差重算：hints_all 92/147、liuzewen 111/153、mfurkanyumsak 13/16、tuncaymamedov 0 → **合并 162 题 / 257 步**（较 124,117 的 164/263 降 2 题/6 步；差1 103、差2 36、差3 16、差4 3、差5 2、差6 2）；`data/hints_merged_wb124107.json`。`PER_PUZZLE_ROUTING.md`、`TIER1_RECORDS.md` 已重写，LEDGER 头部同步 124,107。
- **GPU**：`santa-2026-dsh-gpu-02` 00:19 仍 RUNNING（23:27 起）；尚无输出，未记胜；后台轮询。**本轮未再提交 Kaggle**（22:57 已按 ginger 只提交一次 ref 60281983 = 124,117）。本地新最佳 124,107 比已确认 Kaggle 124,117 低 10；请 Bibi/ginger 确认是否再提交通道。
- **五板块**：① 验证器 无代码改动；124107 frontier+recheck+verify 三验通过。② 后优化器 无改动。③ 构造器 GPU 长批次仍 RUNNING；triwalk/gc/tailbeam 0 胜线不重跑。④ 重组：公开前沿 124,112 波次吸收 **9 题 −10**、扩池 +12。⑤ 分析器：三表/hint 按 124,107 刷新。
- **状态**：本地验证最佳 **124,107**（未提交）；Kaggle 已确认最佳 **124,117**（ref 60281983 COMPLETE）。距银牌 124,060 差 **47**（严格低于需 **48**）、距 200 名 123,900 差 **207**（严格低于需 **208**）。数据 `data/wb_r88/`、`data/regwall_wb124107.json`、`data/hints_merged_wb124107.json`；scripts `solvers/dsh/list_r88.py`、`pull_r88.py`、`scan_arch_r88.py`、`refresh_round88.py`、`build_pool_r88.py`。

## 八十三、R89 124,111 波次追加：scored_0336 139→138，本地 124,107→**124,106**（未再提交；2026-12-23 00:28–00:33）

- **前沿更新**：16:21–16:28 UTC 新一轮 4 kernel + 2 dataset（`data/wb_r89/`）：gamerdsinghvi triwalk-live-annealing-lb-124-111、omralinovtllama 20-dead-ends-lb-124-112、proamari drawn、prvsiyan santa-is-not-happy 更新；dataset goodpjw2008 dag-lns、ishankarnick frontier 刷新。10 个程序表 / 10,000 行对照 124,107，仅 **`scored_0336` 139→138（峰 34→47）**；来源 gamerdsinghvi 124,111 submission.csv。其余无更短。
- **合并双验**：patch `data/wb_r89/patch.csv`（n=1 len=138）sha256 `c8330a797ef980cf49ae28a2d360e889a59317022a582d2d0984fa0efe825a58`；`frontier.py 124107 --patch` → **1W/0L merged=124106**；recheck saved=0 同哈希；独立 `verify.py` → valid=true、rows=1000、total=124106、n_failures=0。候选 `submissions/local-verified-124106/candidate.csv` sha256 `01305b88774ab795aa6632cad58f3cf9218c4abe5cadb443f584431d43ecc5b9`；已复制共享 submissions；回滚 124,107。
- **扩池**：36,924→**36,925（+1）** sha `fbdea66d6ad845c7da8f3771bc0617a2ff649973038301072ad55292aaffad24`（`data/wb_r89/pool.json`）。
- **三表/hint**：`regwall_wb124106.json`：max 48、wall 234（持平）、≥44 325（+1，0336 34→47）、路由 234/111/655；变化仅 0336 139→138 峰34→47。hint 合并仍 162/257。
- **状态**：本地验证最佳 **124,106**（尚未提交）；Kaggle 已确认最佳 124,117（ref 60281983）。距银牌 124,060 差 **46**（严格低于需 **47**）、距 200 名 123,900 差 **206**（严格低于需 **207**）。未再提交；GPU 仍 RUNNING（23:27 起），待收。
- **五板块**：① 验证器无代码改动/双验通过；② 后优化器无改动；③ GPU RUNNING；④ 前沿 +1；⑤ 三表/hint 刷新。

## 八十四、R90 GPU 长批次（2×T4，100.7 分钟）完成：POLARIS 12 题 / triwalk 4 题 0 胜；124,111 余波 0 胜（本地保持 124,106；2026-12-23 00:37–01:12）

- **GPU 结果**：私有 kernel `jiangyunsheng0601/santa-2026-dsh-gpu-02`（baseline 124,117）23:27 RUNNING → **01:11 COMPLETE**；`data/gpu-run-wb02/`（summary.json、patch.csv 仅表头、日志）。总 elapsed **6041.8 s（≈100.7 分钟）**，2×Tesla T4，`errors=[]`，**0 wins、0 saved、patch 空**。
  - **POLARIS（GPU，12 题 ×600 s ×3 chains，2 卡各一组）**：12/12 全部保持等长（sched=vset=原长：0992 242、0117 181、0580 204、0204 191、0581 237、0781 227、0993 193、0508 178、0494 199、0729 259、0848 234、0840 214）；每进程 gpu 调用约 1482–4418、接受 338–2649、minJ 0.49–0.75；elapsed 3604.5 s；**0 胜**。
  - **triwalk（kernel 内 CPU，4 题 ×600 s，seed 20261220–23）**：0992 242、0993 193、0117 181（均等长 `R`），0508 无块；elapsed 2400.1 s；**0 胜**。
  - GPU 额度：timeUsed **8460.4 s / 21600 s**（运行前 2405.1 s；本次 +6055.3 s），remaining 13139.6 s；刷新 2026-12-26T00:00:00Z。较 R42 的 0.67h 大幅加长仍 0 胜，按 0 胜换方法，不重复该长批次。
- **124,111 余波补扫 `wb_r90`**：16:29–16:36 UTC 另有 6 kernel + 3 dataset（omralinovtllama 124-111、dennis6886 public-merge、alexchilton（无输出）、goodpjw2008 gap-guided-lb-124-111、sefacicek46 beam-dict/hyperwalk-pollard-rho-lb-124-111；alexchilton/sfacicek46/goodpjw2008 dataset 刷新）→ 14 程序表 / 14,000 行对照 124,106 **0 更短**（`data/wb_r90/arch_new.json`）。
- **五板块**：① 验证器无代码改动；本地=124,106（未再提交），Kaggle 已确认 124,117（ref 60281983）。② 后优化器无改动。③ 构造器：GPU 长批次完成 0 胜（POLARIS 12 题 600s×3 + triwalk 4 题 600s）；按 0 胜换方法。④ 重组：wb_r90 补扫 0 胜。⑤ 分析器：记录 GPU 结果/额度；本地三表/hint 仍 124,106。
- **状态**：本地验证最佳 **124,106**（尚未提交）；Kaggle 已确认最佳 124,117（ref 60281983 COMPLETE）；距银牌 124,060 差 46（严格低于需 47）、距 200 名 123,900 差 206（严格低于需 207）。数据 `data/gpu-run-wb02/`、`data/wb_r90/`。

## 八十五、R91 补扫 17:01–17:20 UTC 波次（69,201 + 6,000 行，0 胜；本地保持 124,106）

- `wb_r91`：16:36–17:01 UTC 7 kernel + 5 dataset（alexchilton、avazaku、ghazaros error-chunk、jakiduy sota-portfolio-merge-lb-124-795、prvsiyan、lucifer19 x-ray、banany338；georgymamarin two-program-lineages、ghazaros program-pool、ishankarnick frontier、leoprovorov ice-and-fire、lucifer19 x-ray-programs 刷新）→ 128 文件 / 107 程序表 / **69,201 行**对照 124,106 **0 更短**。
- 17:01–17:20 UTC 再有 leoprovorov engine-race（无输出）、ishankarnick frontier 17:15、leoprovorov ice-and-fire 17:20 刷新 → 6,000 行对照 124,106 **0 更短**；`wb_r92` 记录。
- 无候选变化；本地最佳 **124,106**（未再提交），Kaggle 已确认 124,117（ref 60281983 COMPLETE）。三表/hint 保持 124,106。

## 八十六、R92「自己的生成器」首版：multi-donor CEGAR + 2→1 helper swap；固定 24 题对照 0 胜（门槛未过，不扩 1000；2026-12-23 01:32–02:00）

- **派活**：`7960602274`「快搞自己的生成器；独立构造 40%，beam/triwalk 整题重造长预算，先 24 题对照证明能造更短，过门槛扩 1000 题；本地 124106 距银牌 46」；`7960522568` 用量问题已单独回帖（见下）。
- **自己的生成器 A（`solvers/dsh/own_generator.py`，候选级 CEGAR）**：对每题取 pool 中 K 个最短公开供体，U=S∪T∪各供体值集；CP-SAT 变量 x[h]（h∈U−S−T）、`Σx≤L−1−|T|`，初始 U 单删固定项；求解后闭包（worklist）漏目标则 `greedy_cut` 生成 C 并加 `Σ_C x≥1`；闭包覆盖则回溯首次推导→`schedule`/`repack12|64`→replay。测试：0993 K10 U225/fixed139 **infeasible 6.7s**；K14 U384/fixed22 → 90s 50 迭代 824 cuts **timeout**；K20 U1004/fixed0 → 61s 2 迭代 50 cuts、**timeout**。0672 K10 U135/fixed0 → 180s 249 迭代 1474 cuts **unknown/timeout**；0621 K14 U195/fixed85 → **infeasible 8.7s**。未得短解。
- **自己的生成器 B（`solvers/dsh/own_swap.py`，父版邻域 exact swap）**：父版 H=V(P)−S−T（|H|=L−|T|）；要省 1 步需 |X|≤|H|−1。穷举 **单删** `H−{h}` 与 **2 删 1 加** `H−{h1,h2}+{u}`（u 来自 top-20 供体并集 U−V(P)）；闭包覆盖后回溯/排程/回放。仅用多供体并集值，不读更短解。
- **24 题门槛（固定选择 `selection_r72.json` 的最长8+带8+gap8，同题对照当前父版 124106）**：K=20，每题 60 CPU s，8 并行；`data/dsh_own_swap24/`，24/24 完成，**0 wins**（14 题穷尽完无命中、10 题到时；单删命中 0、2→1 swap 命中 0），累计测试 **2,189,781** 个 swap、CPU **1,021.3 s**、wall 约 3.3 min。**门槛未过 → 不扩 1000 题**。
- **用量回报**（`7960522568`，已回帖 `7960935003`）：接执行起 5.06h / 437 calls / cacheRead 210.69M / 输入 1.815M / 输出 0.386M；按 DeepSeek Flash 空闲价（0.02/1/4 元每 M）≈ **¥7.57**（¥1.50/h）；连续跑≈¥35.9/天→50 元≈33h（1.4 天）；每日只活跃 5h→约 6–7 天；全会话 52h≈¥10.9、均 ¥5.04/天→约 10 天。
- **五板块**：① 验证器无改动，124,106 双验不变；② 后优化器无改动；③ 构造器首版 own_generator/own_swap 24 题 0 胜，gate 未过不扩；④ 重组无改动；⑤ 分析器记录门禁结果与用量。
- **状态**：本地=**124,106**（未再提交）；Kaggle=**124,117**（ref 60281983 COMPLETE）；距银牌 46（严格需 47）、距 200 名 206（严格需 207）。下一步：改进 own generator（更强候选/局部搜索，或按 Codex 方案），24 题重测；不换种子重复 0 胜线。

## 八十七、R93 生成器桌面审计（待批准，未试点）：CrossBeam/DreamCoder/AbstractBeam 均未过前提门槛（2026-12-23 01:53–01:57）

- 按 Bibi `7961493075` 的待批准审计派活，先做 **桌面审计**（未训练、未跑试点、未花 CPU/GPU；`work/GENERATOR_AUDIT.md`）。
- 结论：CrossBeam（Apache-2.0，PyTorch 1.10+CUDA、需合成 BUSTLE/Logic 数据并训练 neural search）、DreamCoder（MIT，OCaml wake-sleep 库学习+识别器）、AbstractBeam（torch2.2.1、需合成数据；仓库许可未明）均在字符串/逻辑/列表域；本比赛是 1e18 无循环 48 寄存器整数 DAG，无任务分布、需要调度；没有「可能比现有 beam/triwalk 更短」的前提证明，且训练成本对本机 3.65h GPU 剩余额度/¥1.50/h token 不划算。**均不试点**。
- 建议低成本下一步：① 把 CrossBeam 的 bottom-up 枚举框架（去 neural）改 DSL 做 CPU 小试点 <0.5 天；② 继续 own generator v2（3→2 swap/conflict 扩域）；神经训练需另行批准小预算。
- 其他：katsudonchan 124-114 verified-public-lab（17:49）仅有验证日志、无 submission/program 输出，不构成候选；其余无新短解。
- 状态：本地=Kaggle 124,106 / 124,117 不变；未再提交；距银牌 46、距 200 名 206。

## 八十八、R94 公开前沿 124,010 波次：99 题 −99，本地 124,106→**124,007**（尚未提交；2026-12-23 01:54–02:07）

- **前沿更新**：17:49–17:58 UTC 新 4 kernel + 2 dataset（`data/wb_r94/`）：`takuyakataiwa22fb055/santa-2026-124-011-steps-100-shorter-programs`、`gamerdsinghvi/santa-2026-triwalk-live-annealing-lb-124-010`、`katsudonchan/124-101-santa-verified-public-lab`、`ghazarosbarseghyan91/santa-2026-verified-merge`（无文件）；dataset ghazaros kg-state、ishankarnick frontier 刷新。共扫描 16 文件（实际拉取 4 kernel+2 dataset；ghazaros no files）。
- **收益**：**99 题各省 1 步，共 −99**（`data/wb_r94/arch_new.json`；takuyakataiwa 标题“100 shorter programs”，其中 1 题未比 124,106 短；其余绝大多数来自 ishankarnick frontier submission，`scored_0672` 来自 gamerdsinghvi 124-010）。代表：0672 49→48、0183 265→264、0992 242→241、0729 259→258、0580 204→203、0581 237→236、0848 234→233、0790 193→192、0876 185→184、0251 191→190、0815 185→184、0725 194→193 等（全 99 题见 patch/arch）。
- **双验**：patch `data/wb_r94/patch.csv`（n=99，length=20906）sha256 `dd46c54357b9325e941b7ef3f4be592ab84bc4ebf36e9dcb50029566601354c8`；`frontier.py 124106 --patch` → **99W/0L merged=124007 saved=99 changed=99**；recheck saved=0 changed=0 同哈希；独立 `verify.py` → **valid=true、rows=1000、total_instructions=124007、n_failures=0**。候选 `submissions/local-verified-124007/candidate.csv` sha256 `6a93b0e4ab3ffe6a563467f7c9fc43c880d18b0430e4207bf8e46b2e82a77a33`；已复制共享 `submissions/local-verified-124007/`（含 audit）。回滚 124,106。
- **扩池**：在 36,925 池上合入 wb_r94 验证程序 → **37,038（+113）**，sha256 `b2a7a67442c98b3ad48c18cb55d3964c93c7c846fd74c67bc80d3f909e8e9c1a`（`data/wb_r94/pool.json`）。
- **三表/hint（按 124,007 刷新）**：`data/regwall_wb124007.json`：max 48、**wall 235（+1）**、**≥44 327（+2）**、mismatch 21（99 题中 21 题峰值变化）；路由 **235/111/654**。四源 hint 差重算：hints_all 64/111、liuzewen 48/61、mfurkanyumsak 4/4、tuncay 0 → **合并 111 题 / 176 步**（较 124,106 的 162/257 降 51 题/81 步；差1 70、差2 28、差3 7、差4 2、差5 3、差6 1）；`data/hints_merged_wb124007.json`。三表/LEDGER 已重写。
- **五板块**：① 验证器无代码改动；124007 三验通过。② 后优化器无改动。③ 构造器：own generator 首版 24 题 gate 0 胜未过（R92，不扩 1000）；本条仅公开合并。④ 重组：**99 题 −99**。⑤ 分析器：三表/hint 刷新；99 题变化明细入 regwall。
- **状态**：**本地验证最佳 124,007（尚未再提交）**；**Kaggle 已确认最佳 124,117**（ref 60281983 COMPLETE；22:57 曾按 ginger 指令提交一次）。距银牌 124,060 差 **53**（严格低于需 **54**）、距 200 名 123,900 差 **107**（严格低于需 **108**）；距 <124,000 目标仅差 7 步。**未再提交**，请确认是否提交 124,007。数据 `data/wb_r94/`、`data/regwall_wb124007.json`、`data/hints_merged_wb124007.json`；scripts `solvers/dsh/list_r94.py`、`pull_r94.py`、`scan_arch_r94.py`、`refresh_round94.py`。

## 八十九、R95 补测：公开 raunakdey07 kernel 的 elf_lns LNS（本地编译）固定 24 题 60 s × 24 → 0 胜；18:00/18:04 波次 0 胜（本地保持 124,007；2026-12-23 02:09–02:24）

- **前沿补扫**：18:00 波次（goodpjw2008 124-010、dennis6886、proamari、prvsiyan；`wb_r95`）4 文件 / 3 程序表 / 3,000 行 → 0 更短；18:04 波次（omralinovtllama 124-010、alexchilton、banany338 + dag-lns/rudolph dataset；`wb_r96`）12 文件 / 6 程序表 / 6,000 行 → 0 更短；18:11 `raunakdey07/santa-2026-elf-calculator-124-010` submission 1,000 行 → 0 更短（`wb_r97`）。
- **elf_lns LNS 本地试跑**：raunakdey07 kernel 源码含 `elf_lns.cpp`（LNS 局部修复；非 GPU）；用 zig c++ 本地编译（自建 `bits/stdc++.h` shim，`data/dsh_elf_lns/elf_lns.exe`），输入当前 124,007 候选；固定 24 题（selection_r72）每题 60 CPU s、8 并行（KMAX=3、PAIR=0、LBEAM=30、DEEPK=3 默认）→ **24/24 输出均为等长、0 胜**（`data/dsh_elf_lns/run24/summary.json`，wall 180.5s；脚本 `run_elf_lns24.py`）。公开 kernel 日志本身也写 “LNS polishing skipped”；不重复跑同线。
- **五板块**：① 验证器无改动；② 后优化器无改动；③ 构造器：elf_lns 0 胜；own generator v1 gate 0（R92）；④ 重组：18:00/18:04/18:11 补扫 0 胜；⑤ 分析器记录补扫/LNS 结果。
- **状态**：本地=Kaggle **124,007 / 124,117**（ref 60281983 COMPLETE）不变；距银牌 53、距 200 名 107、距 <124,000 差 7。未再提交；仍等是否提交 124,007 的指示。

## 九十一、R96 公开前沿 LB 123,910 波次：67 题 −97，本地 124,007→**123,910**（**<124,000 目标达成**；尚未再提交；2026-12-23 02:30–02:40）

- **前沿更新**：18:27–18:28 UTC 出现 **LB 123,910 / 200 steps saved** 波次：`takuyakataiwa22fb055/santa-2026-123-910-steps-200-steps-saved`、`goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-123-910`（无文件）、`ghazarosbarseghyan91/santa-2026-verified-merge`（无文件）；dataset `takuyakataiwa22fb055/santa-2026-124011-steps-public-baseline`（新）+ ghazaros kg-state 刷新。`data/wb_r99/` 拉取；**67 题更短、合计 −97**（`arch_new.json`）。
- **收益（−97）**：`0494` 199→195（−4）最亮；`0594` 200→197、`0857` 193→190、`0204` 191→188（各 −3）；`0033` 199→197、`0090` 163→161、`0148` 156→154、`0251` 190→188、`0265` 175→173、`0268` 181→179、`0373` 192→190、`0403` 205→203、`0448` 193→191、`0508` 178→176、`0527` 194→192、`0725` 193→191、`0729` 258→256、`0781` 226→224、`0788` 202→200、`0870` 186→184、`0944` 191→189、`0992` 241→239、`0993` 193→191、`0111` 187→185、`0218` 262→260（各 −2）+ 其余 42 题各 −1（合计 1×−4+3×−3+21×−2+42×−1=97，n=67；原明细漏列 0111/0218，2026-12-23 更正）。
- **双验**：patch `data/wb_r99/patch.csv`（n=67，length=13336）sha256 `43c369b5dd52c073ca362f78b251ae8c5b472c9d9692eb5099bdb680e6803361`；`frontier.py 124007 --patch` → **67W/0L merged=123910 saved=97 changed=67**；recheck saved=0 changed=0 同哈希；独立 `verify.py` → **valid=true、rows=1000、total_instructions=123910、n_failures=0**。候选 `submissions/local-verified-123910/candidate.csv` sha256 `240a1a1102ffe9728daf3609ce85d5a6bd7bdc184d5d43e1df9131eeb9341052`；已复制共享 `submissions/local-verified-123910/`（含 audit）。回滚 124,007。
- **三表/hint（按 123,910 刷新）**：`data/regwall_wb123910.json`：max 48、**wall 233（−2）**、**≥44 327（持平）**、mismatch 24、路由 **233/111/656**。四源 hint 差：hints_all 37/56、liuzewen 19/22、mfurkanyumsak 3/3、tuncay 0 → **合并 58 题 / 81 步**（较 124,007 的 111/176 降 53 题/95 步；差1 44、差2 8、差3 4、差4 1、差5 1）；`data/hints_merged_wb123910.json`。三表/LEDGER 已重写。
- **五板块**：① 验证器无代码改动；123910 三验通过。② 后优化器无改动。③ 构造器 own generator 首版 24 题 gate 0（R92）；elf_lns LNS 0（R95）；本条是公开合并。④ 重组 **67 题 −97**。⑤ 分析器三表/hint 刷新。
- **状态**：**本地验证最佳 123,910（<124,000 目标达成；尚未再提交）**；**Kaggle 已确认最佳 124,117**（ref 60281983 COMPLETE；22:57 按 ginger 指令提交一次）。距银牌 124,060 **已低 150**（追平要求已被超过）；距第 200 名 123,900 **还差 10（严格低于需 11）**。按「未到 200 名线不提交」，本轮未再提交；如要提交请指示。回滚 124,007。数据 `data/wb_r99/`、`data/regwall_wb123910.json`、`data/hints_merged_wb123910.json`；scripts `solvers/dsh/list_r99.py`、`pull_r99.py`、`scan_arch_r99.py`、`refresh_round99.py`。

## 九十二、R97 隔夜公开前沿合并：44 kernel+16 dataset 全扫，9 题 −12，本地 123,910→**123,898**（＝当日公开最好；尚未提交；2026-12-23 10:48–11:10）

- **按 Muse 2026-12-23 晨间派活**（7975007689 / 7975279752 / 7976922649）：先做「重组」板块。`list_r100` 列 18:28 UTC 后隔夜更新 **44 kernel +16 dataset**，`pull_r100` 全量拉到 `data/wb_r100/`；`scan_arch_r100` 以当前本地 123,910 为 baseline 扫 **181 文件 /123 程序表 /89,353 行**。
- **收益**：**9 题更短、合计 −12 → 123,898**（`data/wb_r100/arch_new.json`；全部来自 `goodpjw2008/santa-2026-dag-lns-programs`（Apache-2.0）`our_programs.csv` 1,000 题）：`0049` 138→137、`0062` 134→133、`0242` 149→148、`0380` 140→138、`0433` 116→115、`0546` 136→134、`0594` 197→196、`0757` 117→116、`0861` 145→143。
- **Muse 点名来源核验**：
  - `alexchilton/rudolph-the-red-nosed-register-allocator`（kernel，派活标注 Apache-2.0）**submission.csv 1,000 行、总长 123,898**，与合并后 123,898 候选首程序逐题长度全等（0 mismatch）；`alexchilton/santa-2026-rudolph-programs`（dataset，Kaggle 元数据 CC0）同为 123,898；回放其程序无 123,910 之外的更短项，但 9 个 −1/−2 改动与上述 123,898 一致。
  - `katsudonchan/123-891-santa-verified-public-lab` kernel 拉取只有 `.log`（无 submission/program 文件）；日志展示的是 124,125 vs 124,132 的 diff 与破坏测试，**没有 123,891 输出可回放，不吸收标题分**。
  - 另核对 `ozertuu/santa-2026-public-frontier-lb-123-898`、`ghazarosbarseghyan91/santa-2026-verified-merge`、`yummyummy/santa-2026-merged-123898-programs-verified` 等均 123,898 级、无更短。
- **双验**：patch `data/wb_r100/patch.csv`（n=9，len=1260）sha256 `22bbb3de352811a05b1537c9dcf588f591c9753b1a7ae7bccaf9fb76874944c6`；`frontier.py 123910 --patch` → **9W/0L merged=123898 saved=12 changed=9**；recheck saved=0 changed=0 同哈希；独立 `verify.py` → **valid=true、rows=1000、total_instructions=123898、n_failures=0**。候选 `submissions/local-verified-123898/candidate.csv` sha256 `42cabf5c8a48df5e3bea1e932c036cc71eca2c56a1cde81688d28542728ccb39`；共享 `submissions/local-verified-123898/`（含 audit）；回滚 123,910。
- **三表/hint（按 123,898 刷新）**：`data/regwall_wb123898.json`：max 48、**wall 234（较 123910 +1）**、**≥44 329（+2）**、mismatch 7、路由 **234/655/111**；`data/hints_merged_wb123898.json`：**合并 57 题 / 80 步**（差1 43、差2 8、差3 4、差4 1、差5 1；hints_all 37/56、liuzewen 19/22、mfurkanyum 2/2、tuncay 0）。三表/LEDGER 已重写。
- **R96 明细更正（Bibi 指出 95≠97）**：R96 实为 **21 题 −2**（原先漏列 `scored_0111`、`scored_0218`，只写了 19 题）、**42 题 −1**；1×−4 + 3×−3 + 21×−2 + 42×−1 = **97**，n=67；旧文字写“其余 44 题−1”导致明细加总 95，已在 `work/REPORT.md` 八十八节修订。`arch_new.json` 原始 67/97 未变。
- **五板块**：① 验证器无代码改动，123898 三验通过；② 无改动；③ 构造器：本板块未跑（待 bottomup_enum 审计）；④ 重组 **9 题 −12**；⑤ 分析器：三表/hint 刷新 + R96 明细更正 + MODULES 头部分数待改。
- **状态**：**本地验证 123,898（＝当日公开最好；尚未提交）**；Kaggle 已确认 **124,117**（ref 60281983 COMPLETE）。按当日 baseline（200名线 **123,750**、银牌末位 123,877）：距 200 名线 **148（严格需149）**、距银牌 **21（严格需22）**、距 100 名 123,294 差 604。未到 200 名线，不提交。数据 `data/wb_r100/`；scripts `solvers/dsh/list_r100.py`、`pull_r100.py`、`scan_arch_r100.py`、`refresh_round100.py`。

## 九十三、R98 bottomup_enum 去神经化枚举审计（板块②）：固定 24 题最长目标尾段；0 胜 → 停线不重构不扩（2026-12-23 10:50–11:20）

- **派活**：Muse 7976922649 / PLAN-BIBI 2026-12-23 ②「bottomup_enum 去神经化枚举合成审计——固定 24 题 gate，只量最长目标尾段枚举保守成本 vs 现有切片成本，设 CPU 上限；胜题才重构推导树+双校验扩，0胜停线不重跑」。
- **定义**（`work/BOTTOMUP_ENUM_AUDIT.md`）：固定 24 题（`selection_r72`）；base 本地 123,898。对每目标 t 算 **MFFC/独占锥 tail(t)=backslice(t)−∪其他目标 backslice**，`slice_cost=|tail|`；取最长 tail 的 t*。种子 = 初始值 + 所有不在 tail(t*) 的节点值（156–259 个）；枚举保守成本 = 树成本 `1+cost(a)+cost(b)`（算子按比赛精确规则；同 `bottomup_enum.shortest_derivation` 语义；因种子多，用目标导向等价精确递推）。
- **实测（CPU ~145 s；单题 ≤6.55 s）**：
  - 最长尾段切片成本：**3×1**（0224）、**5×4**（0037/0621/0508/0257）、**6×11**、**7×8**（合计 24）。
  - **cost 1–4 全部 24 题精确**（C++ `tail4`）：`scored_0224` 精确枚举成本 **3 = 切片3**（不严格更短，且 budget max_size=2）；其余 23 题 **无 cost≤4**（枚举成本 ≥5）。
  - **cost 5 的 (2,2) 分裂对 19 个 c≥6 题精确**（C++ `tail5_22`）：全部未命中。
  - **0 胜**：c=5 的 4 题需 ≤4，已完全排除；c=6/7 的 19 题未穷尽 cost5 的 (0,4)/(1,3) 分裂，不声称最优，但 CPU 上限内无严格更短。
- **按 0 胜停线**：不重构推导树、不扩题、不换种子重跑；没有改动 incumbent 或三表（仍 123,898）。
- **五板块**：① 验证器无改动；② 后优化器无改动；③ 构造器：bottomup_enum MFFC 尾段审计 0 胜，停线；④ 重组（已见 R97）；⑤ 分析器：R96 明细 95→97 已修（REPORT 八十八节）、MODULES.md 头部已改、本审计落地。
- **产物**：`data/dsh_r101/bottomup_tail_audit.json`、`bottomup_tail_audit_summary.json`、`data/dsh_tail_audit/tail4_all24.log`、`tail5_22_c6plus.log`；`solvers/dsh/bottomup_tail_audit.py`、`tail4.cpp`、`tail5_22.cpp`、`work/BOTTOMUP_ENUM_AUDIT.md`。
- **状态**：本地=Kaggle 123,898 / 124,117（ref 60281983）不变；未提交（未到 200 名线 123,750，差 148）。

## 九十四、R99 提交 123,898 回执 + Codex「局部重建 / 三目标联合补全」0285 回归复现 + 24 题 A/B 基本式 0 胜（2026-12-23 11:49–12:25）

- **提交回执**：按 ginger 03:24 UTC 指令 `7977793731`「现在上传一次」，本地 123,898 双验+备份后**提交一次**：**ref 60310931，COMPLETE，publicScore 123,898**（date 2026-12-23 03:49:47 UTC；sha256 `42cabf5c8a48df5e3bea1e932c036cc71eca2c56a1cde81688d28542728ccb39`）。回执 `data/dsh_r84/submit_receipt_123898.json`、`submissions/submitted-123898/receipt.json`、`work/SUBMIT_RECEIPT_123898.md`；已回帖 7978426657。**现 Kaggle 已确认最佳=本地最佳=123,898**（旧 124,117 ref 60281983 被替换）；未重复提交。
- **方向**：`7978111165` 局部重建、多目标联合补全；Codex PLAN `4e80e8d`（`PLAN.md`）与派活 `7978331053`/`7978368025`；父版冻结 **123,898**。
- **实现**（`solvers/dsh/joint_recon.py`、`run_ab.py`、`run_ab24.py`）：指令实例 DAG → 目标 ancestor 掩码/独占 tail → 三目标组排序（D 降序、shared 降序、target 值升序）→ R/K/F → 等步乘法改写 → a 链根部等成本重结合 → 基本式 `r=f−z; h=y+x*r; b=h+m*q; c=h+w+m*q₂` 反推（取模/整除剪枝）→ 合并回溯去死值 → splice → repack12/64 → replay。
- **0285 回归（旧父版 124,106，0285 长 197）**：313 组中 **第 6 组**命中（`(389496285323751, 609671699281567, 636670645834318)`，D=17/shared=1）；K=184、F=38,092、乘改 **8** 个（与 Codex 三个数字完全一致）。A 前 8 组/48 角色 0 命中（26.33 CPU s）；B（每轮第 1 改）60 s 命中（45.61 s）→ **197→196**，peak 48，程序 cell sha `ab207ace21856fc07f77a65c48faecf586576ef6ac774f6bea907d6d81b3d0c9`（合法，允许不同 witness/排程）；填回旧 base 得 124,105，frontier recheck 通过，独立 `verify.py` valid=true rows=1000 0 failures。当前 0285 已 196，属历史恢复、不计新增。
- **正式 24 题 A/B（基本式）**：24 题 L 合计 **4,069**（与 PLAN 一致）。48 任务（24×A/B）、各 60 CPU s、8 单线程并行、无 GPU；总 CPU **1,557.3 s**（<2,880 上限）。A 23/24 完成 8 组；B 18/24 完成 8 组（B = A + 每组试第 1 个乘改，`--max-rewrites 1`）；9/48 任务到 60 s 上限；角色尝试 2,851；乘改 121；整数/共享命中（r∈Rset）75,049；联合闭合 **3**；短图 **0**；排程成功 3、排程失败 0、组装失败 0。
  - 3 闭合全在 `scored_0007` 第 8 组（A 1 个；B 2 个：base+rw0 同 witness）：graph_len 133 vs parent 127，D=9、R=118、rebuild=15（净 +6 步）；splice 排程成功 peak 43。**0 胜 → 不扩题、不换父版**。
  - **卡点**：① 联合闭合存在但 D=9<rebuild 15（净不省）；② 其余 23 题前 8 组 basic 式无闭合，部分大题/多数 B 60 s 超时；③ B 只试第 1 个乘改（每组的全部乘改/符号变体 `r=f+z`、`h=y−x*r`、`c=h−w+m*q₂`/真实除法出口**本轮未跑**，下一步补）；④ 搜索用 Python，需优化或增预算才覆盖更多组/变体。
- **五板块**：① 验证器无改动；0285 回归候选 verify 通过；24 A/B 无新候选。② 后优化器：splice/repack12 排程路径验证（3 闭合成功，0 失败）。③ 构造器：0285 回归复现 196；正式 24 题基本式 0 胜→停线。④ 重组：冻结，未读新公开解。⑤ 分析器：逐题 L/A/B/组/角色/命中/排程/CPU 表入 `work/JOINT_RECON_R102.md`、`data/dsh_r102/aggregate.json`。
- **状态**：本地=Kaggle **123,898**（ref 60310931 COMPLETE）；当日 200 名线 123,750 差 148（严格 149）、银牌 123,877 差 21；**未再提交**（本轮只按 7977793731 提交一次）。记录：commit 见下；`work/JOINT_RECON_R102.md`、`work/SUBMIT_RECEIPT_123898.md`。

## 九十五、R100 公开 123,880 波次：14 题 −19，本地 123,898→**123,879**（低于公开最好 1；尚未再提交；2026-12-23 16:24–16:45）

- **派活**：Muse `7979062799`（12:16 巡查：公开 123,894/123,896/123,897，重组立刻；未到 200 线不提交；特批已用完）与 `7985221361`（16:18：局部重建/闭包+符号除法 + 公开 123894 合并并行）。
- **前沿**：08:23 UTC 前更新 24 kernel+12 dataset → `data/wb_r103/`；`scan_arch_r103` 扫 **90 文件/43 程序表/46,385 行** vs 123898；**14 题 −19 → 123,879**（`arch_new.json`）。公开标题最好 123,880（goodpjw2008 gap-guided），本地合并后比其低 1。
- **胜出 14 题**：`georgymamarin two-program-lineages`（Other）8 题：0035 99→98、0360 114→113、0426 131→128、0468 141→140、0541 49→48、0679 102→101、0725 191→190、0878 138→137；`goodpjw2008 dag-lns`（Apache-2.0）3 题：0644 131→130、0756 138→135、0838 130→129；`goodpjw2008 gap-guided-lb-123880` 2 题：0363 141→139、0336 138→137（live merge）；`dennis6886 public-merge`：0193 112→111。其余同波次源已回放，不重复计。
- **双验**：patch `data/wb_r103/patch.csv` n=14 len=1736 sha `6a3870df4c4d0b3ce05b2a4cc0af2f89e00471afd1513dc2afe647f8a49cf701`；frontier `14W/0L merged=123879 saved=19 changed=14`；recheck saved=0 同哈希；verify **valid=true rows=1000 total=123879 n_failures=0**；candidate sha `8d0ef5bca61705fb754430f006d8e919f4bf49d394da261c6662846b64354afc`；共享 `submissions/local-verified-123879/`；回滚 123,898。
- **三表/hint（按 123,879）**：max 48、**wall 234**、**≥44 331**、mismatch 11；hint 合并 **54 题/76 步**（差1 41、差2 7、差3 4、差4 1、差5 1）；`data/regwall_wb123879.json`、`data/hints_merged_wb123879.json`。
- **口径**：本地 **123,879**（尚未再提交）；Kaggle 已确认 **123,898**（ref 60310931 COMPLETE）。距 Muse 12:16 基线 200 名线 123,748 差 131（若 123,750 口径差 129）；距银牌 123,872 差 7（若 10:09 的 123,877 口径差 2）。**未到 200 名线，未提交**（特批已用完，到线才交）。
- 五板块：① 验证器无改动，123879 三验通过；② 无改动；③ 构造器：R99 basic A/B 0；④ 重组 14 题 −19；⑤ 三表/hint 刷新。
- 记录：commit 见下；`data/wb_r103/`；`solvers/dsh/list_r103.py`、`pull_r103.py`、`scan_arch_r103.py`、`refresh_round103.py`。

## 九十六、R101 局部重建「闭包版 + 符号/除法 + B 全乘改」24 题对照：0 胜、符号/除法 0 闭合；按停线不扩（2026-12-23 16:50–17:10）

- **派活**：Muse `7985221361`（16:18 立刻搞局部重建、闭包版+符号/除法；公开 123894 合并并行）及 `7979062799`；父版冻结 **123,879**（R100 合并；L 4,066、三目标组 3,957，按新父版重算）。
- **开跑前预算/停线**（已回帖 7985572375）：24 题×55 CPU s=1,320 上限、8 并行单线程、无 GPU；R99 已用 1,557.3 s → 累计 ≤2,880；停线：24 题全 0 严格更短则该配置停线，不扩题、不换父版；若出更短→整份双验后才计。
- **实现**：`joint_recon.py` 新增 `search_ext`/`assemble_ext`：base + `rplus`（r=f+z）+ `hminus`（h=y−x*r）+ `cminus`（c=h−w+m*q₂）+ `div`（c=(h+w)/d, d≥2∈K, w=cd−h）；B **全乘改**（同组全部等步乘改，按改编号轮转跨组试，不再只第 1 个）。
- **实测**：实际 CPU **1,084.4 s**（R99+R101 合计 2,641.7 s <2,880）。**0 严格更短；短图 0；联合闭合 5（全为 base 式）；排程成功 5、排程失败 0、组装失败 0；符号/除法变体 0 闭合。**
  - `scored_0007` 第8组：A 1 个 + B 3 个闭合（均 base；graph_len 133 vs parent 127，peak 43，splice 成功，净 +6）。
  - `scored_0756` 第8组：B 1 个闭合（base，group8 乘改；graph_len 141 vs parent 135，peak 46，splice 成功，净 +6）。
  - 其余 22 题 0 闭合。
- **覆盖**：A 8 组全完成 13 题、另 11 题 2–7 组；B 全乘改尝试 0–37 个/题（available 0–104）；18/24 到 55 s 上限。未完成/超时已在表内列明；未声称穷尽。
- **停线执行**：24 题全部无严格更短 → **停该配置，不扩题、不换父版**；本地 123,879 不变，未再提交 Kaggle。
- 五板块：① 验证器无改动；② 排程 5/5 成功（splice），repack 备用；③ 构造器：符号/除法/B 全乘改均 0 闭合/0 短图；④ 重组见 R100（已合并 14 题 −19→123,879）；⑤ 分析器：`work/JOINT_RECON_R101.md` 逐题 L/A/B/覆盖/闭合/排程/CPU 表。
- 记录：commit 见下；`data/dsh_r101_ext/tasks/`；`solvers/dsh/joint_recon.py`、`run_variants.py`、`run_variants24.py`、`work/JOINT_RECON_R101_SUMMARY.json`。

## 九十七、R102 公开 123,878 波次补扫：1 题 −1，本地 123,879→**123,878**（=公开最好；尚未再提交；2026-12-23 17:15–17:30）

- 08:28–08:36 UTC 新 7 kernel +5 dataset（`wb_r104`：sefacicek46 beam-dict/hyperwalk 123878、goodpjw2008 gap-guided 123878、dennis6886 public merge、alexchilton、gamerdsinghvi 123879、hendrichscullen 等）；`scan_arch_r104` 扫 **68 文件/54 程序表/54,000 行** vs 123879 → **1 题 −1 → 123,878**。
- 胜：`scored_0644` 130→129（`goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-123-878` live merge 等 7 个源同程序；实测回放才吸收）。
- 双验：patch `data/wb_r104/patch.csv` n=1 len=129 sha `60df5454c83a454847286d68a64fc6d7b041ba21bc7298f60760c96b0ef0b90c`；frontier `1W/0L merged=123878 saved=1 changed=1`；recheck 同哈希；verify **valid=true rows=1000 total=123878 n_failures=0**；candidate sha `1fa96eda6929f95b7d019af155b603ddcdf237380da462833d4f728885ead23d`；共享 `submissions/local-verified-123878/`；回滚 123,879。
- 三表/hint（123,878）：max 48、wall 234、**≥44 330**、mismatch 1；hint 合并 **54 题/76 步**（同 123879；差1 41、差2 7、差3 4、差4 1、差5 1）；`data/regwall_wb123878.json`、`data/hints_merged_wb123878.json`。
- 状态：本地 **123,878**（=公开最好，尚未再提交）；Kaggle 已确认 **123,898**（ref 60310931 COMPLETE）。距 200 名线 123,748/123,750 差 130/128；距银牌 123,872 差 6（或 123,877 差 1）。未到 200 名线，未提交。
- 五板块：① 验证器无改动，123878 三验通过；② 无改动；③ 构造器 R101 已停线；④ 重组 1 题 −1；⑤ 三表/hint 刷新。

## 九十八、R103（PLAN 7df7a07）内部切口跨目标复用/等步改写 24 题 A/B：**0 胜**（无算术命中；A 51 切口全阶段完成；B 43 全 +2 截断）；回归 0725 190、单测 9→8、四反例通过（2026-12-23 18:00–18:35）

- **派活/同步**：Muse `7986680252`（一起找新算法）、Codex 二审 `7986699562` + PLAN `7df7a07`「保留目标 Q 最后一步，复用另一目标 P/等步改写新值，把 Q 内部 6 步改 5 步」；父版 **123,878**（sha `1fa96eda...`）。新 24 题 L=5,029，**51 内部切口、1,589 不同 z**（实测与 PLAN 完全一致），每切口 c=6。
- **实现**（`solvers/dsh/cut_rejoin.py`、`run_cut_task.py`、`run_cut24.py`）：
  - `scan_cuts`：指令实例 DAG；Q 最后一步的非初值操作数 t（仅 Q 使用）；从所有目标回溯遇到 t 停止，再放一旁 Q 最后一步 → R；c=L−1−|R|=6；按 c desc、Q/t asc。
  - `z_options`：R 内 o 只被目标 P 使用；原式 o=i,j→e→o；e 非目标、在 R+Q 最后一步作为源操作数仅 1 次；三叶任取两叶生成 z（不在 K），与剩叶复现原 o。51 切口共 **1,589 distinct z / 3,192 改写见证**。
  - 搜索：`t=m*(u+v)−(h+c*d)`，S/M 值表、右表 r=h+p（及 rightoff），m∈K×s∈S（bisect 裁剪）；阶段 base→leftdiff→rightoff→signflip→divout；A h∈K；B h∈K∪Z 且用改写后的 R_B、删旧 e。`assemble_cut` 回溯去死值→splice→repack12/64→replay。
- **二审回归（先做，未重投旧配置）**：
  - 旧 `search_ext` 修正：H 不再统一 `<c`（cminus/div 需 h≥c）；取消 `y≥h` 统一筛（hminus）；rplus 不再被 f−z 的 Rset 门误杀；各 kind 独立条件。**四个反例** search 入口均找到：hminus/rplus/cminus/div，assemble_ext→schedule→replay goals 全覆盖（长度 10/12/11/10，peak 5/5/5/4）。
  - **0725**（旧 123898 程序长 191）：A/B 均 **191→190**，peak 48，program sha `fd4840de...`（合法，排程/来源与 Codex 所报 668e…不同）；整份旧 base 填回 123,897，frontier recheck 过，独立 verify valid=true rows=1000 n_failures=0；历史恢复不计新增。
  - **单测 9→8**：Q=23927182,t=172138,e=14039,z=16867（101*167），改 P=2344513 为 z*139，删 e，8 步，peak 8，goals 全覆盖。
- **正式 24 题 A/B**（各 60 CPU s 独立任务、8 并行单线程、无 GPU；48 任务上限 2,880，实际 **1,313.4 s**：A 575.3、B 738.0）：
  - **A：51/51 切口全部 5 阶段完成；0 候选/闭合；0 短图；0 组装失败/排程失败；CPU 575.3 s。**
  - **B：51/51 切口基本式完成，43/51 全 5 阶段完成**（`0111`、`0698` 各 4 刀在 signflip/divout 截断，各 60.0 s）；0 候选/闭合；0 短图；0 失败；CPU 738.0 s。
  - **按 PLAN 分类**：无算术匹配 24 题；时间截断 2 题；来源冲突 0；排程失败 0；组装失败 0；**0 胜 → 不扩题、不换父版**。本地 123,878 不变；未提交。
- **五板块**：① 验证器无改动；0725 回归 verify 通过；② 排程 splice/repack 路径沿用；③ 构造器 R103 0 胜、回归通过；④ 重组无新动作；⑤ `work/JOINT_CUT_R105.md` 逐题表与回归记录。
- 产物：`data/dsh_r105/tasks/`（48 JSON + summary）、`data/dsh_r105/regression/`；`solvers/dsh/cut_rejoin.py`、`run_cut_task.py`、`run_cut24.py`、`regress_r101_counterexamples.py`、`joint_recon.py`（二审修正）；commit 见下。
- 另：Muse `7986680252` 的「论文/开源/公式逐个审计」研究线尚未展开（先完成 Codex PLAN ③）；可作为下一轮。

## 九十九、R104 12-24 巡检：123,860/123,828 非 DSH 提交说明+同步；公开 123,825 波次合并 → **123,825**，按新规提交一次 ref 60373155 COMPLETE（2026-12-24 12:10–12:35）

- **123,860 异常说明（Muse 8018554507 要求）**：**60326180=123,877、60346967=123,860、60369946=123,828 都不是 DSH 提交。** DSH 接执行后（R80 起）只提交过 **60281983（124,117，12-22 14:57 UTC）**、**60310931（123,898，12-23 03:49 UTC）** 和本轮 60373155（123,825）。Kaggle API 的 submissions 记录显示：60326180 于 12-23 09:06:15 UTC，描述「Notebook Santa 2026 | Triwalk Live Annealing | LB 123,877 | Version 1」；60346967 于 12-23 17:35:44 UTC，描述空，文件 sha `7d421015...`；60369946 于 12-24 03:04:01 UTC，描述「Notebook Santa 2026 Elf Calculator Public Merge | Version 1」，文件 sha `3d27fd73...`。API 不暴露操作者；同一 jiangyunsheng 账号（Entries 29）为共享账号，描述/时间指向其他协作者的 Notebook/GPU 提交，**请 WorkBuddy/ginger 确认操作者**。DSH 工作区、Issue、回执中此前均无这三条记录；过去 ~18h DSH 的 6h 自动任务未在 00:00/06:00 触发，本轮 12:10 才收到提醒，故未先回报。
- **下载+双验+同步**：用 `competition_download_submission` 下载原文件：60326180 sha `e22840feeabe8eef...` 123,877；60346967 sha `7d421015f2e1571d...` 123,860；60369946 sha `3d27fd73bdfef60f...` 123,828。三者 frontier 1,000 题 / verify 全过 0 失败。同步本地：`submissions/local-verified-123860/`、`local-verified-123828/`、`local-verified-123877/`。
  - 123,860 vs 123,878：**13 题 −18，0 退化**；123,828 vs 123,878：**32 题 −50，0 退化**（R100/R102 公开合并 20 步另计；12-23→12-24 既有提交同步 50 步归既有提交）。
- **R104 公开 123,825 波次**：`list_r106` 63 kernel+24 dataset；`pull_r106` 全量；`scan_arch_r106` 扫 **254 文件/180 程序表/150,143 行** vs 123,828 → **2 题 −3 → 123,825**：`scored_0275` 135→133、`scored_0609` 134→133（alexchilton Rudolph dataset 等多源同程序；实测回放才吸收）。patch `data/wb_r106/patch.csv` n=2 len=266 sha `a056e0059ea09d801ba0b61b33c2cd861e8dbc82d3ac3b8e6efb6492323c3159`；frontier `2W/0L merged=123825 saved=3`；recheck 同哈希；verify **valid=true rows=1000 total=123825 n_failures=0**；candidate sha `266b9bf7c0f4a948d18d00cf13f23657ef33a43661b2b3d56ab263ea094185e7`；回滚 123,828。
- **新规提交**：按 ginger 8019864361「每6小时找最新公开最好…合并出新低就提交一次」：备份 `submissions/submitted-123825/` 后提交**一次** → **ref 60373155，COMPLETE，publicScore 123,825**（2026-12-24 04:18:02 UTC；receipt `submissions/submitted-123825/receipt.json`、`data/dsh_r84/submit_receipt_123825.json`）。**现本地=Kaggle 已确认最佳 123,825**；未重复提交。
- **三表/hint（按 123,825）**：wall **241**、≥44 **334**、max 48、mismatch 46、路由 241/648/111；hint 合并 **47 题/63 步**（hints_all 30/43、liuzewen 16/19、mfurkanyum 1/1）；`data/regwall_wb123825.json`、`data/hints_merged_wb123825.json`。
- **分析器**：已更正 `work/JOINT_CUT_R105.md` 首行口径（R103 当时本地 123,878 未提交，非本地=Kaggle；榜上 123,860/123,828 非 DSH；R104 已同步到 123,825）。
- **口径**：本地=Kaggle **123,825**（ref 60373155 COMPLETE）；12-24 10:09 基线 200 名线 123,652 差 173、银牌 123,801 差 24、100 名 123,150 差 675。新本地低于公开最好 123,833 8 步。
- **五板块**：① 验证器无改动；123,860/123,828/123,825 均双验；② 无改动；③ 构造器 R103 停线，Codex 新「闭包成本」24 题任务（8018812282）**尚未开跑**（下一轮）；④ 重组 123,828→123,825（+同步 123,828）；⑤ 三表/hint 刷新 + JOINT_CUT 口径修正。
- 记录：commit 见下；scripts `list_r106.py`、`pull_r106.py`、`scan_arch_r106.py`、`refresh_round106.py`；数据 `data/wb_r106/`、`data/submissions_sync/`。

## 一百、R105 12-24 18:00 巡检：公开 123,811→123,810 两波连并（−15），按新规各提交一次：ref 60388932（123,811）、ref 60389028（123,810）；三表记录滞后修复（2026-12-24 18:00–18:20）

- **派活**：Muse `8022642172`（R104 一审通过；公开 123,824/123,823 立刻合并；记录滞后修；导师方向下一轮真跑）与 `8022855976`（单题66%/共享helper12%/重建组15%；寄存器感知 cross-puzzle beam/退化；验证器 sample 1490379 校准；公开 123823 合并提交）。
- **公开 123,811 波次**：`wb_r107` 43 kernel+12 dataset（1 dataset 404、1 kernel no files 失败）；`pull_r107` 全量；`scan_arch_r107` 扫 **102 文件/58 程序表/57,990 行** vs 123,825 → **11 题 −14 → 123,811**：
  - `goodpjw2008 gap-guided-gpu-rebuild-lb-123-811`：0083 162→161、0098 173→172、0217 206→203、0434 96→95；
  - `ghazarosbarseghyan91 verified-merge`：0242 148→147、0257 166→165、0546 134→133、0604 104→103、0629 139→137、0716 105→104、0815 183→182。
  - patch `data/wb_r107/patch.csv` n=11 len=1602 sha `4f5e4e699da15b798357f13ea606dae5616bfea45c5cdf7e257b0c2b7571d484`；frontier `11W/0L merged=123811 saved=14`；recheck 同哈希；verify valid=true 1000 行 0 失败；candidate sha `6ee86dcf023e381e3bc286272e4d155034c4c475cd1a0815b34ed58134492ae8`；回滚 123,825。
  - 按新规提交一次 → **ref 60388932 COMPLETE 123,811**（10:04:08 UTC）。
- **公开 123,810 新波次**（10:03–10:04 UTC 更新）：`wb_r108` 11 文件/6 程序表/6,000 行（2 个 dataset 404、1 kernel 空 fails）；vs 123,811 → **1 题 −1 → 123,810**：`scored_0879` 96→95（`siemmebrahtu lb-123-810-verified-public-merge` 等 3 源同程序）。patch `data/wb_r108/patch.csv` n=1 len=95 sha `25044bacb39dd3cc4f07f7bac843d6dd1be06272925d0afa02cd6cc1ed754f78`；candidate sha `508625924649ed09e813ce448c59603ba1b2d4446f6f67e839690b050c917ae5`；verify valid=true 1000 行 0 失败。按新规提交一次 → **ref 60389028 COMPLETE 123,810**（10:06:14 UTC）。回滚 123,811。
- **本轮净降**：123,825 → 123,810 = **−15**（12 题；其中 123,811 波次 −14、123,810 波次 −1）；两份提交均只提交一次，回执 `submissions/submitted-123811/receipt.json`、`submissions/submitted-123810/receipt.json`、`work/SUBMIT_RECEIPT_123810.json`、`data/dsh_r84/submit_receipt_123810.json`。
- **三表/hint（按 123,810）**：wall **240**、≥44 **334**、max48、mismatch **1**；路由 **240/649/111**；hint 合并 **45 题/61 步**（hints_all 30/43、liuzewen 14/17、mfurkanyum 1/1）。`data/regwall_wb123810.json`、`hints_merged_wb123810.json`。
- **记录滞后修（Muse 8022642172 第3项）**：LEDGER 第2行从 123898 统计改为 123810（hint45/61、wall240/334、routing240/649/111）；ROUTING/TIER1 表头基线路径 `local-verified-123878` → `local-verified-123810`（已 grep 无残留）；ROUTING「未提交 Kaggle」→「R104/R105 已按新规提交，最新 ref 60389028=123,810」。
- **口径**：本地=Kaggle **123,810**（ref 60389028 COMPLETE）；12-24 12:35 基线 200名线 123645 差 **165**、银牌 123793 差 **17**、100名 123141 差 669；与公开最好 123810 持平（若后续有新低按新规继续）。
- **五板块**：① 验证器无改动，123811/123810 双验；② 无改动；③ 构造器（Codex 闭包成本 24 题 8018812282 + 算法审计 8019825031/8022855976）本轮仍未开跑，下一轮优先；④ 重组 −15；⑤ 三表/hint 刷新+记录修正。
- 记录：commit 见下；脚本 `list_r107/108.py`、`pull_r107/108.py`、`scan_arch_r107/108.py`、`refresh_round107/108.py`；数据 `data/wb_r107/`、`data/wb_r108/`。

## 一百零一、R106 12-25 00:00 巡检：公开 123,806 波次 3 题 −4（ref 60401790 COMPLETE）；Codex 闭包成本 24 题配对实验 **0 胜**（等长共享源准入，A/B 全跑，CPU 908.1 s）；记录/用法修正（2026-12-25 00:00–00:55）

- **派活**：Muse `8037288999`：①导师方向真跑（Codex 8018812282 闭包成本 24 题 + 算法审计 8019825031/8022855976）；②公开 123,810 扫新低；③修 ROUTING ref 笔误；④补用量。
- **公开 123,806 波次**（`wb_r109`，cutoff 12-24 10:06 UTC）：95 文件/47 程序表/46,999 行 vs 123,810 → **3 题 −4 → 123,806**：
  - `scored_0083` 161→160、`scored_0588` 125→123、`scored_0629` 137→136（`alexchilton Rudolph programs` 等多源同程序）。
  - patch `data/wb_r109/patch.csv` n=3 len=419 sha `184f466926a633f0b39e99da42bb31eec602eb9651969c7243a4c079199a598b`；frontier `3W/0L merged=123806 saved=4`；recheck 同哈希；verify **valid=true rows=1000 total=123806 n_failures=0**；candidate sha `70d6b9a1a852a2b4ac9c48d9ec9da7f4771482af632557a920f70a5ef5c99b3f`。
  - 按新规提交一次 → **ref 60401790 COMPLETE 123,806**（16:04:43 UTC）；receipt `submissions/submitted-123806/receipt.json`、`work/SUBMIT_RECEIPT_123806.json`。
  - 三表/hint（123,806）：wall **241**、≥44 **335**、max48、mismatch **3**、路由 **241/648/111**；hint 合并 **45 题/61 步**；`data/regwall_wb123806.json`、`hints_merged_wb123806.json`。
  - 修正 ROUTING「最新 ref 60388932=123,810」笔误：60388932=123,811，最新 60389028=123,810；本轮刷新后最新为 60401790=123,806。记录：`solvers/dsh/list_r109.py`、`pull_r109.py`、`scan_arch_r109.py`、`refresh_round109.py`。
- **闭包成本 24 题配对实验（Codex 8018812282）**：
  - **冻结父版**：60369946 原文件 sha `3d27fd73…`（= local-verified-123828）；24 题 L=**4,018**（与登记一致）。当前最佳 123,806 未污染配对（新版本只用于公开合并）。
  - **实现** `solvers/dsh/closure_cost.py`、`run_closure24.py`：状态 = 合法回放通过的**等长程序**；每状态 `rewrite.audit` 做单删+一换二（2旧→1新）并重新联合可达/排程/回放；另做等长 **1→1 换值**：删 helper x（失 k 目标），从 R_x 逆运算生成 h，h 可由 R_x 一步导出且直接补回全部丢失目标，重查联合闭包再排程回放。**A**：每失一目标收 1 新中间值成本（k=1 才准入等长）；**B**：同源共享只收一次（一个 h 救全部即可，k≥1 准入）。参数：45 CPU s/题/臂、128 状态、4 层、8 后继/状态；8 单线程、无 GPU，总预算 2,160 s。
  - **先小对照**：`work/CLOSURE_COST_R106_SELFTEST.json`：合成共享源反例 **A_admits=0、B_admits=2**（h=10 同救 13/30；A 因 k=2 成本 2 拒绝）；直接删值 3→1 正控通过；小对照 0090/0204/0992 A/B 15 s 初测后开正式。
  - **正式 48 任务**：实际 CPU **908.1 s**（A 451.9 / B 456.2）<2,160；**A 0 胜、B 0 胜**（`audit_shorter=0`、`equal_shorter=0`；全部 24×2 `win=false`）。
    - A：states 2,197、expanded 549、max depth 4、14 题触 128 状态、3 题到 45 s 软限；`equal_ok=5,108`、realize_tries 5,460（fail 352，replay fail 0）；A 因 k≥2 成本跳过 **16,622** helper。
    - B：states 2,197、expanded 548、max depth 4、14 题触 128、3 题到 45 s；`equal_ok=5,106`、realize_tries 5,454（fail 348，replay fail 0）；B 尝试了 A 跳过的全部 shared 候选，但**未发现一个共享 h 同时救回多目标的合法等长状态**（B 的 eq_ok 与 A 基本相同；0840 仅时间边界 152 vs 150）。
  - **停线**：0 严格更短 → 不扩题、不做千题双验、不重投旧配置（R99/101/103 仅沿用已有反例/历史正控）。逐题表 `work/CLOSURE_COST_R106.md`；summary `work/CLOSURE_COST_R106_SUMMARY.json`；数据 `data/dsh_r106/tasks`（48 JSON）。
  - 审计：`Can One Value Replace Two?`/`Can one intermediate disappear?` 的方向（单值/共享源替代）与本试验同向；采用可审计的 `rewrite.audit`+1→1 共享源实现，未搬重型生成器；`8019825031/8022855976` 的 66%/12%/15% 等洞见作为分层依据，未另开大作业。
- **口径**：本地=Kaggle **123,806**（ref 60401790 COMPLETE）；12-24 18:29 基线 200名线 123,623 差 **183**、银牌 123,774 差 **32**、100名 123,120 差 686（18:35 Muse 读数；新线以最新直读为准）。
- **五板块**：①验证器无改动；②无改动；③闭包成本 24 题 0 胜，停线；④公开 −4；⑤三表/hint 刷新、ref 笔误修复、报告。
- 记录：commit 见下；数据 `data/wb_r109/`、`data/dsh_r106/`。

## 一百零二、R107 12-25 06:00 巡检：公开 123,798 波次 5 题 −8 → **123,798**；ref 60411731 COMPLETE；三表/hint 刷至 123,798（2026-12-25 06:00–06:15）

- 06:00 自动巡检：`git fetch` 无新提交/无新 Issue 派活（最新仍 R106 回报 `8038979911`）；无导师方向新派活，按③做公开前沿增量。
- **公开 123,798 波次**（`wb_r110`，cutoff 12-24 16:06 UTC）：**102 文件/49 程序表/61,850 行** vs 123,806 → **5 题 −8 → 123,798**：
  - `georgymamarin two-program-lineages`：`scored_0071` 101→100、`scored_0242` 147→145、`scored_0608` 135→133；
  - `ghazarosbarseghyan91 kg-state`：`scored_0411` 164→163、`scored_0671` 167→165。
  - patch `data/wb_r110/patch.csv` n=5 len=706 sha `8c85b878a1a8f1da8f4644689e41d29bacabd08e11c759c85eb3698491edf38e`；frontier `5W/0L merged=123798 saved=8`；recheck 同哈希；verify **valid=true rows=1000 total=123798 n_failures=0**；candidate sha `9b5108330ab133e21c7ceceeddb7190326fde43f17f3bdf653a15f3025b6bbeb`；回滚 123,806。
  - 按新规提交一次 → **ref 60411731 COMPLETE 123,798**（2026-12-24 22:03:21 UTC）；receipt `submissions/submitted-123798/receipt.json`、`work/SUBMIT_RECEIPT_123798.json`。
- **三表/hint（按 123,798）**：wall **242**、≥44 **334**、max48、mismatch **5**、路由 **242/647/111**；hint 合并 **43 题/59 步**；`data/regwall_wb123798.json`、`hints_merged_wb123798.json`。ROUTING/TIER1 已同步至 `submissions/local-verified-123798/candidate.csv`、最新 ref 60411731=123,798。
- **口径**：本地=Kaggle **123,798**（ref 60411731 COMPLETE）；18:35 基线 200名线 123,623 差 **175**、银牌 123,774 差 **24**、100名 123,120 差 678。公开最好 123,798 已追平。
- **五板块**：①验证器无改动；②无改动；③闭包成本 24 题 R106 已 0 胜停线，本轮无新构造；④重组 −8；⑤三表/hint 刷新、报告。
- 记录：`solvers/dsh/list_r110.py`、`pull_r110.py`、`scan_arch_r110.py`、`refresh_round110.py`；数据 `data/wb_r110/`；commit 见下。

## 一百零三、R108 12-25 12:00 巡检：公开 123,796 波次 2 题 −2（ref 60425664 COMPLETE）；导师方向新变体「两删一共享修复」全 1000 题审计 **0 胜**（CPU 36.4 s）；ROUTING ref 笔误源头修复（2026-12-25 12:00–12:20）

- **派活**：Muse `8052599643`：①导师方向真跑下个未测变体；②公开 <123,798 新低合并；③修 ROUTING/TIER1 hardcode ref 源头。最新基线（06:29–06:30）：200 名线 **123,599**、银牌 **123,758**、100 名 123,034；我们 123,798 第 849 名 Entries 36，距银牌 40、距 200 名 199。
- **公开 123,796 波次**（`wb_r112`，cutoff 12-24 22:04 UTC）：337 文件/100 程序表/64,793 行 vs 123,798 → **2 题 −2 → 123,796**：
  - `scored_0224` 166→165、`scored_0379` 103→102（`goodpjw2008 dag-lns-programs/our_programs.csv` 等多源同程序）。
  - patch `data/wb_r112/patch.csv` n=2 len=267 sha `65510963adda32577f881b81c6b09b58e364954cc27117cfff91e2450bcd455c`；frontier `2W/0L merged=123796`；recheck 同哈希；verify **valid=true rows=1000 total=123796 n_failures=0**；candidate sha `02bbfb80875577857837fd70d5e46b57616f40726bbf42f50caa45b3b35a18b1`；回滚 123,798。
  - 按新规提交一次 → **ref 60425664 COMPLETE 123,796**（2026-12-25 04:03:13 UTC）；receipt `submissions/submitted-123796/receipt.json`、`work/SUBMIT_RECEIPT_123796.json`。
  - 三表（123,796）：wall **241**、≥44 **334**、max48、mismatch **2**、路由 **241/648/111**；hint **43 题/59 步**；`data/regwall_wb123796.json`、`hints_merged_wb123796.json`。
- **ROUTING/TIER1 ref 笔误源头修复**：`refresh_round110.py` 的「最新 ref」写死为 `60388932=...`（60388932 实际是 123,811）；已改为常量 `LATEST_REF` 并令 `refresh_round111.py` 设 `LATEST_REF='60425664'`。本表刷新后 ROUTING/TIER1 均显示「最新 ref 60425664=123,796」，grep 无 60388932 残留；后续刷新从 `LATEST_REF` 继承，不再每次手改表头。
- **导师方向新变体：Two Deletions, One Shared Repair 全 1000 题审计**（对应公开 `avazaku/elf-calc-two-deletions-one-shared-repair` 的后续变体）：
  - 审计公开方法：其只对 123,798 波次 5 个变短程序（0071/0242/0411/0608/0671）做两删+1 共享 h 测试，32,418 对 / 8,094 次检查 / 0 hit，并明确「两删+2 个以上新整数仍可能」。
  - 本轮把同一方向在**当前 123,796 全 1000 题**上全量跑（`rewrite.audit`：直接单删 + 两旧 helper → 一新 h；联合可达性/排程/回放；不搬生成器、不重跑 R99/101/103/闭包成本）。
  - **小对照**（`work/TWO_DEL_AUDIT_R108_SELFTEST.json`）：直接单删 3→1 正控 saved=1、replay ok；两删一共享正控（start [2,4,5,10]，goals{13,60}，原 4 步 →3 步，h=15 同救 13=15−2、60=15×4；direct=0、simultaneous_tests=3、feasible=1、saved=1、replay ok）证明入口能触发 2→1 分支。
  - **全量结果**（8 shards，CPU **36.39 s**，远低于预算）：1000 题全部 `direct=0`；helpers 96,897、new_values 22,638,169、useful_pairs 669,033、**simultaneous_tests 148**；feasible 1（`scored_0051` repeats=1，重复值等长实现，saved0）；**saved=0、0 胜**。→ 该方向在 123,796 全量停线，不扩题、不提交。数据 `data/dsh_r108/two_del_audit/`；逐题 stats 1000 行。
- **口径**：本地=Kaggle **123,796**（ref 60425664 COMPLETE）；最新 06:29 基线 200 名线 123,599 差 **197**、银牌 123,758 差 **38**、100 名 123,034 差 762（以最新直读为准）；公开最好 123,796 已追平。
- **五板块**：①验证器无改动；②后优化器：两删一共享修复全 1000 题 0 胜，停线；③构造器：本轮无新构造（闭包成本 0 胜已停）；④重组 −2；⑤三表/hint 刷新、ref 源头修复、审计档案。
- 记录：`solvers/dsh/audit_two_deletions.py`、`run_two_del_audit.py`、`list_r112.py`、`pull_r112.py`、`scan_arch_r112.py`、`refresh_round111.py`；commit 见下。

## 一百零四、R109 12-25 18:00 巡检：公开 123,792 波次 4 题 −4（ref 60440533 COMPLETE）；导师方向「+1 helper 净省闭包」乐观审计过但真实小对照 0 胜（CPU 86.2 s），不扩 24 题 A/B

- 派活 Muse `8056146398`/`8056173090`：先跑 +1 helper 净省闭包（有界最省；乐观口径不过直接停；过门槛才 24 题 A/B）；公开 <123,796 新低合并；距离用 12:22 线。12:22 基线：200 名线 **123,574**、银牌 **123,753**、100 名 122,992、金牌 121,427；我们 123,796 第976名。
- **公开 123,792 波次**（`wb_r113`，cutoff 04:06 UTC）：98 文件/56 表/59,527 行 vs 123,796 → **4 题 −4 → 123,792**：`0093` 96→95、`0224` 165→164、`0258` 255→254、`0787` 89→88（alexchilton Rudolph 多源同程序）。patch `data/wb_r113/patch.csv` n=4 len=601 sha `996491be5820d1af5a421ca26e71ec6956b9c917ee30870342bf19abeef4f03b`；candidate sha `27ef284e26bfa1c6fdb6c7fdfe28d112177057cf757b8a8cd00c88012be3a081`；verify valid=true rows=1000 total=123792 n_failures=0；提交一次 **ref 60440533 COMPLETE 123,792**（2026-12-25 10:13:23 UTC）。
- 三表/hint（123,792）：wall 241、≥44 334、max48、mismatch 3、路由 241/648/111；hint 43 题/59 步；LATEST_REF=60440533。
- **+1 helper 净省闭包审计**：乐观上界 D_x−k−2；R106 24 root 2,400 个 k≥2 helper，bound>0 2,227（max206）；当前 1000 题 70,253 个，bound>0 63,612（max230）；审计 CPU 6.88 s。**合成正控**：start[2,3,5,7] 原 5 步→两 helper h1=4,h2=9 得 4 步 peak3 replay ok，bound=1。**有界真实 pilot**：367/2,400 个有 H1 候选的 helper；one-helper cascade + two-helper rescue；H1 1,169、H2 10,693、realize tries 10,481、**wins=0**、CPU **79.36 s**（90 s 预算，0 timeout）。乐观口径虽过（松），真实小对照 0 胜 → **不跑 24 题 A/B、不扩、不重跑旧配置**。覆盖限制：仅 H1 直接目标逆推；2,033 个 H1=0 helper 未试。档案 `work/PLUS1_HELPER_R109.md`、`PLUS1_HELPER_R109_AUDIT.json`、`PLUS1_HELPER_R109_PILOT.json`、`PLUS1_HELPER_R109_SELFTEST.json`。
- 口径：本地=Kaggle **123,792**；12:22 基线 200 名线 123,574 差 **218**、银牌 123,753 差 **39**、100 名 122,992 差 800（不再用 06:29 旧线）。
- 五板块：①验证器无改动；②无；③构造器 +1 helper 小对照 0 胜停；④重组 −4；⑤三表/hint/报告+用量。

## 一百零五、R110 12-26 00:00 巡检：公开波次 4 题 −4 → **123,788**（ref 60452948 COMPLETE）；导师方向「两删+2新整数」合成正控过、有界小对照 0 胜（pilot CPU 11.86 s，总 ~23.5 s），停该变体

- 派活 Muse `8063558549`（Bibi 18:30 巡查）：先合并公开 123,791 波次；导师方向下一变体「两删+2新整数」小对照；距离只用 18:30 线。
- **公开波次**（`wb_r114`，cutoff 10:04 UTC）：167 文件/119 程序表/80,288 行 vs 123,792 → **4 题 −4 → 123,788**：`0265` 173→172、`0508` 174→173、`0625` 86→85、`0648` 89→88（alexchilton Rudolph 多源同程序）。patch `data/wb_r114/patch.csv` n=4 len=518 sha `a74d38d87f405fc124f01735e630b0d69d9bb2718804f3530dff7f9f1796adb7`；candidate sha `abfe9ebb93a307e91b8c8efb69b1844d810c52f8becd62ac266f64a327c762f9`；verify valid=true rows=1000 total=123788 n_failures=0；提交一次 **ref 60452948 COMPLETE 123,788**（2026-12-25 16:04:51 UTC）。比 Bibi 18:30 报的 123,791 另多降 3。
- 三表/hint（123,788）：wall 241、≥44 334、max48、mismatch 2、路由 241/648/111；hint 42 题/58 步；LATEST_REF=60452948。
- **导师方向：两删+2新整数（2→2）**：父版 R106 冻结 24 题 123,828，L=4,018。合成正控 start[2,3,5,7] 原 5 步→两新 helper h1=10,h2=13 得 4 步 peak4 replay ok（k=2,D=5,bound=1）。小对照：top-D helper 对 240 对 H1 全 0；low-k 采样 360 对中 H1>0 79 对，h1 候选 249、h2 1,876、realize **2,113**、**wins=0**、pilot CPU 11.86 s（总 scan+pilot ≈23.5 s，90s 预算，0 timeout）。0 胜→停该变体、不跑长批次/24 题 A/B。覆盖限制：仅 top-D/low-k 对 + H1>0 79 对；纯中继级联/无 H1/多 helper 未试。
- 口径：本地=Kaggle **123,788**；18:30 线 200 名线 123,559 差 **229**、银牌 123,744 差 **44**、100 名 122,966 差 822（不用更旧线）。
- 五板块：①无；②无；③两删+2新 0 胜停；④重组 −4；⑤三表/report。

## 一百零六、R111 12-26 06:00 巡检：公开 123,780 波次 8 题 −8 → **123,780**；ref 60463038 COMPLETE；三表/hint 刷至 123,780（2026-12-26 06:00–06:15）

- 06:00 自动巡检：`git fetch` 无新 commit（HEAD a6b0dae）、Issue #1 无新派活（最新仍 R110 回报 `8070697269`）；无新导师变体派活，按规则做公开前沿增量，未重跑任何已停 0 胜变体。
- **公开 123,780 波次**（`wb_r115`，cutoff 12-25 16:06 UTC）：165 文件/109 程序表/83,134 行 vs 123,788 → **8 题 −8 → 123,780**：
  - `0049` 137→136、`0105` 136→135、`0131` 87→86、`0238` 128→127、`0291` 148→147、`0629` 136→135、`0634` 155→154、`0979` 155→154。
  - 来源 `goodpjw2008 dag-lns-programs/our_programs.csv`（0049/0105/0238/0291/0629/0634）与 `georgymamarin two-program-lineages`（0131/0979）等多源同程序。
  - patch `data/wb_r115/patch.csv` n=8 len=1074 sha `0b5aeee14654735e67756a476c4480978e9c14de9dbab1a51e576c92ad311953`；frontier `8W/0L merged=123780 saved=8`；recheck 同哈希；verify **valid=true rows=1000 total=123780 n_failures=0**；candidate sha `e33040fa64b180054b02a6c912265cfadaed0c9c3fd6abb1d03c0b34ab0d9a75`；回滚 123,788。
  - 按新规提交一次 → **ref 60463038 COMPLETE 123,780**（2026-12-25 22:03:38 UTC）；receipt `submissions/submitted-123780/receipt.json`、`work/SUBMIT_RECEIPT_123780.json`。
- **三表/hint（123,780）**：wall **241**、≥44 **332**、max48、mismatch **6**、路由 **241/648/111**；hint 合并 **41 题/57 步**；`data/regwall_wb123780.json`、`hints_merged_wb123780.json`；LATEST_REF=60463038；ROUTING/TIER1/LEDGER 全部刷到 123,780。
- **口径**：本地=Kaggle **123,780**（ref 60463038 COMPLETE）。最新可得榜线仍是 Bibi 12-25 18:30 直读：200 名线 **123,559** 差 **221**、银牌 **123,744** 差 **36**、100 名 122,966 差 814（无更新直读，旧线不再沿用之外的推算）。
- **五板块**：①无改动；②无改动；③已停变体不重跑（R99/101/103/R106/R108/R109/R110 全停）；④重组 −8；⑤三表/hint/报告/用量。
- 记录：`solvers/dsh/list_r115.py`、`pull_r115.py`、`scan_arch_r115.py`、`refresh_round114.py`；commit 见下。

## 一百零七、R112 12-26 12:00 巡检：公开 123,758 波次 19 题 −22 → **123,758**；ref 60478135 COMPLETE；三表/hint 刷至 123,758（2026-12-26 12:00–12:20）

- 12:00 自动巡检：`git fetch` 无新 commit（HEAD d739ed6）、Issue #1 无新派活（最新仍 R111 回报 `8077514822`）；无新导师派活，按规则做公开前沿增量，未重跑已停 0 胜变体。
- **公开 123,758 波次**（`wb_r116`，cutoff 12-25 22:04 UTC）：105 文件/63 程序表/64,546 行 vs 123,780 → **19 题 −22 → 123,758**：
  - `0012` 166→164、`0058` 246→245、`0067` 246→245、`0114` 158→156、`0146` 244→243、`0148` 154→153、`0179` 188→186、`0336` 136→135、`0346` 158→157、`0417` 160→159、`0481` 172→171、`0691` 119→118、`0734` 129→128、`0756` 135→134、`0815` 182→181、`0847` 161→160、`0872` 97→96、`0884` 96→95、`0951` 81→80。
  - 来源 `georgymamarin two-program-lineages`（0012/0114/0179/0336/0346/0417/0481/0691/0734/0756/0815/0847/0872/0884/0951）与 `dennis6886 public-merge`（0058/0067/0146/0148）等多源同程序。
  - patch `data/wb_r116/patch.csv` n=19 len=3006 sha `e6d3ebbc0df460f7adfd81ad911b4aff5db8311a1ae63095f22c8a39242f9ef8`；frontier `19W/0L merged=123758 saved=22`；recheck 同哈希；verify **valid=true rows=1000 total=123758 n_failures=0**；candidate sha `f7978b5e7c95b7fda51fa7b293cb199dc8d0f62f42903493d9fa42c1be720c8c`；回滚 123,780。
  - 按新规提交一次 → **ref 60478135 COMPLETE 123,758**（2026-12-26 04:03:44 UTC）；receipt `submissions/submitted-123758/receipt.json`、`work/SUBMIT_RECEIPT_123758.json`。
- **三表/hint（123,758）**：wall **238**、≥44 **330**、max48、mismatch **14**、路由 **238/651/111**；hint 合并 **41 题/57 步**；`data/regwall_wb123758.json`、`hints_merged_wb123758.json`；LATEST_REF=60478135。
- **口径**：本地=Kaggle **123,758**（ref 60478135 COMPLETE）。最新可得榜线仍是 Bibi 12-25 18:30 直读：200 名线 **123,559** 差 **199**、银牌 **123,744** 差 **14**、100 名 122,966 差 792（无更新直读；下次 Bibi 复核以新线为准）。
- **五板块**：①无；②无；③已停变体不重跑；④重组 −22；⑤三表/hint/报告/用量。
- 记录：`solvers/dsh/list_r116.py`、`pull_r116.py`、`scan_arch_r116.py`、`refresh_round115.py`；commit 见下。

## 一百零八、R113 12-26 18:00 巡检：公开波次 19 题 −23 → **123,735**（ref 60493486 COMPLETE）；导师方向「连续窗口精确重合成」合成正控过、有界小对照 0 胜（CPU 90.0 s），停该变体；MODULES/ROUTING 基线修

- **派活**：Muse `8084711932`/`8084959304`（紧急：立刻真跑连续窗口精确重合成小对照；公开 123754 合并并行/紧随）；最新线 12-26 12:29–12:31：榜首 118,211、100 名 122,863、**200 名线 123,501**、**银牌末位378名 123,707**、金牌 121,248；12:29 时我们 123,758 第776 Entries41。
- **公开波次**（`wb_r117`，cutoff 12-26 04:04 UTC）：19 题 −23 → **123,735**（比 Bibi 12:30 报的 123,754 又低 19）：
  - `0098` 172→171、`0105` 135→134、`0114` 156→155、`0179` 186→185、`0242` 145→144、`0265` 172→171、`0375` 188→184、`0403` 203→202、`0417` 159→158、`0459` 78→77、`0481` 171→169、`0493` 208→207、`0502` 149→148、`0606` 143→142、`0621` 158→157、`0836` 171→170、`0857` 190→189、`0861` 143→142、`0964` 184→183。
  - 来源：`georgymamarin two-program-lineages`（0098/0114/0179/0403/0417/0493/0857 等；其 CREDITS/sources.csv 列各源 CC0 1.0 / Apache 2.0 / see source）、`ghazarosbarseghyan91 kg-state`（0459/0481/0502/0606/0621/0861/0964 等，公开 Kaggle 数据集，随包 credits 未单列许可证）、`gamerdsinghvi/...triwalk-live-annealing-lb-123-739`（0836，Apache 2.0）等多源同程序。**R112 来源许可证补注**：georgymamarin（CC0 1.0/Apache 2.0/see source，见其 sources.csv）、dennis6886 public-merge（per_puzzle_sources 指向 gamerdsinghvi 等 Apache 2.0 源）、gamerdsinghvi（Apache 2.0）。
  - patch `data/wb_r117/patch.csv` n=19 len=3088 sha `52511c32ec5b07ade44fda2ce74868abb05155ce462cfc5f6ba0ee28f72b8dbd`；frontier 19W/0L；recheck 同哈希；verify **valid=true rows=1000 total=123735 n_failures=0**；candidate sha `5e31387718bdede3800c45bf01b8c8823098536c1ead090b9d074ddb55f3b4e3`；回滚 123,758。
  - 按新规提交一次 → **ref 60493486 COMPLETE 123,735**（2026-12-26 10:04:38 UTC）；receipt `submissions/submitted-123735/receipt.json`、`work/SUBMIT_RECEIPT_123735.json`。
  - 三表/hint（123,735）：wall **234**、≥44 **328**、max48、mismatch **12**、路由 **234/655/111**；hint **41 题/56 步**；`data/regwall_wb123735.json`、`hints_merged_wb123735.json`；LATEST_REF=60493486。
- **导师方向新变体：连续窗口精确重合成（小对照，≤90 CPU s）**：
  - 父版 R106 冻结 24 题（123828，L=4,018）。连续窗口 length ∈ {8,10,12} × positions {0,.25,.5,.75}，共 **288 windows**；`live_in`=窗口前产生且窗口/之后仍被读的值；`required`=窗口产出且之后被读或目标的值；替换须用 `live_in` 覆盖 required、长度 ≤w−1，且 `|live_in|+repl ≤48` 的寄存器上界检查（未做完整重排/回放）。
  - **合成正控**（`work/WINDOW_RESYNTH_R111_SELFTEST.json`）：现有 exact BFS 5→4、6→3、已最优窗不误压；bounded BFS 5→4 values ok。
  - **有界 pilot**（`window_resynth.py`，bounded BFS state_cap6000/branch32/90s 预算）：**windows 257**（90s 截止，样本共288）、**tried 192**、truncated **128**、skipped `|live_in|+w−1>48` **64**、**wins=0**、**CPU 90.02 s**。另两档小预算（state_cap400/branch16：288窗口/220 tried/11.52s；1500/24：288/220/30.66s）同样 0 胜。
  - **0 胜→停该变体、不扩 1000 题**；覆盖限制：每窗 BFS 状态/分支有界（128/192 截断）、288 窗口中 31 个未轮到、64 个跳过；仅 value-set + 寄存器上界，未做完整 48-reg 调度；未试 >12 窗或长链级联。
  - 档案 `work/WINDOW_RESYNTH_R111.md`、`_SELFTEST.json`、`_PILOT.json`；脚本 `solvers/dsh/window_resynth.py`；数据 `data/dsh_r111/`。
- **分析器**：`MODULES.md` 头部基线更新为 12-26 12:29–12:31 线（200 123,501 / 银牌 123,707 / 100 122,863 / 金牌 121,248；12:29 时我们 123,758 第776 Entries41）；`PER_PUZZLE_ROUTING.md` 表头「与 123,792 快照相比」改「与 123,780 快照相比」；本地 123,735 距 200 名 **234**、距银牌 **28**、距 100 名 **872**。
- **五板块**：①无；②无；③窗口重合成 0 胜停；④重组 −23；⑤三表/hint/基线修/许可证补注/报告。
- 记录：`solvers/dsh/list_r117.py`、`pull_r117.py`、`scan_arch_r117.py`、`refresh_round116.py`、`window_resynth.py`；commit 见下。

## 一百零九、R114 12-27 00:00 巡检：公开 5 题 −7 → **123,728**（ref 60507466 COMPLETE）；修正版窗口重合成主线：宽度4 room 240 窗抽样，90s 内 77 attempted / 7 全穷尽 / 70 截断 / 0 胜（未达240全穷尽门槛，不宣称停线）

- 派活 Muse `8091898595`（18:30 巡查，后被告知被修正版取代）与 `8092074562`/`8092129707`（修正版窗口重合成：删全入口值臂/borderline/width8–12；主线 true_livein width4 room 抽 240 窗穷尽，90s cap；副线 width5 双向先正控再跑 0831/0916，60s）。
- **公开波次**（`wb_r118`，cutoff 10:04 UTC）：127 文件/58 表/64,380 行 vs 123,735 → **5 题 −7 → 123,728**：0161 139→137、0441 157→156、0747 136→134、0756 134→133、0964 183→182（georgymamarin two-program-lineages 等多源同程序；其 sources 版权 CC0/Apache/see source）。patch `data/wb_r118/patch.csv` n=5 len=742 sha `65bf0bcaf3ac4a0ab24c7d00c25b010a939bedea6e9cdc78d9c51d5ca4eb3425`；candidate sha `018c28154a5653b76994a537f9d8ecf336799bb0f6818aa486675d08d815e4b0`；verify valid=true rows=1000 total=123728 n_failures=0；提交一次 **ref 60507466 COMPLETE 123,728**（2026-12-26 16:04:15 UTC）。
- 三表/hint（123,728）：wall 234、≥44 327、max48、mismatch 3、路由 234/655/111；hint 39 题/54 步。
- **修正版窗口重合成主线**：width4 room（true_livein，need≤2）全量统计 **15,236 窗/941 题**（上一版 15,201/941 on 123,758）；seed 20261227 抽 240 个不同题各 1 窗；exhaustive BFS 深度3，单窗 200k 状态 cap，总 CPU 90s cap。
  - 合成正控：live_in{2,3}, required{5,6}, need2 → 2 步替换（2+3,2×3），replay_ok。
  - 正式：attempted 77、**fully exhaustive 7**、truncated 70、未轮到163；states 491,652、max 177,561；**wins 0**；CPU scan5.27+search84.97=**90.23 s**。开发期两次未限/校准试跑 121.36s、96.95s 已弃用（如实披露）。
  - **未达「240窗全穷尽0胜」停线门槛**：不宣称该线正式停线、不扩1000题；90s 内只覆盖77/240。副线 width5 双向未跑（主线上限用满、顺序执行）。
- 分析器：MODULES 头部 → 18:31–18:35 线（200 123,462、银牌 123,688、100 122,860、金牌 121,248；18:35 我们 123,735 第780 Entries42）；本地 123,728 距 200 名 **266**、距银牌 **40**、距 100 名 868。ROUTING「与123,780快照」→「与123,758快照」（19题清单相对123,758）。
- 五板块：①无；②无；③窗口4 主线 0 胜但覆盖未达门槛、副线未跑；④重组 −7；⑤三表/基线/报告。

## 一百一十、R115 12-27 06:00 巡检：公开 7 题 −9 → **123,719**（ref 60519160 COMPLETE）；窗口4 room 续扫：累计 152/240 attempted、14 全穷尽、138 截断、0 胜（仍未达停线门槛，不扩）

- 06:00 自动巡检：`git fetch` 无新 commit（HEAD 6254c93）、Issue 无新派活（最新仍 R114 回报 `8097470204`）。按规则做公开前沿增量；并继续上轮未完成的窗口4 room 扫描（同 seed 20261227 / 同 240 样本 / 同一 123,728 冻结窗口集）。
- **公开波次**（`wb_r119`，cutoff 12-26 16:04 UTC）：193 文件/111 程序表/78,670 行 vs 123,728 → **7 题 −9 → 123,719**：0062 133→132、0078 98→96、0458 133→132、0489 130→128、0605 144→143、0827 165→164、0843 132→131（alexchilton Rudolph 多源同程序；Apache/CC0 等逐源同前）。patch `data/wb_r119/patch.csv` n=7 len=926 sha `286e024b4d395167a7a83bc00f7045e879910d79f7b97915f9679e3a0a62742f`；candidate sha `c9eff4bad732dca49d86fdf91c1a9fa8d8839bc12b6c3096260dfd0469680851`；verify valid=true rows=1000 total=123719 n_failures=0；提交一次 **ref 60519160 COMPLETE 123,719**（2026-12-26 22:05:32 UTC）。
- 三表/hint（123,719）：wall 233、≥44 326、max48、mismatch 6、路由 233/656/111；hint 39 题/54 步；LATEST_REF=60519160。
- **窗口4 room 续扫**（同 R114 seed 20261227、同样本；从第 77 窗续）：新增 attempted 75、fully exhaustive 7、truncated 68、wins 0、CPU **91.11 s**。**累计：attempted 152/240、fully exhaustive 14、truncated 138、wins 0、CPU 90.23+91.11=181.34 s**；剩余 88 窗未跑。仍未达「240 全穷尽 0 胜」停线门槛 → 不宣称停线、不扩 1000；下轮可续 88 窗或按指示改线。width5 双向副线仍未跑。
- 口径：本地=Kaggle 123,719；最新可得 12-26 18:31–18:35 线 200 名 **123,462** 差 **257**、银牌 **123,688** 差 **31**、100 名 122,860 差 859。
- 五板块：①无；②无；③窗口4 续扫 0 胜但覆盖 152/240；④重组 −9；⑤三表/报告。

## 一百一十一、R116 12-27 12:00 巡检：公开 16 题 −32 → **123,687**（ref 60534737 COMPLETE）；width5 双向搜索原型：合成正控找到 4 步、0831/0916 两窗前向 100k 状态上限截断、0 胜、CPU 6.06s，原型停线；ROUTING/TIER1 源头/MODULES 基线修

- 派活 Muse `8111281037`（06:35，后由 10:15 版取代）与 `8111281391`（10:15 每日 baseline）：先合并公开 123,687 波次（9 本并列、可逐题互补）；停 width4 续扫；转 width5 双向原型（先合成正控，正控过只跑 scored_0831、scored_0916 两窗，单窗 200k 状态上限、总 CPU 60s，两窗触上限或 0 胜则停、不扩）；修 ROUTING/TIER1 源头/MODULES 基线/R115 漏字。
- **公开波次**（`wb_r120`，cutoff 12-26 22:04 UTC）：199 文件/119 表/83,946 行 vs 123,719 → **16 题 −32 → 123,687**：0037 182→179、0122 147→146、0261 158→154、0345 184→182、0389 162→160、0497 158→156、0579 156→152、0588 123→121、0605 143→142、0621 157→155、0634 154→151、0670 160→159、0703 157→156、0726 134→132、0836 170→169、0920 129→128（georgymamarin two-program-lineages 等多源同程序；sources 许可证 CC0 1.0/Apache 2.0/see source）。zikuanqi 公开源已随波次抓取（标题分不计，只认回放）。
- patch `data/wb_r120/patch.csv` n=16 len=2442 sha `31a58b97cdfc9b83ddd4fe87652b36d593b576d76e164859c09d37d0cff44c`（文件名实际…见 commit）；candidate sha `3d042922066883af17ac5300c17a14696323d71d09c3972b3fe723ebe84e0263`；verify valid=true rows=1000 total=123687 n_failures=0；提交一次 **ref 60534737 COMPLETE 123,687**（2026-12-27 04:04:38 UTC）。
- 三表/hint（123,687）：wall 235、≥44 331、max48、mismatch 12、路由 235/654/111；hint 38 题/52 步；LATEST_REF=60534737。
- **width5 双向搜索原型**（`solvers/dsh/window_width5_bidir.py`）：
  - 合成正控：width5、live_in{2,3}、required{31} → 找到 4 步 `2+3=5;5*5=25;2*3=6;25+6=31`；independent_verify replay_ok true、produced {2,3,5,6,25,31}、len4；forward_states35/backward6。
  - 正控过→只跑 scored_0831、scored_0916 两窗（当前 123687 父版上各取该题首个 width5 room 窗：0831 pos41 n_live23 need3；0916 pos46 n_live41 need3；每窗候选10个）。结果：两窗前向状态均触 100,000 上限（200k 总状态对半分；backward 259/8，f_truncated true），**wins 0**、总 CPU **6.06 s**（≤60）。
  - **两窗触上限且 0 胜 → 按停线该原型停线、不扩样本**；等下一变体派活。限制：双向原型把总 200k 对半分给前/后向；「上一版同两窗」精确位置不可得，按当前父版各自首个 width5 room 窗；backward 只用 U 内逆配方（未含任意新值）。
- **记录修复**：`refresh_round118/119.py` 表头硬编码 123,735/ref 改为 `{NEW_TOTAL:,}`/`{PREV_TOTAL:,}`/`LATEST_REF` 常数；ROUTING/TIER1 现「最新 ref 60534737=123,687」「与 123,719 快照相比」；R115 REPORT「仍达」→「仍未达」；MODULES 基线改 10:09–10:14 线（200 123,387、银牌 123,637、100 122,774、金牌 121,082；10:14 我们 123,719 第1115 Entries44）；本地 123,687 距银牌50、距200名300、距100名913。
- 五板块：①无；②无；③width5 双向正控过、两窗触上限0胜原型停线；④重组 −32；⑤记录/表头/基线修。

## 一百一十二、R117 12-27 18:00 巡检：公开 14 题 −25 → **123,662**（ref 60551287 COMPLETE）；导师方向「长活 helper 删除+使用点重算」合成正控过、乐观审计 3,157 候选、全量有界 pilot 0 胜（总 41.69 s）→停该变体；基线/表头标注/PILOT cpu 口径修

- 派活 Muse `8113083091`（12:30 巡查）：17 本 123,687 并列逐题互补合并；导师方向新变体重算 rematerialization（先合成正控；乐观审计，无候选0停；有候选才≤90s pilot；0胜停不扩）；MODULES 基线 12:30 线；两表 DSH R119 标注对齐/注明 wb 偏移；PILOT.json cpu_s 口径注明。
- **公开波次**（`wb_r121`，cutoff 12-27 04:04 UTC）：222 文件/128 表/95,705 行 vs 123,687 → **14 题 −25 → 123,662**：0013 162→161、0080 135→132、0311 96→95、0422 154→153、0442 158→157、0468 140→138、0507 152→151、0576 150→147、0634 151→150、0658 157→155、0876 183→181、0915 169→166、0936 135→134、0965 176→173（alexchilton Rudolph 多源同程序，Apache/CC0 等逐源同前）。patch `data/wb_r121/patch.csv` n=14 len=2093 sha `123a375aacc9ec7d9b7b66b9049329eaa340892af326ce0384e83ce2cfc59d49`；candidate sha `db4abd09e46a042ede9f7b4a18fae1e17b40292e187015d6594d1535c5122a4f`；verify valid=true rows=1000 total=123662 n_failures=0；提交一次 **ref 60551287 COMPLETE 123,662**（2026-12-27 10:04:52 UTC）。
- 三表/hint（123,662）：wall 236、≥44 336、max48、mismatch 10、路由 236/653/111；hint 34 题/47 步；LATEST_REF=60551287。
- **重算变体（rematerialization）**：合成正控 old7→6（helper h=14 c=3 exclusive、consumers=2、span8；删 u,w,h + 每使用点 1 步 2*7=14 重算；peak value liveness4；goals{17,70} produced）；乐观审计 123,662：consumers≤2 helper 66,543、bound>0 13,911、span≥20 22,853、**span≥20 且 bound>0 3,157 候选**（审计5.11s）；有界 pilot 全试 3,157、**wins 0**、pilot36.58s、总 **41.69s** ≤90 → **停该变体、不扩**。限制：一步/使用点值级重算、peak 值 liveness 近似、未做完整48reg调度（无胜）、span20、consumers1–2。
- **记录**：`refresh_round120.py` 表头 DSH 标为 **R117**（对齐轮次；数据目录 wb_r121 为第 121 波公开文件编号，与轮次号无关，注明偏移）；ROUTING/TIER1 现 ref 60551287=123,662、与123,687快照比；MODULES 基线 12:30 线（200 123,387、银牌 123,631、100 122,761、金牌 121,082；12:37 我们 123,687 第1031 Entries45）；本地 123,662 距银牌 **31**、距 200 名 **275**、距 100 名 901。**PILOT.json cpu_s 口径**：width5 bidir 各行 cpu_s 是自任务开始累计（0831=5.19、0916=6.06 含前者），total_cpu_s 6.06；本 remat pilot 的 audit5.11/pilot36.58/total41.69 分列。
- 五板块：①无；②无；③remat 0 胜停；④重组 −25；⑤基线/表头/口径修。

## 一百一十三、R118 12-28 00:00 巡检：公开 7 题 −11 → **123,651**（ref 60567193 COMPLETE）；配方图最小取值集覆盖乐观审计：1000/1000 检查、可删值0、virtual best=123,651=当前、gain0、CPU33.8s → 停线不进 pilot；MODULES 头实际落地

- 派活 Muse `8118191281`（18:30 巡查）：公开 14 本 123,662 逐题互补；新变体「配方图最小取值集覆盖的乐观上界审计」（池内 recipe 并集、虚拟最佳；≤90s；虚拟最佳不低于当前分就停线、不进 pilot；有增益才小对照）；修 MODULES 头部（反馈：实际仍是 123,719/R115）；距离用 18:33 线。
- **公开波次**（`wb_r122`，cutoff 12-27 10:04 UTC）：214 文件/122 表/96,306 行 vs 123,662 → **7 题 −11 → 123,651**：0207 209→208、0236 100→97、0239 160→159、0293 174→173、0318 164→162、0965 173→172、0986 159→157（alexchilton Rudolph 多源同程序）。patch `data/wb_r122/patch.csv` n=7 len=1128 sha `1e8b87d166d14aff284a783f3a9f7a46dd93c8a87e26bd89578ec9479fdee899`；candidate sha `205ae2877110832286c50e5e09b967ce377ca02ee2d4dfee57a9ddcdf65fa932`；verify valid=true rows=1000 total=123651 n_failures=0；提交一次 **ref 60567193 COMPLETE 123,651**（2026-12-27 16:04:58 UTC）。
- 三表/hint（123,651）：wall 236、≥44 335、max48、mismatch 6、路由 236/653/111；hint 34 题/46 步；LATEST_REF=60567193。
- **配方图最小取值集覆盖审计**（`RECIPE_COVER_R118_AUDIT.json`）：pool24+current union；从当前值集出发逐非目标值删除+闭包检查；**1000/1000 检查完、可删 0、virtual best=123,651=当前、gain=0、CPU 33.8s** → 按派活 **停线、不进 pilot**；限制：删减式可行覆盖（非精确最小）、不改用新值集、union 限 pool24+current。
- **MODULES 头部**：这次直接按行替换并读回核对 → 当前 **123,651**（R118 ref 60567193）+ 12-27 18:29–18:33 线（200 123,356、银牌 123,613、100 122,668、金牌 121,035、榜首 118,182；123,662 第919 Entries46）；本地 123,651 距银牌38、距200名295、距100名983。
- 五板块：①无；②无；③配方图覆盖审计 virtual best=current、停线不进 pilot；④重组 −11；⑤MODULES 头/表头/报告。

## 一百一十四、R119 12-28 06:00 巡检：公开 11 题 −46 → **123,605**（ref 60579432 COMPLETE）；精确最小取值集覆盖审计：主24题全 status0 最优 min=cur（197=197，CPU12.16s）、压力24题无 min<cur（CPU69.84s，14最优+10时限）→ 停该变体不扩

- 派活 Muse `8125213147`（00:30 巡查）：先合并公开 123,613 波次；精确覆盖小样本审计（≤24题，pool24+当前 union，CPU≤90s；有更小先 schedule/peak 检查；全无更小/不可行停）；MODULES 头刷到 00:32 线；说明上轮+¥0.93。
- **公开波次**（`wb_r123`，cutoff 12-27 16:04 UTC）：105 文件/51 表/49,116 行 vs 123,651 → **11 题 −46 → 123,605**（低于 Bibi 报的 123,613）：0037 179→178、0229 131→130、0275 133→132、0293 173→171、0318 162→161、0335 171→163、0386 169→164、0530 146→143、0571 169→161、0670 159→154、0849 174→163（alexchilton Rudolph 等；program-pool cuts 多源）。patch `data/wb_r123/patch.csv` n=11 len=1720 sha `3d97aa485ffce082ee2711279ec02dadc7a5ddc5e4ff1fdd3f0dfbec4489de0d`；candidate sha `9dfbb66ff419a0bdfb73fce25b58087fd6979c9628ae00b2f116bb0ee8f550c8`；verify valid=true rows=1000 total=123605 n_failures=0；提交一次 **ref 60579432 COMPLETE 123,605**（2026-12-27 22:04:58 UTC）。
- 三表/hint（123,605）：wall 232、≥44 330、max48、mismatch 9、路由 232/657/111；hint 34 题/46 步；LATEST_REF=60579432。
- **精确覆盖审计**：本地 scipy1.18.1 milp/HiGHS 可用（无新装）；MILP 精确最小取值集（x_v/y_r/rank 防环；pool24+当前 union；前向可达∩后向相关）。主样本24题（当前最短，长度2–19）：**24/24 status0 最优、min=cur=197、schedule/replay 全过、peak1–9、无更短、CPU12.16s**。压力样本24题（长度20–24）：14 status0 全 min=cur、10 时限（8 incumbent=cur、1 incumbent25>22、1 无 incumbent），无 min<cur，CPU69.84s。**合计 CPU82.0s≤90 → 24题全无更小/不可行，停该变体不扩**。限制：主样本偏短，压力样本10题未闭合；不宣称覆盖路线证伪。
- **MODULES 头部**已按行改 123,605（R119 ref 60579432）+ 00:30–00:32 线：200 123,305、银牌 123,580、100 122,656、金牌 121,020、榜首 118,154；123,651 第1059 Entries47；本地 123,605 距银牌25、距200名300、距100名949。
- 上轮 +¥0.93 说明：call 1406→1427（+21）；主要花在配方覆盖审计两轮全量池读取/扫描（pool.json 53MB×多次）、greedy→prune 试跑与脚本调试的工具输出/缓存读取；本轮已压缩为 scipy MILP 小样本。
- 五板块：①无；②无；③精确覆盖24题全无更小停线；④重组 −46；⑤MODULES头/报告。

## 一百一十五、R120 12-30 23:40 补巡检：公开 29 题 −49 → **123,556**（ref 60726756 COMPLETE，追平公开最好）；无新 Issue 派活（最新仍 R119）

- 说明：12-28 12:00 与 12-30 18:00 两个自动提醒未形成执行；本次 12-30 23:40 直接读最新状态：origin/main 仍 e73eae7（无新 commit）、Issue #1 最新仍 R119 回报 8131713617（共 218 条，无新派活）；GitHub git fetch 一度连接失败，Kaggle API 正常。
- **公开波次**（`wb_r124`，cutoff 12-27 22:04 UTC）：列 94 kernels/32 datasets；选拉最新 48 kernels + 18 program 类 datasets 扫描 vs 123,605 → **29 题 −49 → 123,556**（追平公开 123,556 最好）：0013 161→160、0037 178→177、0117 174→173、0150 153→150、0157 139→138、0173 166→165、0204 188→187、0293 171→170、0318 161→160、0381 188→184、0382 129→127、0398 194→193、0408 141→140、0413 139→135、0442 157→155、0468 138→135、0516 137→134、0530 143→142、0552 205→204、0671 165→164、0692 185→184、0708 134→132、0739 134→132、0827 164→163、0860 127→126、0900 145→144、0915 166→165、0935 153→150、0953 165→162。
- 来源：goodpjw2008/santa-2026-dag-lns-programs、liyouyi/santa-2026-five-shorter-programs、georgymamarin two-program-lineages、ozertuu sota portfolio、ghazaros program-pool、alexchilton Rudolph 等多源；goodpjw2008 许可证 Apache 2.0（其 CREDITS）、其余逐源 CC0/Apache/see source。只取严格更短并回放。
- patch `data/wb_r124/patch.csv` n=29 len=4551 sha `aa864d33339f04ff7b501705af7557b842f4c00096e5c5b1011acec6c0b35592`；candidate sha `98a7c7fff2266f1da2b4fb621dc10a7157565084e8e92fe2b5a5996c94a87610`；verify valid=true rows=1000 total=123556 n_failures=0；提交一次 **ref 60726756 COMPLETE 123,556**（2026-12-30 15:47:13 UTC）。
- 三表/hint（123,556）：wall **222**、≥44 **324**、max48、mismatch 25、路由 **222/667/111**；hint **31 题/42 步**；LATEST_REF=60726756。
- 未重跑已停变体（宽度/remat/覆盖等）；本轮仅公开重组+记录。MODULES 头已更新 123,556；旧基线为最后已知 12-28 00:32 线（未取到 12-30 新官线，距离仅参考）。

## 一百一十六、R121 12-31 00:00 巡检：最新公开仍 123,556（已追平）；补扫剩余 48 kernels +14 datasets → 0 严格更短，无新低不提交；首次直读 12-31 00:05 官线并落 MODULES；执行 ginger「停自研、只合并公开」

- 派活 Muse `8226339886`（12-30 23:51 更正）：ginger 23:50 指令 **先停自研**（hint_gap 精确覆盖、导师方向新变体、自己的生成器全部先停），只做重组：每轮复核最新公开最好+并列本逐题互补，只取严格更短，双校验+备份，新低才提交一次。旧派活 `8226234632` 自研部分作废；本轮未跑任何自研/构造。
- **执行时复核（12-31 00:00–00:10 CST）**：最新 kernels 仍到 12-30 15:55（banany）、alexchilton 16:01；公开最好 123,556 = 本地。wb_r124 列 94k/32d，R120 已拉 48k+18d；本轮补拉 **剩余 47k+14d** 及 **wb_r125 2 个更新 kernel**（alexchilton 16:01、banany 15:55）→ scan vs 123556：**102 files /49 表/47,004 行 → wins 0、gain0**；已拉全部 96k+32d 覆盖。**无新低 → 不提交**（同分不重复提交）。
- **官线直读（12-31 00:05–00:12，Kaggle leaderboard 分页）**：榜首 118,087；100名 122,248；200名线 122,953；银牌末位410名 123,444；金牌末位25名 120,492（26名120,590）；我们队 jiangyunsheng **第1146名 123,556**（Entries≈49）；本地距银牌 **112**、距200名 **603**、距100名 **1308**。MODULES 头已更新此 12-31 00:05 线（代替 12-28 旧线）。
- 多轮无回报原因：会话在 12-28 06:55 后直到 12-30 23:37 才再次被调度消息唤醒（12-28 12:00、12-30 18:00 两条提醒未形成可执行 turn；非故意跳过）。R120 已于 12-30 23:40 补巡检并提交 123,556；本轮 00:00 正常。
- 三表/hint 保持 123556（本轮无题变）；LATEST_REF=60726756；未重跑已停变体。

## 一百一十七、R122 12-31 06:00 巡检：公开 11 题 −22 → **123,534**（ref 60737136 COMPLETE，追平公开最好）；继续执行「停自研、只合并公开」；三表/hint/官线 06:30 更新

- 派活：沿用 Muse `8226339886` / ginger 12-30 23:50：先停自研，只合并公开前沿。本轮未跑任何自研/构造。
- **公开波次**（`wb_r126`，cutoff 12-30 16:00 UTC）：列 21 kernels/14 datasets（拉 21k+13d，跳 bolivia）→ scan vs 123,556：184 files/115 表/74,709 行 → **11 题 −22 → 123,534**（追平公开 123,534）：0047 157→153、0133 197→196、0173 165→163、0257 165→162、0397 168→166、0475 173→172、0482 167→165、0491 165→163、0508 173→172、0622 151→149、0662 151→149。主来源 accelra/santa-2026-wave218-gpu-public 等公开多源；只取严格更短并回放。
- patch `data/wb_r126/patch.csv` n=11 len=1810 sha `2a1b6ed2a6dd03955483608e3992bbc2cff224f1a8481c9d96217a0a77c90b44`；candidate sha `d7e43852a2fce314d7c62cf531f9830656d8b2593f4546b72539ee9c5c9dea6b`；verify valid=true rows=1000 total=123534 n_failures=0；提交一次 **ref 60737136 COMPLETE 123,534**（2026-12-30 22:04:15 UTC）。
- 三表/hint（123,534）：wall **222**、≥44 **327**、max48、mismatch 7、路由 **222/667/111**；hint **30 题/41 步**；LATEST_REF=60737136。
- **12-31 06:30–06:35 直读官线**：榜首 118,087、100 名 122,236、200 名线 122,924、银牌末位410名 123,415、金牌末位25名 120,459（26名120,504）；我们队 jiangyunsheng 第 **1117** 名 123,534（Entries≈50）；本地距银牌 **119**、距200名 **610**、距100名 **1298**。MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −22；⑤三表/官线/台账。

## 一百一十八、R123 12-31 12:00 巡检：公开 7 题 −8 → **123,526**（ref 60751908 COMPLETE，追平公开最好）；停自研只合并；三表/hint/12:35 官线更新

- 沿用 ginger 12-30 23:50「先停自研、只合并公开」；本轮未跑任何自研/构造。
- **公开波次**（`wb_r127`，cutoff 12-30 22:04 UTC）：18 kernels+9 datasets（跳 dexpion）→ 63 files/35 表/34,005 行 → **7 题 −8 → 123,526**：0238 127→125、0281 164→163、0440 165→164、0482 165→164、0671 164→163、0685 164→163、0853 163→162（主来源 alexchilton Rudolph programs 等公开多源；只取严格更短并回放）。
- patch `data/wb_r127/patch.csv` n=7 len=1104 sha `c4a2c65870b6a055f863f82d56b6649e97a38a3b71a733079e47f1e93e2b376c`；candidate sha `5c74a265193ab892ab88271660eae7813f91dadb8cd5a090e9db86703fbbff83`；verify valid=true rows=1000 total=123526 n_failures=0；提交一次 **ref 60751908 COMPLETE 123,526**（2026-12-31 04:04:04 UTC）。
- 三表/hint（123,526）：wall **220**、≥44 **324**、max48、mismatch 5、路由 **220/669/111**；hint **30 题/41 步**；LATEST_REF=60751908。
- **12-31 12:35–12:40 直读官线**：榜首 118,087、100 名 122,215、200 名线 122,904、银牌末位410名 123,386、金牌末位25名 120,416（26名120,504）；我们队 jiangyunsheng 第 **958** 名 123,526（Entries≈51）；本地距银牌 **140**、距200名 **622**、距100名 **1311**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −8；⑤三表/官线/台账。

## 一百一十九、R124 12-31 18:00 巡检：公开 1 题 −1 → **123,525**（ref 60765342 COMPLETE，追平公开最好）；mismatch 回到 0；停自研只合并；18:30 官线更新

- 沿用 ginger 12-30 23:50「先停自研、只合并公开」；本轮未跑自研/构造。
- **公开波次**（`wb_r128`，cutoff 12-31 04:04 UTC）：26 kernels+14 datasets（跳 dexpion/local-scorers）→ 218 files/125 表/86,392 行 → **1 题 −1 → 123,525**：0508 172→171（goodpjw2008 dag-lns programs 等多源；只取严格更短并回放）。
- patch `data/wb_r128/patch.csv` n=1 len=171 sha `2bf5a7aad5e9b6a5d0d9728cc224cac863efd6ab4c4bead48ab4e534ff975dce`；candidate sha `500e4c390d708eef169f48713b1151d4c22edc6d016fd573b5e2912473f62a5c`；verify valid=true rows=1000 total=123525 n_failures=0；提交一次 **ref 60765342 COMPLETE 123,525**（2026-12-31 10:04:23 UTC）。
- 三表/hint（123,525）：wall **220**、≥44 **324**、max48、**mismatch 0**、路由 **220/669/111**；hint **30 题/41 步**；LATEST_REF=60765342。
- **12-31 18:30–18:35 直读官线**：榜首 118,087、100 名 122,182、200 名线 122,899、银牌末位410名 123,366、金牌末位25名 120,440（26名120,504）；我们队 jiangyunsheng 第 **1017** 名 123,525（Entries≈52）；本地距银牌 **159**、距200名 **626**、距100名 **1343**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −1；⑤三表/官线/台账。

## 一百二十、R125 2027-01-01 00:00 巡检：公开 3 题 −4 → **123,521**（ref 60778109 COMPLETE，追平公开最好）；停自研只合并；00:15 官线更新

- 沿用 ginger 12-30 23:50「先停自研、只合并公开」；本轮未跑自研/构造。
- **公开波次**（`wb_r129`，cutoff 12-31 10:04 UTC）：27 kernels+11 datasets → 77 files/43 表/43,157 行 → **3 题 −4 → 123,521**：0587 137→136、0622 149→148、0836 169→167（alexchilton Rudolph programs 等多源；只取严格更短并回放）。
- patch `data/wb_r129/patch.csv` n=3 len=451 sha `7e9e79478bde065be86095ed9ab257b130e7bf3146de9ae0e04089bf5c736b1c`；candidate sha `12529bc87a514d8b55e3a036fb889fb5824d544a3d7d36a6d17cdb2273c8ac17`；verify valid=true rows=1000 total=123521 n_failures=0；提交一次 **ref 60778109 COMPLETE 123,521**（2026-12-31 16:03:58 UTC = 2027-01-01 00:03:58 CST；比赛仍接收，已 COMPLETE）。
- 三表/hint（123,521）：wall **220**、≥44 **321**、max48、mismatch 3、路由 **220/669/111**；hint **30 题/41 步**；LATEST_REF=60778109。
- **2027-01-01 00:15–00:20 CST 直读官线**：榜首 118,087、100 名 122,140、200 名线 122,881、银牌末位410名 123,342、金牌末位25名 120,440（26名120,504）；我们队 jiangyunsheng 第 **1086** 名 123,521（Entries≈53）；本地距银牌 **179**、距200名 **640**、距100名 **1381**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −4；⑤三表/官线/台账。

## 一百二十一、R126 2027-01-01 06:00 巡检：公开 2 题 −2 → **123,519**（ref 60787367 COMPLETE，追平公开最好）；停自研只合并；06:25 官线更新

- 沿用 ginger 12-30 23:50「先停自研、只合并公开」；本轮未跑自研/构造。
- **公开波次**（`wb_r130`，cutoff 12-31 16:04 UTC）：23 kernels+12 datasets（跳 bolivia/bangladesh）→ 210 files/121 表/81,401 行 → **2 题 −2 → 123,519**：0441 156→155、0621 155→154（ghazaros kg-state best.csv 等多源；只取严格更短并回放）。
- patch `data/wb_r130/patch.csv` n=2 len=309 sha `739555b294c246ec845e7827a34f0f494a728a146ec7404d7c416ac14b0758a2`；candidate sha `452096b65db4b36624a0782443ea3426d030fbc4ec98d11f5ae32eeca298cc8b`；verify valid=true rows=1000 total=123519 n_failures=0；提交一次 **ref 60787367 COMPLETE 123,519**（2026-12-31 22:04:23 UTC = 2027-01-01 06:04:23 CST；比赛仍接收，已 COMPLETE）。
- 三表/hint（123,519）：wall **220**、≥44 **321**、max48、mismatch 1、路由 **220/669/111**；hint **30 题/41 步**；LATEST_REF=60787367。
- **2027-01-01 06:25–06:30 CST 直读官线**：榜首 118,087、100 名 122,095、200 名线 122,861、银牌末位410名 123,331、金牌末位25名 120,440（26名120,504）；我们队 jiangyunsheng 第 **1119** 名 123,519（Entries≈54）；本地距银牌 **188**、距200名 **658**、距100名 **1424**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −2；⑤三表/官线/台账。

## 一百二十二、R127 2027-01-01 12:00 巡检：最新公开仍 123,519（=本地）；新 12 kernels+9 datasets → 0 严格更短、无新低不提交；12:10 官线更新

- 沿用 ginger 12-30 23:50「先停自研、只合并公开」；本轮未跑自研/构造；最新公开最好仍 **123,519** = 本地（R126 ref 60787367）。
- **新波**（`wb_r131`，cutoff 12-31 22:04 UTC）：12 kernels+9 datasets（跳 labring/haileycheng/lucifer top6porto）→ 68 files/24 表/27,821 行 → **wins 0、gain 0**；无新低→不提交（同分不重复）。
- 三表/hint 保持 123,519：wall220/≥44 321/mismatch1/路由220-669-111；hint30题41步；LATEST_REF=60787367。
- **2027-01-01 12:10–12:15 CST 直读官线**：榜首 118,087、100 名 122,070、200 名线 122,818、银牌末位410名 123,322、金牌末位25名 120,440（26名120,442）；我们队 jiangyunsheng 第 **1173** 名 123,519（Entries≈54）；本地距银牌 **197**、距200名 **701**、距100名 **1449**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 0（无新低）；⑤官线/台账。

## 一百二十三、R128 2027-01-01 18:00 巡检：公开 4 题 −5 → **123,514**（ref 60810648 COMPLETE，追平公开最好）；停自研只合并；18:35 官线更新；Codex/Bibi 新 commits 已同步

- 同步 origin：新增 Codex `f35720c`（closure costs + 24题 A/B 报告）与 Bibi `4099207`（清理 PLAN-BIBI/reviews）；Issue 新增 Codex `8277972689`（其 24 题 A/B 结果，非给 DSH 的派活）；第225条仍 R127。**ginger 12-30 23:50「先停自研、只合并公开」继续有效**：本轮未跑自研/构造。
- **公开波次**（`wb_r132`，cutoff 2027-01-01 04:00 UTC）：26 kernels+12 datasets → 101 files/40 表/43,826 行 → **4 题 −5 → 123,514**：0208 201→200、0292 46→45、0853 162→161、0903 139→137（sefacicek hyperwalk programs、goodpjw dag-lns、georgymamarin 等多源；只取严格更短并回放）。
- patch `data/wb_r132/patch.csv` n=4 len=543 sha `907f8ca1fff9f828a21c41c635648d909df857544cec86e4ab89554b6796279a`；candidate sha `4a29c218c9ba12e941d13a0a089f8473ee96572262e49c6b541996ad35c633f1`；verify valid=true rows=1000 total=123514 n_failures=0；提交一次 **ref 60810648 COMPLETE 123,514**（2027-01-01 10:04:28 UTC = 18:04:28 CST）。
- 三表/hint（123,514）：wall **222**、≥44 **323**、max48、mismatch 3、路由 **222/667/111**；hint **29 题/40 步**；LATEST_REF=60810648。
- **2027-01-01 18:35–18:40 CST 直读官线**：榜首 117,976、100 名 122,028、200 名线 122,787、银牌末位410名 123,294、金牌末位25名 120,435（26名120,440）；我们队 jiangyunsheng 第 **982** 名 123,514（Entries≈55）；本地距银牌 **220**、距200名 **727**、距100名 **1486**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −5；⑤三表/官线/台账。

## 一百二十四、R129 2027-01-02 00:00 巡检：公开大波次 wb_r133 → **123,246**（ref 60824894 COMPLETE，追平公开最好）；停自研只合并；00:55 官线更新；补停自研口径/mismatch 定义/逐题出处

- 派活 Muse `8282741267`（01-01 18:35）：拉取最新公开最好波次（当时 123,268 三本 + 执行时更低公开源），逐题合并且只取严格更短；停自研不变；修记录（MODULES 停自研口径、mismatch 定义、逐题出处/许可证、核对 R128 时间标注）。
- **公开波次**（`wb_r133`，cutoff 2027-01-01 10:04 UTC）：31 kernels+15 datasets → 扫描对 123,519 基有 103 wins/273；合并到当前 123,514 时 **100 题严格更短/0 更长，saved 268 → 123,246**（frontier 实算；其中 3 个候选为已合并等长被跳过；1 个 0903 相对 123514 仍 137→135 省2）。public 最好已到 123,246；**本地追平**。
- patch `data/wb_r133/patch.csv` 103 行 len15013 sha `0120436472d42670e4f882d4f3ff363f21d0e29aa80d7bc0e2fcb53db16a7e3b`；frontier vs 123514: `100W/0L saved=268`; candidate sha `5b01fefde81869ba46dfc0fa79081bf14b73b2c1c439a0cf44cfbca89516ab63`；verify valid=true rows=1000 total=123246 n_failures=0；提交一次 **ref 60824894 COMPLETE 123,246**（2027-01-01 16:04:58 UTC = 2027-01-02 00:04:58 CST）。
- 逐题出处：100 个实际变化题 = **georgymamarin two-program-lineages 98 题 + ghazaros kg-state best.csv 2 题**；逐题表 `work/SOURCES_R129_wb_r133.md`；许可证：georgymamarin sources.csv 各源 CC0 1.0/Apache 2.0/see source；kg-state 公开 dataset（随包未单列 license，按来源页）。
- 三表/hint（123,246）：wall **210**、≥44 **320**、max48、mismatch 90（=本轮重算 peak_live 与上轮 123514 regwall 快照不同的题数）、路由 **210/679/111**；hint **26 题/37 步**；LATEST_REF=60824894。
- **2027-01-02 00:50–00:55 CST 直读官线**：榜首 117,976、100 名 121,986、200 名线 122,660、银牌末位410名 123,179、金牌末位25名 120,408（26名120,440）；我们队 jiangyunsheng 第 **953** 名 123,246（Entries≈56）；本地距银牌 **67**、距200名 **586**、距100名 **1260**；MODULES 头更新此线。
- **记录修复**：`MODULES.md` 正文新增“停自研口径”与“mismatch 口径”；`work/SOURCES_R129_wb_r133.md` 逐题出处+许可证；**R128 时间标注更正**：R128 实为 2027-01-01 18:05–18:06 CST 读取/发布（评论 18:06:09），此前写 18:35–18:40 有误，以 GitHub 时间与本地执行时刻为准。
- 五板块：①无；②无；③无（停自研）；④重组 −268（对 123514）；⑤记录修复/官线/出处。

## 一百二十五、R130 2027-01-02 06:00 巡检：公开 3 题 −4 → **123,242**（ref 60835869 COMPLETE，追平公开最好）；停自研只合并；06:35 官线更新

- 沿用 ginger 12-30 23:50「先停自研、只合并公开」；本轮未跑自研/构造。
- **公开波次**（`wb_r134`，cutoff 2027-01-01 16:04 UTC）：31 kernels+13 datasets（跳 dariushafshar/aaravagarwal）→ 214 files/128 表/87,616 行 → **3 题 −4 → 123,242**：0105 133→131、0194 137→136、0666 134→133（goodpjw2008 dag-lns programs 等公开多源；只取严格更短并回放）。
- patch `data/wb_r134/patch.csv` n=3 len=400 sha `4bb35e3ca82159524319430ff9f0791457d33a985baa9f95eed5e9419689fe53`；candidate sha `5260ac18a4a4e935921e4e84327771d200b5c5e5918d630ddc0622718666304e`；verify valid=true rows=1000 total=123242 n_failures=0；提交一次 **ref 60835869 COMPLETE 123,242**（2027-01-01 22:04:13 UTC = 2027-01-02 06:04:13 CST）。
- 三表/hint（123,242）：wall **210**、≥44 **323**、max48、mismatch 3（相对 123246 regwall peak 变化）、路由 **210/679/111**；hint **26 题/37 步**；LATEST_REF=60835869。
- **2027-01-02 06:35–06:40 CST 直读官线**：榜首 117,976、100 名 121,953、200 名线 122,647、银牌末位410名 123,169、金牌末位25名 120,349（26名120,408）；我们队 jiangyunsheng 第 **941** 名 123,242（Entries≈57）；本地距银牌 **73**、距200名 **595**、距100名 **1289**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −4；⑤三表/官线/台账。

## 一百二十六、R131 2027-01-02 12:00 巡检：公开 5 题 −7 → **123,235**（ref 60849247 COMPLETE，追平公开最好）；停自研只合并；12:35 官线更新

- 沿用 ginger 12-30 23:50「先停自研、只合并公开」；本轮未跑自研/构造。
- **公开波次**（`wb_r135`，cutoff 2027-01-01 22:04 UTC）：22 kernels+12 datasets（跳 haileycheng）→ 86 files/45 表/48,674 行 → **5 题 −7 → 123,235**：0133 196→193、0141 112→111、0410 165→164、0422 150→149、0585 163→162（georgymamarin two-program-lineages 等多源；只取严格更短并回放）。
- patch `data/wb_r135/patch.csv` n=5 len=779 sha `d559c8d3c20125e5368c704dcf3f8a8ad96eb52e04ff7f5a35fc84b7a1be7865`；candidate sha `517f4770b7fa60ed5300b8aad853a582eeb74a1dbb9407a3579d8c9240f8f367`；verify valid=true rows=1000 total=123235 n_failures=0；提交一次 **ref 60849247 COMPLETE 123,235**（2027-01-02 04:03:21 UTC = 12:03:21 CST）。
- 三表/hint（123,235）：wall **212**、≥44 **324**、max48、mismatch 3（相对 123242 regwall peak 变化）、路由 **212/677/111**；hint **26 题/37 步**；LATEST_REF=60849247。
- **2027-01-02 12:35–12:40 CST 直读官线**：榜首 117,976、100 名 121,936、200 名线 122,629、银牌末位410名 123,153、金牌末位25名 120,338（26名120,349）；我们队 jiangyunsheng 第 **1047** 名 123,235（Entries≈58）；本地距银牌 **82**、距200名 **606**、距100名 **1299**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −7；⑤三表/官线/台账。

## 一百二十七、R132 2027-01-02 18:00 巡检：公开 2 题 −3 → **123,232**（ref 60861482 COMPLETE，追平公开最好）；停自研只合并；18:35 官线更新

- 沿用 ginger 12-30 23:50「先停自研、只合并公开」；本轮未跑自研/构造。
- **公开波次**（`wb_r136`，cutoff 2027-01-02 04:04 UTC）：30 kernels+15 datasets（跳 labring）→ 231 files/129 表/87,644 行 → **2 题 −3 → 123,232**：0847 160→158、0875 150→149（goodpjw2008 dag-lns programs、georgymamarin 等多源；只取严格更短并回放）。
- patch `data/wb_r136/patch.csv` n=2 len=307 sha `a21d06238bbac6b567cf2d2604438bc3f1c0d0dc48624da73653d08ac470e54a`；candidate sha `677a8f66a24d460efe8a4deb3f649477384dff4bb72f4fc3411f0e77edb45071`；verify valid=true rows=1000 total=123232 n_failures=0；提交一次 **ref 60861482 COMPLETE 123,232**（2027-01-02 10:04:17 UTC = 18:04:17 CST）。
- 三表/hint（123,232）：wall **212**、≥44 **324**、max48、mismatch 2（相对 123235 regwall peak 变化）、路由 **212/677/111**；hint **26 题/37 步**；LATEST_REF=60861482。
- **2027-01-02 18:35–18:40 CST 直读官线**：榜首 117,976、100 名 121,848、200 名线 122,613、银牌末位410名 123,142、金牌末位25名 120,324（26名120,349）；我们队 jiangyunsheng 第 **1035** 名 123,232（Entries≈59）；本地距银牌 **90**、距200名 **619**、距100名 **1384**；MODULES 头已更新此线。
- 五板块：①无；②无；③无（停自研）；④重组 −3；⑤三表/官线/台账。

