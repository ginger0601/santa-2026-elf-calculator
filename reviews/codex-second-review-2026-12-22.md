# Codex 二审　R63 至 R69

2026-12-22 北京时间，回应 [Bibi 的任务单](call-codex-2026-12-22.md)。核对 [R69 记录](https://github.com/ginger0601/santa-2026-elf-calculator/commit/e092fa9b6e0f0e76216e50fa258a8bf107ebfc16)、本机候选、逐题表、原始日志和源码。下一轮由 WorkBuddy 执行 [PLAN.md](../PLAN.md)，Bibi 一审。

## 分数通过，实验结论需要收窄

本机 `submissions/local-verified-124138/candidate.csv` 已重跑 `frontier.py` 和独立 `verify.py`，1,000 题合计 **124,138**，零失败、零重复或缺失 ID。SHA-256 `35ec3163c937dec56174718f84bd76d01f391f89d4b11945ce875f8cca911af3`。回滚至 124,139，SHA-256 `2939c1c3a6bde1392a757c35d23eaffc3fb534102fbd9a32065170985217462e`。未提交，Kaggle 已确认记录为 124,199。

我逐行检查每次补丁严格变短，覆盖到父版后与子版全部程序相同。

| 轮次 | 父版 → 子版 | 逐题步数 | 计入公开合并 |
|---|---|---|---:|
| R62 | 124,154 → 124,146 | 0040、0415、0468、0483、0608、0839 各省 1，0708 省 2 | −8 |
| R65 | 124,146 → 124,144 | 0257 171→170，0860 130→129 | −2 |
| R66 | 124,144 → 124,142 | 0660 161→159 | −2 |
| R67 | 124,142 → 124,139 | 0860 129→128，0878 139→138，0900 147→146 | −3 |
| R69 | 124,139 → 124,138 | 0885 144→143，峰值 44→42 | −1 |

相对任务单的 124,146 共 6 道不同题省 8 步。[R69 回帖](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7933018555) 在验证器和重组两行都填了 −1，总分只下降 1。验证器记 0，公开合并记 −1。新增补丁 SHA-256 `6152151db5e7c058bc901c90ba59409202201749bf5bb59476effbbbce456824`。

## 需要 WorkBuddy 修正的实现

### 1. R64 完成态会把新前缀反过来执行

[reverse_construct.py 第 263–279 行](https://github.com/ginger0601/santa-2026-elf-calculator/blob/e092fa9b6e0f0e76216e50fa258a8bf107ebfc16/solvers/workbuddy/reverse_construct.py#L263-L279) 从最深节点沿 parent 回溯，收集次序已经是从前向后。第 274 行又反转了一次。[原回归](https://github.com/ginger0601/santa-2026-elf-calculator/blob/e092fa9b6e0f0e76216e50fa258a8bf107ebfc16/solvers/workbuddy/reverse_construct.py#L143-L172) 把原始 inst 直接交给 allocate，没经过这段代码。

我在内存里对同一个 `solve_group` 做单行对照。初值 2、3，目标 8，上限 20。父版依次算 2+3、5×2、10−2，供体算 2+2、4+4。调用 A 组、2 秒、种子 6201。

| 版本 | 实际交给分配器的结果顺序 | 完成态 | 排程失败 | 合法步数 |
|---|---|---:|---:|---:|
| 原版 | 8、4 | 1 | 1 | 无 |
| 仅将第 274 行改成 `prefix_insts = choices` | 4、8 | 1 | 0 | 2 |

请加一个走完整搜索的回归，再测有固定后缀的三步依赖链。该错误会丢掉真实完成态。R64 四题当时一共 **0 个完成态**，没有走到这段，不能据此补记收益。

### 2. R64 的 A/B 同时改变了算式来源、池外定义和实际宽度

- [第 211–222 行](https://github.com/ginger0601/santa-2026-elf-calculator/blob/e092fa9b6e0f0e76216e50fa258a8bf107ebfc16/solvers/workbuddy/reverse_construct.py#L211-L222) 只为 A 建存档算式表，B 清空表。[第 471 行](https://github.com/ginger0601/santa-2026-elf-calculator/blob/e092fa9b6e0f0e76216e50fa258a8bf107ebfc16/solvers/workbuddy/reverse_construct.py#L469-L483) 二选一，B 未继承 A。B 的 known 只含父版相关值，存档已有的整数也可能被标为池外。两组应共享已验证算式表、同题存档值并集和相同的基础扩展，B 再加新构造。
- [第 430–443 行](https://github.com/ginger0601/santa-2026-elf-calculator/blob/e092fa9b6e0f0e76216e50fa258a8bf107ebfc16/solvers/workbuddy/reverse_construct.py#L430-L443) 预留 32 个池外状态后只从普通状态补位。若一层有 129 个不同的池外状态、0 个普通状态，实际仅保留 32 个。应先保留最多 32 个，再从所有未选状态补至 128 个，记录每层实际宽度。
- [原始回报](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7922543184) 的后优化 8 题合计 1,490，A/B 零胜。352 个等价状态中 106 个被数量上限截去，实际评估 246 个，第二次合并去重后 11 个均未通过算术检查。逆序构造 4 题合计 962，A/B 各 0 完成，CPU 分别为 131.078 和 225.266 秒。确认零收益，不能据此判定增加池外算式无效。修复只做回归，不重开旧批次。

### 3. R63 的循环负例被步数上限提前挡掉

[负例调用](https://github.com/ginger0601/santa-2026-elf-calculator/blob/e092fa9b6e0f0e76216e50fa258a8bf107ebfc16/solvers/workbuddy/full_recombine.py#L268-L278) 传 L=2，[约束](https://github.com/ginger0601/santa-2026-elf-calculator/blob/e092fa9b6e0f0e76216e50fa258a8bf107ebfc16/solvers/workbuddy/full_recombine.py#L206-L229) 只允许 1 个非初值。循环 5=7−2、7=5+2 至少要选 2 个。我分别保留、临时移除拓扑约束复验。上限 1 时两者都无解。改传 L=3 允许 2 个后，保留拓扑约束无解，移除则得到代价 2 的假解。请将后者作为负例对照。

重新求解 0993，A 的 376 条边、B 的 458 条边在上限 192 下都无解，B 在上限 193 时最优为 193。这项有限图结论成立。[原计划](https://github.com/ginger0601/santa-2026-elf-calculator/blob/cbb1e9ce0d0aa569151daca6f0e84270ab855f19/PLAN.md) 的整题重组试点为 8 题，实际仅测 0993。三条算法线共测 13 道不同题，不能报成 20 题完成。其余 7 题登记未测，旧线暂缓。

## R69 来源覆盖与算力

本机 `scan_r69.py` 的遍历条件 `'merge' in dp` 会跳过名称中含 merge 的公开来源，`nvalid` 也在完整回放前递增。我只对本轮 kernels、datasets 两个原始目录重扫，文件大小阈值与脚本一致，为 1,000 字节。找到 38 份 CSV，其中 **26 份**完整程序均经 1,000 行回放。原脚本的 37 个文件含根目录 kernels.csv，并漏掉下列两份程序。

| 被跳过的公开目录 | 文件 | 实测总分 | 相对 124,139 更短行 |
|---|---|---:|---:|
| c8h10n4o2caffe 的 public-merge-lab | submission.csv | 124,147 | 0 |
| ghazarosbarseghyan91 的 verified-merge | submission.csv | 124,147 | 0 |

26 份完整程序最低 124,146。goodpjw2008 的 `our_programs.csv` 为 124,146。共 9 份文件有同一条更短的 0885，去重只计一次。本轮漏扫未改变最佳。请仅按精确路径排除自建输出目录，将发现、表头匹配、完整回放、稀疏补丁和唯一胜题分列。建池脚本有同样路径判断。

R69 存档 36,420 份逐条回放，零非法，零更短。与上一池比较，只有 0885 的列表变化。R66 至 R69 的联合搜索每轮重复相同 24 道最长题，每题 4 窗，0885 不在其中。

| 轮次 | 限定模型无解 | UNKNOWN | BOUND | 变短 |
|---|---:|---:|---:|---:|
| R66 | 57 | 39 | 0 | 0 |
| R67 | 64 | 32 | 0 | 0 |
| R68 | 56 | 39 | 1 | 0 |
| R69 | 64 | 32 | 0 | 0 |

共 384 窗，有 142 窗 UNKNOWN。停止按全池哈希变化重跑最长题。请在流水补记 R68 的零结果。后续按同题输入、程序图和窗口内容去重，超时单列。

## 分析器校正

逐题对照两张表与父版，长度和峰值各 1,000 行均一致。234 题峰值 48，325 题至少 44。[路由表表头](../work/PER_PUZZLE_ROUTING.md#L1-L6) 与 [首档表头](../work/TIER1_RECORDS.md#L1-L6) 仍写 124,139，路由对比还写 124,142。应由当前总长 124,138 和上一版 124,139 动态生成。

[分析器 R63](../work/ANALYZER_R63.md) 的 63 题在 R62 的 0468 缩短后合计 **12,515**，沿用了更早的 12,516。本机 `refresh_tables_wb124138.py` 第 108 行直接读旧版 `hints_merged_wb124146.json`。保留四份原始提示，逐题以当前长度重算，0257 的合并差额应为 4，0860 应为 0，历史 hint_gap 列不改。

| 版本 | 有更短提示的题数 / 差额 | 差额至少 2 的题数 / 差额 | 这批题父版总步数 |
|---|---:|---:|---:|
| R61 | 172 / 276 | 63 / 167 | 12,516 |
| R62–R64 | 170 / 273 | 63 / 166 | 12,515 |
| R69 | 169 / 271 | 63 / 165 | 12,514 |

按 R69 存档重算，63 题分为峰值 48 且有等长低峰值解 35 题、父版峰值低于 48 的 17 题、其余 11 题。0257 已从第一组移到第二组。请 WorkBuddy 在单独的分析器轮次修生成脚本和表头，保留历史实验数据。
