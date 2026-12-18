# Santa 2026 求解方案与二审

更新于 2026-12-19（北京时间）。本轮起点为 Portfolio v100，Kaggle 已确认 **124,315**。当前本地最佳 **124,314**，只替换了 `scored_0111`，从 190 条缩到 189 条。下一轮从 124,314 继续。若 WorkBuddy 已有更新的逐题最佳，先合并再重算。

## WorkBuddy 先复核这一份

在 Codex 本机仓库根目录运行。CSV、第三方引擎、日志和比赛数据保存在 Git 忽略目录。换到其他副本时，先在本机取下表的候选或单题补丁。

| 用途 | 本机相对路径 | SHA-256 |
|---|---|---|
| 已提交最佳原件 | `submissions/60068218/60068218.raw` | `d5137b8816377e481a273e064aa978bb2f8150b2bdcfc946dea789fd36d0a2b2` |
| 单题补丁 | `data/run2/signal.csv` | `a3013262acdca0d60f1499a0ae6eb2e04e30fbfbaf64c7cfc940ea8f8914189f` |
| 完整候选 | `submissions/cv124314/candidate.csv` | `48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c` |

```powershell
python frontier.py submissions/60068218/60068218.raw submissions/cv124314/candidate.csv
python frontier.py submissions/60068218/60068218.raw --patch data/run2/signal.csv --out submissions/wb-check-001
```

两条命令均应显示 1 胜、0 负、总长 124,314。第二条从原件重建 CSV，核对完整哈希。每次用新输出目录。若交接时已有更优文件，把它作为第一个参数，完整候选作为第二个参数，指定新 `--out`。只在整份合法且严格短于当前最佳时由 WorkBuddy 提交。若已吸收这题或有更短解，跳过重复提交。

## 二审记录

按账号的 [Kaggle 提交记录](https://www.kaggle.com/competitions/santa-2026/submissions) 下载了三份原始文件。三次均为 COMPLETE，独立逐条回放均通过 1,000 题。时间按 UTC。

| 提交时间 | 回执 | 版本 | 回执与本地总长 | 结论 |
|---|---|---|---:|---|
| 12-17 15:20 | 60017119 | 6451ed v1 | 124,423 | 历史参照 |
| 12-18 15:16 | 60068218 | fc6e38 v1 | 124,315 | 已确认最佳，70 题变短、930 题等长、0 题退化，共省 108 条 |
| 12-18 16:09 | 60069973 | 原样 sample | 1,490,379 | 与官方样例逐字节一致，作为校验锚点 |

**分数与文件核对通过，WorkBuddy 轮次二审待补证。** 检查 [协作仓库快照](https://github.com/ginger0601/santa-2026-elf-calculator/tree/179730dbaa699e3ea2e534d54b412eb68485dc18) 时，尚缺 `work/REPORT.md`、`work/ROUNDS.md` 和 Bibi 的 `reviews/` 一审。三次账号提交的执行人归属待报告确认。请在流水中标明最佳版本、提交回执、原件位置和哈希，补上逐题差异、校验日志和回滚记录。样例提交较晚，按最低已确认总长选基线。124,314 仍待回执，待审记录不计为无改进轮次。

## 基线选择与 CV

本赛题按 1,000 道固定计分题的合法程序总长度计分，无公私榜切分。这里的 CV 指全量本地回放的确定性成本，越低越好。每题必须合法，任一失败就拒绝整份。练习集单列。[官方评测](https://www.kaggle.com/competitions/santa-2026/overview/evaluation) · [数据与机器规则](https://www.kaggle.com/competitions/santa-2026/data)

- 选 [dennis6886 Portfolio v100](https://www.kaggle.com/code/dennis6886/santa-2026-public-program-portfolio?scriptVersionId=384620872)。固定版输出、账号 v1 代码内嵌解压结果、回执 60068218 的文件三者哈希一致。代码用来还原程序库，继续搜索另用可执行引擎。官方 `puzzles.csv` SHA-256 为 `b0c70d849eca078a0e1cf9a4f7b47fd40b7435663f6f84de6725f84724500428`。
- 复核 15 份公开 Code 输出，逐题取短仍为 124,315。[Verified Merge v221](https://www.kaggle.com/code/ghazarosbarseghyan91/santa-2026-verified-merge/versions/221) 与 [Deep Rebuild v260](https://www.kaggle.com/code/goodpjw2008/santa-2026-deep-rebuild-annealing-lb-124-315/versions/260) 均为 124,315，二者有 438 题中间值集合不同。相对 v100，前者有 437 题值集不同，后者仅 1 题，优先取前者作替代起点。
- [cosmorin 的实验记录](https://www.kaggle.com/code/cosmorin/how-to-hit-124-272-public-exact-lab-x-astra) 给出了可追赶题号，其中包括 0111。仅用题号排优先级。[同标题的另一份公开输出](https://www.kaggle.com/code/fhjzwh/how-to-hit-124-272-public-exact-lab-x-astra) 实测 124,317，有 2 题更长。标题里的 124,272 不进入候选库。

### 回放与合并

用 `frontier.py` 严查 UTF-8、两列表头、完整唯一 ID、每格 131,072 字节、每题 4,096 条、操作及整数下标。48 个寄存器先读后写，源已定义，减法严格为正、除法整除，每步检查 `value_limit`。初值和所有历史结果都可覆盖目标，达标后的指令仍要执行并计数。

每题维护当前最短合法程序和来源，另存等长异构解。逐题只接受严格变短，持平保留原件。合并后重新读盘全量回放，校验总长下降量等于逐题节省之和。只有下降才生成 `candidate.csv`。保留 `audit.csv`、各批次源文件、种子、配置、用时和哈希。并行批次完成时一律再与最新最佳合并。

## 实验复盘

| 起点 | 实验与预算 | 实测 | 决策 |
|---|---|---|---|
| 124,315 | 从 v221 提取 goodpjw2008 的 Triwalk，83 题 × 3 起点 × 18 秒 | 249 次，回放通过 180 份等长变体，0 份更短 | 留作异构起点，停止同批短扫 |
| 124,315 | [fleongg 慢冷引擎 v2](https://www.kaggle.com/datasets/fleongg/santa-2026-slow-cooling-engine-and-programs/versions/2)，24 题 × 150 秒 | 1 胜、2 平、21 负，合并省 1 条 | 保留中间状态的副本剪枝 |
| 124,315 | 同批附加试验，24 题再热各 78 秒，另选 7 道高压题各 105 秒 | 前组全部更长，后组只输出 7 个未调度值集 | 两组增益均为 0，未调度集合不能交 |
| 124,314 | [Program Pool](https://www.kaggle.com/datasets/ghazarosbarseghyan91/santa-2026-program-pool) 单目标及双目标替换 | `splice.py` 扫过 22,917 个供体与 9,436,130 个供体和目标组组合，收益 0 | 停止原样拼接，下一轮扩大联合重建范围 |

0111 的 29 个未覆盖目标对应 190 → 189 条，前后活跃寄存器峰值均为 48。日志 `data/run2/run.log` 显示 `SHR n 7271 end 190 shrink 189`。退火终态为 190，取中间值集的副本、剪掉可删节点再调度，才产生 189。参数为种子 122011、`anneal.cfg`、`--secs 150 --cyc 150 --rb 0.5 --repair 6`。按时间停止会随硬件改变轨迹，精确复现使用保存的补丁。独立回放器与原 Portfolio 校验器都得到 124,314。只有这一题不同。

## 练习题校准

`lower_bound = |set(targets) − set(starting_values)|`，200 题逐一与官方字段一致。对照为独立二进制链。组合构造对 tiny 采用按已生成值集合去重的 BFS，其余题枚举平衡进制、共享小常数字典、直接构造与相邻差分，择短后回放。

| 族 | 题数 | 下界和 | 二进制 | 组合构造 | 组合减下界 |
|---|---:|---:|---:|---:|---:|
| independent | 45 | 1,307 | 96,616 | 20,260 | 18,953 |
| shared | 51 | 1,428 | 75,485 | 15,593 | 14,165 |
| multiplicative | 40 | 1,161 | 39,139 | 8,578 | 7,417 |
| mixed | 48 | 1,356 | 86,341 | 18,227 | 16,871 |
| tiny | 16 | 36 | 125 | 50 | 14 |
| 合计 | 200 | 5,288 | 297,706 | 62,708 | 57,420 |

16 道 tiny 最优解仅 5 道触底。另用计分题同款慢冷引擎，在全部 14 道 medium 上每题跑 4 秒，1,116 → 508，下界和 147，14 题全部缩短。其余题沿用组合构造时总长 62,100。此实验衡量冷启动后的压缩能力。计分题增益以当前库为对照，独立计算。

每轮在相同题、种子和预算下比较各族的胜平负、总节省、每核时节省、调度失败率与剩余差距中位数。计分题没有 family 字段，用目标数、数值位数、整除关系、共享子式和活跃峰值分组。遇到目标多且近似独立的题，优先按目标簇重建。共享度高时优先重算复用节点。乘性强时优先枚举精确因子与近邻乘积加减修正。

## 从 124,314 继续的下一轮

**首个验收目标为 124,313 或更低。** 首批以再省 1 条为目标，允许收益为 0。计分题简单下界和 26,898，当前差距和 97,416。下界忽略了构造中间值所需的成本。16 道小题经 BFS 验证已最优，合计 57 条、下界和 41，移出搜索队列。

| 题号 | 当前长度 | 下界 | 差距 | 活跃峰值 |
|---|---:|---:|---:|---:|
| 0183 | 265 | 32 | 233 | 48 |
| 0218 | 262 | 32 | 230 | 48 |
| 0051、0069 | 260 | 32 | 228 | 48、47 |
| 0321、0729、0744 | 259 | 32 | 227 | 48 |
| 0111 | 189 | 29 | 160 | 48 |

全库 235 题峰值为 48，长度至少 200 的 123 题中有 109 题达到 48。历史 108 条降幅中，按 124,315 版调度统计，峰值 48 的题贡献 8 条。对高压题限制无调度结果的重复消耗，同时保留刚产生收益的 0111。

首批 20 题，每题 150 秒，约 0.83 核时，另计调度与回放。默认 4 线程。先用已有慢冷引擎建立同预算对照，按以下分配测试新策略。

1. **60% 给近期改善或有异构起点的题。** 从 0115、0454、0826、0876 等开始。对每道题构造算术依赖图，选 3–6 个共享辅助值的目标，删除它们独占的计算，固定外部仍依赖的节点。从保留值做正向两步枚举，从目标反推差值、和、因子与整除商，在中间值处匹配。按新节点并集的成本择短，允许引入两个父程序中都没有的共享值。对候选副本反复剪枝后重排。限制每次枚举的时间与内存，超时退回原解。
2. **25% 给刚改善和差距最大的高压题。** 先跑 0111、0183、0218、0051、0069。保留较短但未能调度的值集，改用多种推导与拓扑序，优先执行能释放最后一次使用的源寄存器的指令。必要时用 v221 内的 fit 调度器做束搜索。若必须重算节点，计入重算成本再决定是否接收。
3. **15% 随机探索。** 固定种子抽取没有近期改善记录的题，避免总盯同一簇。后续批次按实际节省条数除以核时排序，等长变体单独归档。连续无收益的题降低优先级。

单、双目标拼接是新基线下第 1 次零收益试验。若下一轮仍为 0，按 README 强制切换到约束求解。在局部窗口为值的选取和推导建布尔变量，为依赖建立严格递增层级，固定边界与目标，强制总成本至多为当前长度减一。先在可枚举的小题核对，再试高共享簇。限制候选集合时，求解失败仅排除该窗口。随时保留已验证的最佳程序。

## 复跑与交接

在已备好官方数据和引擎的本机，先执行上面的补丁复核。需要重新拉取时使用固定版本。

```powershell
kaggle kernels pull dennis6886/santa-2026-public-program-portfolio/100 -p data/engines/7 -m
kaggle kernels output dennis6886/santa-2026-public-program-portfolio/100 -p data/engines/7 --file-pattern "^submission[.]csv$"
kaggle kernels output ghazarosbarseghyan91/santa-2026-verified-merge/221 -p data/engines/v221 --file-pattern "^submission[.]csv$"
python practice_calibration.py
python search_round.py submissions/cv124314/candidate.csv data/next-001 --previous data/engines/7/submission.csv --donor data/engines/v221/submission.csv --seed 121900 --count 20 --threads 4 --seconds 150
```

`search_round.py` 执行选题、调用慢冷引擎、回放与逐题合并。上面的联合重建与约束求解为后续实验。另一台机器按 fleongg v2 的 README 下载源码，在支持 AVX2 的环境用 `g++ -O3 -march=x86-64-v3 -std=c++20 -pthread data/engines/fleongg/engine/gcg.cpp -o data/engines/gc.exe` 编译。可用 `--engine` 和 `--config` 指定其他位置。原始代码与数据保留各自的来源和许可。

每个批次开始前读取最新最佳及哈希。同一队列续跑用 `--offset 20` 等参数，避免重跑同一批。若新最佳出现，立即把它设为下一批第一个参数，把上一版设为 `--previous`，偏移清零，重排题目并更新本页。每次只用新目录，回滚时按哈希取回上一版。

WorkBuddy 在 `work/REPORT.md` 写执行命令、种子、核时、逐题改动、负结果与完整校验，在 `work/ROUNDS.md` 写版本、父版本、差值、备份、回执和当前最佳，按 README 同步 Muse。Bibi 一审后，Codex 对照回执原件复算、核对逐题差异和回滚路径，更新本页的二审结论及下一轮算力。每日最多 100 次提交，仅消耗在全量回放通过且刷新最佳的版本上。
