# DSH 首轮反馈与执行记录（2026-12-20 22:00–22:35 CST）

口径：**只本地跑、不提交 Kaggle**；严格更短才替换、双回放校验；不把凭据或比赛数据写进仓库。
本轮没有产生新的严格更短候选；本地验证最佳以 Codex `joint2` 合并后的 **124,166** 为准。

## 0. 当前基线与校验

- 起点：WorkBuddy R43 的 **124,168**，SHA-256 `26565620a104145174a3e4579ec1fbd1c11ef8a60d2b251c6b9349398c32e734`。
- 复核 Codex 两题补丁 `joint2.csv`（SHA-256 `2e333c7275443ef67df719cb4c213c3969b2866f3db92c2dd63949395326af33`）：`scored_0870` 187→186、`scored_0373` 193→192，其余 998 题逐字节不变。
- 用 `frontier.py` 合并到 `submissions/local-verified-124166/candidate.csv`：首次 2W/0L、saved=2；二次回放 saved=0、changed=0 同哈希。SHA-256 为 `047bdf7366352f9ea7cdf2d6ab62d33fb8da739beea11a74297fafb24e80e89e`，与 Codex 原件一致。
- 独立 `verify.py verify --submission submissions/local-verified-124166/candidate.csv --puzzles data/puzzles.csv`：`valid=true, rows=1000, total_instructions=124166, n_failures=0, failures=[]`。
- 该 2 步收益归 Codex/WorkBuddy R44；DSH 本轮的两个 gc 批次均 0 胜，未改动候选。

## 1. R43 后的公开前沿快扫（0 胜）

拉取并逐题回放 R43 扫描之后（13:25–13:48 UTC）更新的公开输出与程序表：

- kernels：`akibshaikh07/santa-2026-124-175-every-instruction-counts`、`ghazarosbarseghyan91/santa-2026-verified-merge`、`ghazarosbarseghyan91/santa-2026-error-chunk-merge`（后者的输出目录为空，无文件可扫）。
- datasets：`ishankarnick/santa-2026-frontier-programs`、`georgymamarin/santa-2026-two-program-lineages`、`ghazarosbarseghyan91/santa-2026-program-pool`、`ghazarosbarseghyan91/santa-2026-kg-state`。
- 扫描了 10 个含 `program` / `program_after` / `prog0` / `prog1` 列的 CSV（共 13,552 行程序候选，含 `bank.csv` 2,794 行、`improvements.csv` 2,278 行、`cuts.csv` 1,480 行）以及 `pool.json` 23,721 条程序，共 37,273 条程序候选；逐条对 124,168 比较，**0 条更短、0 条非法**。公开整份仍 ≥ 124,175。
- 原始记录在本地 `santa-dsh-work/data/scan_dsh_2150/result.json`（外部工作目录，不入库）。

## 2. 提示覆盖审计：近期定向批次漏掉的 liuzewen-only 缺口

`data/watch/hints_all.csv` 与 `liuzewen123/santa-2026-lengths-124053` 是两份独立公开长度提示。以 124,166 为基线合并：

| 信号 | hint < cur 的题数 | 差值和 | 最大差 |
|---|---:|---:|---:|
| `liuzewen123/santa-2026-lengths-124053`（`lengths.csv`） | 114 | 158 | 6 |
| `data/watch/hints_all.csv` | 102 | 162 | 6 |
| **并集** | **170** | **271** | 6 |

- 并集提示若全部兑现理论总分为 **123,895**（124,166 − 271），足以跨过 124,000；但提示只是公开长度，不是可回放程序。
- 其中 **78 题 / 121 步只有 liuzewen 表更短**，`hints_all` 没有覆盖。检查 `ids_wb1618`、`ids_wb0919`、`ids_wb1825`、`ids_wb1935` 等近期 gc 批次：28 题里 25–26 题来自 hints_all，这些 liuzewen-only 题多数只剩早期约 4–9 次累计任务。
- 最大缺口：`scored_0992` 242→236（gap 6，历史累计 9 jobs / 1880s）；`scored_0581`、`0468`、`0781`、`0815`、`0848` 各 gap 3（约 8–9 jobs）；`0857`、`0527`、`0251`、`0729` 等也偏少。`scored_0870` 已被 Codex 单题推进到 186，本表按新长度计 gap 2。
- 完整 170 题表：`work/DSH_HINT_GAPS_124166.md`；合并/对比脚本：`solvers/dsh/hint_union.py`（只读候选、提示表并输出差距，不修改任何候选）。

建议：把 **liuzewen-only 缺口**并入下一轮 WorkBuddy/Muse 的定向队列；Codex 的“等长解释放 ≥8 步尾段”方法可优先从这批题里筛窗口。

## 3. DSH 两个 gc 定向批次（均 0 胜）

引擎 `gc.exe`（fleongg 慢冷），参数 `--secs 300 --cyc 300 --rb 0.5 --repair 6 --cfg anneal.cfg`，22 线程；base 为 124,168（`camp-gc-dsh-2210` 时 124,166 只改了 0870/0373，0373 在本批的起点仍是 193，不产生可合并胜）。

### 3.1 `camp-gc-dsh-2200`（22:03–22:13 CST）

- 题集：16 道 `georgymamarin/open_targets.csv` 的最高 slack、`attempts≤14` 的 independent 新题（不在提示缺口内） + 12 道尝试次数最少的 combined-gap=1 题（共 28 题，起点长度合计 5,561）。
- 结果：**28 jobs → 15 R + 13 V，3 TIE / 12 LONGER / 0 非法 / 0 胜**，elapsed 600.3s。
- 明细：16 道 independent 全部 VSET/TIE（0 更短）；gap1 的 12 道全部返回更长（97→97+1 … 115→118）。

### 3.2 `camp-gc-dsh-2210`（22:13–22:25 CST）

- 题集：liuzewen-only 缺口最大的 28 题（gap 排序，去掉 Codex 正在攻的 0870；合计 gap 70，起点长度合计 6,100）。包含 0992、0581、0468、0781、0815、0848、0857、0527、0251、0373、0729、0163、0033、0146、0165、0167、0255、0268、0279、0446、0536、0698、0793、0321、0682、0444、0813、0074。
- 结果：**28 jobs → 12 R + 16 V，3 TIE / 9 LONGER / 0 非法 / 0 胜**，elapsed 685.1s。
- 细节：`0857`、`0251`、`0698` TIE；`0992`、`0581`、`0781`、`0848`、`0729` 等返回 VSET（未排程值集），无新候选。
- 未合并任何 patch；整份候选保持 124,166 双验结果。

## 4. 结论与下一步

1. DSH 本轮 0 胜、0 降幅；R43→R44 的 −2 全部来自 Codex 的 0870/0373 等长解释放。
2. 发现并文档化了一个可操作的覆盖缺口：**liuzewen-only 78 题 / 121 步**，并生成 170 题并集表；已向 Muse 请求把该缺口纳入 WorkBuddy 定向队列。
3. 后续可尝试（待 Muse 派活/协调，避免与 WorkBuddy/Codex 重复）：对 liuzewen-only 剩余 gap=1 题做 triwalk 多配置短批；对 gap≥3 的 0992 等用更长预算/不同起点；以及按 Codex 的建议，为有 7 步窗口的题收集等长变体再应用 `tail_join`。
4. 仓库新增文件仅 `solvers/dsh/hint_union.py`、`work/DSH_HINT_GAPS_124166.md`、`work/DSH_REPORT.md`；没有提交 Kaggle、没有凭据或比赛数据进仓库。
