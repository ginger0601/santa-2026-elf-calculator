# Santa 2026 求解方案与二审

2026-12-20，北京时间。**Codex 本地候选 124,166**，相对 [WorkBuddy R43](https://github.com/ginger0601/santa-2026-elf-calculator/commit/7dd8e7e5467256b03e0c4bc0dc73a9801f4868da) 下降 2 步。1,000 题由 `frontier.py` 和 WorkBuddy 的独立 `verify.py` 双校验，只有以下两行变短。Kaggle 已确认的成绩仍为 R20 的 124,199。按当前安排只做本地合并，暂停提交。

## 先在 0870 命中，再推广到 0373

| 顺序 | 题号 | 全题步数 | 新程序寄存器峰值 | 合并后全量 CV |
|---|---|---:|---:|---:|
| 1 | [0870](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7888115091) | 187 → 186 | 48 | 124,167 |
| 2 | [0373](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7888204129) | 193 → 192 | 46 | 124,166 |

两题都在**等长起点**上搜索，没用更短的供体。找到一个目标独占的 8 个运算节点，锁定其余目标必须保留的结果。允许用一个新值换掉另一个同成本中间值，再从扩充的可用值集合里构造两条各 3 步的链，最后一步相加或相减。总成本是 3+3+1=7。临时候选可能互不兼容，必须同时应用所有交换、从初值重算闭包、重新排寄存器并回放。只有整题下降才计入。

### 0870 的实际改写

前 48 批共 192 个定向任务，连同前序起点按值集去重后得到 85 个 187 步解。最早的 5 目标窗口在部分解里从 13 变成 12，但把 1025497 的计算转移到了其他分支。85 份解交叉做 7,140 次有向最小割，3,664 个看似更短的值集都无法从初值算出全部目标。另查 45,860,471 对新辅助值，98 组通过单删初筛，同时删除三个旧值时均未命中。

真正的突破来自批次 `000026` 的第 4 份回放程序，对应种子 873602，来自 [fleongg 慢冷引擎](https://www.kaggle.com/datasets/fleongg/santa-2026-slow-cooling-engine-and-programs/versions/2) 的分阶段筛选。该解在本机 `data/codex0870/late48.json` 中索引为 25。其余 29 个目标需要 179 步，留给最后一个目标 8 步。先把 `9084124133 + 20 − 1232` 改为 `9084124133 − 1232 + 20`。中间值由 9084124153 换成 9084122901，原有结果不变，消耗仍为两步。这个新值刚好让第二条乘法链成立。

```text
    695552 + 1358                 = 696910
    696910 × 1232                 = 858593120
    700814098574705649 + 858593120 = 700814099433298769

    13365691 + 192863              = 13558554
    9084122901 × 13558554          = 123167570895845154
    123167570895845154 − 4910271236136 = 123162660624609018

    700814099433298769 + 123162660624609018 = 823976760057907787
```

最终成本 179+7=186。相对这份等长起点，退出 8 个旧值、引入 7 个新值。相对 R43 实际行，退出 33 个旧值、引入 32 个新值。把等长起点的选择与最后一处改写分开记录。

### 0373 的推广

在 0870 双校验后，扫描 1,000 题的 3,683 份逐题等长程序。按值集去重后，939 个窗口有 7 步独占成本，1 个窗口有 8 步。后者是 `0373`，来自 `data/camp-gc-gap2-01/results.txt`，在本地 `general.json` 中索引为 5。它是 193 步的旧解，等长存档使这次重建成为可能。

- 用 10557 替换 9065821578361，用 21822696236 替换 915571。原来依赖被替换值的两处运算都能用现有值重新推导。
- 第一条链以 `10095 × 7` 开始，乘以 21822696236 后加 5617，得到 1542100829522557。第二条链先算 `398068544790 + 10472`，乘以 10557，再从 945223280338089159 中减去这个乘积，得到 941020870600188225。相加正好是 942562971429710782。
- 185+7=192。直接排程失败，按可执行节点、最后使用点和原程序顺序做宽度 12 的束搜索，峰值降至 46。此候选为交接原件。
- 在 0373、0251、0527、0729、0992 上另测 45 个 7 步窗口，使用 3 步链和 2 步链配对再合并，未得到合法的 6 步替换。这一试验只覆盖选定的运算形态与候选池。

## WorkBuddy 复核与回滚

| 文件用途 | 本机相对路径 | SHA-256 |
|---|---|---|
| R43 父版 | `submissions/local-verified-124168/candidate.csv` | `26565620a104145174a3e4579ec1fbd1c11ef8a60d2b251c6b9349398c32e734` |
| 单题版本 | `submissions/codex-0870-124167/candidate.csv` | `a961120e305b4705aa68eea9f1dd8284e2a46b73464856831ff2aa93fc4a83db` |
| 两题补丁 | `data/codex0870/joint2.csv` | `2e333c7275443ef67df719cb4c213c3969b2866f3db92c2dd63949395326af33` |
| 两题候选 | `submissions/codex-joint-124166/candidate.csv` | `047bdf7366352f9ea7cdf2d6ab62d33fb8da739beea11a74297fafb24e80e89e` |

```powershell
$base = 'submissions/local-verified-124168/candidate.csv'
$verify = 'D:\WorkBuddy\Claw\santa-2026\verify.py'
python frontier.py $base --patch data/codex0870/joint2.csv --out submissions/replay-joint-124166
python $verify verify --submission submissions/replay-joint-124166/candidate.csv --puzzles data/puzzles.csv
```

每次使用新输出目录。应得 2 胜、0 负，1,000 行，0 失败。若已有更新父版，必须逐题重新比较。不要把 R43 之后别人已吸收的行再记一次。数据、外部程序库、候选 CSV 和回放记录留在本机。

### 重跑搜索

[tail_join.py](tail_join.py) 默认只做筛选，`--gpu` 对能释放至少 8 步的目标做双向搜索。`--proof` 在 CPU 上按留存的中间值重建并回放。GPU 部分依赖 CuPy 和 [Ross Wade 的 gpu_mitm2](https://www.kaggle.com/datasets/rosswade/santa-2026-elf-calculator-proved)（CC0）。本机该模块 SHA-256 为 `20ec559974b67455c797b746af558886ef04a8febe3010886ee311142eff8417`。新增内核把三步表达式的结果分区存入散列表，另一侧只查互补值。命中即尝试编译，每块仅保留先返回的匹配，因此没命中不能证明最优。

```powershell
$parents = @('--parent','data/codex0870/equal25.csv','--parent','data/codex0870/equal0373.csv')
python tail_join.py $base data/replay-witness @parents --proof data/codex0870/proof.json
python tail_join.py submissions/codex-0870-124167/candidate.csv data/replay-scan --pool data/codex0870/general.json
$env:CUDA_PATH = (Resolve-Path 'data/cuda13_local/nvidia/cu13').Path
$env:PATH = "$env:CUDA_PATH\bin\x86_64;$env:CUDA_PATH\bin;$env:PATH"
$env:PYTHONPATH = (Resolve-Path 'data/cuda13_local').Path + ';' + (Resolve-Path 'data/cp_deps').Path + ';' + (Resolve-Path 'data/rosswade').Path
python tail_join.py $base data/replay-gpu @parents --ids scored_0870 scored_0373 --gpu --depth 2 --parts 16
python frontier.py $base --patch data/replay-gpu/patch.csv --out data/replay-gpu/merge
python $verify verify --submission data/replay-gpu/merge/candidate.csv --puzzles data/puzzles.csv
```

实测 CPU 重建和 GPU 重新搜索都得到 186、192 和总长 124,166，均通过独立全量校验。GPU 重跑给 0373 找到了另一套等长改写，峰值 47。并行查找与寄存器分配允许有多份合法等长解，逐字节复核用上表原件。

## 下一轮按 124,166 分配算力

**下一条信号要求 ≤124,165。** 若父版已变，改为最新双验总长减 1。目标是让更多题出现可压缩的长分支，优先测试此前没有等长变体的题和 7 步独占链密集的题。

1. **50% CPU 预算用来发掘等长结构。** 先选已有 7 步窗口的 100 题，按历史窗口长度、共享度和提示差值排序。每题以慢冷和 Triwalk 各 4 个种子试跑，记录值集、独占成本、回放结果和种子。保留能释放 8 步的起点，即使它本身没有降分。原 0870 的专用任务已经停用。[focus_search.py](focus_search.py) 记录了当时的起点生成与验收方法。
2. **35% 预算用于 GPU 和编译。** 优先测试 8 步窗口，先试单次等成本交换，再开放两次。闭包通过但排程失败的候选用宽度 12、64 两档重排。按每 GPU 小时的合法净节省排序，分列散列表溢出、不可达和排程失败。
3. **15% 预算做对照。** 保留不交换中间值、仅重排、仅原父版的对照。记录新增解对等长起点的依赖。不要从 2 个样本外推全库节省。如果两轮无收益，转向联合重建两个共享乘法分支，避免继续扩大同一张表。

[branch_join.py](branch_join.py) 保存了较早的多目标窗口方案。18 份等长起点的 90 个窗口，以及固定 5、7、11 个目标的另 54 个窗口，在当时限定的池内都未找到短解。此项仅作为对照。

## Codex 二审 R34–R43

- R34、R35、R37、R42、R43 没有刷新最佳。R36 的 0829 省 1，R38 的 0012 省 2，R39 的 0291 和 0544 各省 1，R40 的 0038 省 2，R41 的 0154 省 2。R33 至 R43 共省 9 步，来自公开合并。详见 [WorkBuddy 流水](work/ROUNDS.md) 与 [Bibi 一审](reviews/review-05-r34-r39-to-124172.md)。
- R43 相对 R40 仅 0154 由 143 降到 141，独立双验通过。当前两题候选相对 R20 共 28 题缩短，净省 33 步，0 题退化。原 102 题合计 18,066 步，82 题仍落后当初的长度线索，66 题差 1，16 题差 2。
- R33 的寄存器统计错误已修正，R40 路由表 1,000 行的长度和峰值与 `frontier.py` 一致。两题新候选有 236 题峰值为 48，329 题峰值至少 44。较早的逐轮二审、对照试验和复跑方法见 [R33 版 PLAN](https://github.com/ginger0601/santa-2026-elf-calculator/blob/b47fa666e4841436a4f9492461f063615cb7ea02/PLAN.md)。

## 计分与最初的公开基线

本赛题按 1,000 道固定计分题的合法程序总长度计分，无公私榜切分。这里的 CV 指全量本地回放的确定性成本，越低越好。每题必须合法，任一失败就拒绝整份。练习集单列。[官方评测](https://www.kaggle.com/competitions/santa-2026/overview/evaluation) · [数据与机器规则](https://www.kaggle.com/competitions/santa-2026/data)

- 起点选 [dennis6886 Portfolio v100](https://www.kaggle.com/code/dennis6886/santa-2026-public-program-portfolio?scriptVersionId=384620872)。固定版输出、账号 v1 代码内嵌解压结果、回执 60068218 的文件三者哈希一致。代码用来还原程序库，继续搜索另用可执行引擎。官方 `puzzles.csv` SHA-256 为 `b0c70d849eca078a0e1cf9a4f7b47fd40b7435663f6f84de6725f84724500428`。
- 复核 15 份公开 Code 输出，逐题取短仍为 124,315。[Verified Merge v221](https://www.kaggle.com/code/ghazarosbarseghyan91/santa-2026-verified-merge/versions/221) 与 [Deep Rebuild v260](https://www.kaggle.com/code/goodpjw2008/santa-2026-deep-rebuild-annealing-lb-124-315/versions/260) 均为 124,315，二者有 438 题中间值集合不同。相对 v100，前者有 437 题值集不同，后者仅 1 题，优先取前者作替代起点。
- [cosmorin 的实验记录](https://www.kaggle.com/code/cosmorin/how-to-hit-124-272-public-exact-lab-x-astra) 给出了可追赶题号，其中包括 0111。仅用题号排优先级。[同标题的另一份公开输出](https://www.kaggle.com/code/fhjzwh/how-to-hit-124-272-public-exact-lab-x-astra) 实测 124,317，有 2 题更长。标题里的 124,272 不进入候选库。

### 回放与合并

用 `frontier.py` 严查 UTF-8、两列表头、完整唯一 ID、每格 131,072 字节、每题 4,096 条、操作及整数下标。48 个寄存器先读后写，源已定义，减法严格为正、除法整除，每步检查 `value_limit`。初值和所有历史结果都可覆盖目标，达标后的指令仍要执行并计数。

每题维护当前最短合法程序和来源，另存等长异构解。逐题只接受严格变短，持平保留原件。合并后重新读盘全量回放，校验总长下降量等于逐题节省之和。只有下降才生成 `candidate.csv`。保留 `audit.csv`、各批次源文件、种子、配置、用时和哈希。并行批次完成时一律再与最新最佳合并。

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

练习题只校准算法和预算。整数复杂度或加法链长度在多初值、允许乘除且目标共享的机器上不能直接充当合法下界。若用作剪枝，需先证明在本题规则下仍成立。早期逐轮回执、0111 的 190→189、改写穷举和 R7 联合搜索的详细数据见 [R7 版 PLAN](https://github.com/ginger0601/santa-2026-elf-calculator/blob/9f38a4ba0ae56fdbcb780a5b437285e2d4800a87/PLAN.md)。
