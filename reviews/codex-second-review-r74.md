# Codex 二审 · MAP-Elites 分档搜索与 R73–R78 增量

2026-12-22 北京时间。对照 [原方案](https://github.com/ginger0601/santa-2026-elf-calculator/blob/72c58f6cc8ecbe3c9e33a303f1163407b6f8329e/PLAN.md)、[WorkBuddy R74 回报](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7940719572)、[搜索实现](../solvers/workbuddy/maped_search.py)、本机状态与逐轨迹原件。

**接受 MAP-Elites 净省 0 步，停止扩题。** 要修正分组统计、后代长度过滤、提示差和算力口径。R73 到 R78 本地 124,126 → **124,122**，4 步全部来自公开合并。新试验见 [PLAN.md](../PLAN.md)。

## 一、R74 逐轨迹复算

原件在本机 `data/wb_maped_r74/`。以 `state.json` 的代、题号、组和槽位关联 `runs/g*/<jid>/*.snap.jsonl` 与 `*.best.json`。核对种子、输入程序摘要、输出条数、回放、各代选中的中间值集以及下一代实际输入。复算选择器时用完整整数集合去重，在 1,206 个不同的「题号、中间值集」上重算单删闭包与分档，使用原代码的长度规则可重建两组选择。

| 指标 | A 按长度 | B 分档 |
|---|---:|---:|
| 槽位 / 独占轨迹 | 360 / 63 | 360 / 63 |
| 合法快照 / 失败快照 | 887 / 553 | 887 / 553 |
| 另有合法 best | 222 | 222 |
| 等长输出条目（含重复） | 199 | 168 |
| 比父版短 / 最短等长 / 仅更长 / 无合法子代，按题 | 0 / 14 / 5 / 5 | 0 / 14 / 5 / 5 |
| 回退父版后 24 题合计 | 5,138 | 5,138 |
| 含共用任务的子进程 CPU 秒 | 6,055.223 | 6,054.521 |

- 720 个名义槽位中 297 对输入和种子完全相同，共用结果。去重后执行 423 条，五代分别 80、86、85、86、86 条。实耗 7,082.301 子进程 CPU 秒，单条最大 17.812，未见超时。特征计算与选择运行于父进程，现有统计未覆盖这些开销。不能据此声称每槽端到端耗时也都小于 20 秒。
- 1,692 条独立快照的 unchanged 都为 1。1,130 条有合法指令，另有 283 份槽级 best。按完整中间值集去重，共 1,159 份不同结果。562 条失败快照的 pruned_cost 相对父版分别是等长 355、长 1 步 146、长至少 2 步 61。**没有一条已经算术变短却单纯被排程阻挡。** 给原值集多排几次不能直接兑现短解。
- 0051、0729、0744、0774、0167 两组都无合法子代。0183、0952、0224、0508、0257 的最短子代分别是 266、201、169、180、172，仍长 1、1、2、2、4 步。0580 的 B 组确实从 205 得到 204，未达到 203。父版回退后的 24 平不能当成每题都构造出了等长解。

## 二、需更正的项目

1. **比较真实的程序内容。** 本机 `summary2.py` 的 ab_differ 比较了来源键。0494 的第三槽两组都名为 `g0s2b`，实际 A 的 n=6、摘要 `cb62fdbad1eeb9ed`，B 的 n=21、摘要 `973abd528b4b0b4f`。五代重选后按完整 H 比，差异题数为 **12、12、13、13、14**，按键得 11、11、12、12、13。真正送进引擎的当代不同输入题数为 **8、12、12、13、13**，最后一次重选没有第六代执行。以后用组别、题号、轨迹号与程序内容确认谱系。
2. **每代都应用长度上限。** [初始化](https://github.com/ginger0601/santa-2026-elf-calculator/blob/c653311b8ccc0be9e06cd38fb1f7e9a39d4caac3/solvers/workbuddy/maped_search.py#L113-L116) 过滤了历史输入，[后代重选](https://github.com/ginger0601/santa-2026-elf-calculator/blob/c653311b8ccc0be9e06cd38fb1f7e9a39d4caac3/solvers/workbuddy/maped_search.py#L358-L390) 漏掉同一检查。独立输出中 5 份超限，按组 A 3、B 4，未入选下一代。补过滤并保留一条超过上限的回归样例即可，不重跑。引擎快照钩子只在执行机，建议一并保留其改动文件、编译参数与哈希。
3. **补齐 R73 失败口径。** [57 项慢冷](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7939255185) 按种子和记录顺序重放，粗起点 24 份更长、9 份 V，父版起点 1 份等长、9 份更长、14 份 V。34 份 R 全合法，另有 23 份 V 只含值集。原文的「0 V/非法」容易漏掉这 23 份。57×1,200 是名义预算，不能代替实测 CPU 总和。
4. **修正当前提示差。** 本机 `data/refresh_tables_wb124122.py` 第 108 行仍加载 124,128 的合并差额。逐行核对 [TIER1_RECORDS](../work/TIER1_RECORDS.md) 差一处，0989 的 merged_hint_gap 应为 0，原始 hint_gap 保留。按 [四份原始提示](../work/ANALYZER_R63.md) 对 124,122 重新取每题非负差，差 1、2、≥3 分别 104、38、24 题，合计 **166 题 265 步**。其中差 ≥2 的 62 题共 161 步。峰值 48 有 234 题，≥44 有 327 题。
5. **补记 R76 零收益。** GitHub 流水由 R75 跳至 R77。本机 `data/wb_r76/` 下两份 wins 文件为空对象，joint 24 题 96 窗，61 个 INFEASIBLE、35 个 UNKNOWN。请按执行日志补记运行状态。R75、R76、R77、R78 本机四批共 384 窗，250 个 INFEASIBLE、134 个 UNKNOWN、零变短。不要继续只给最长 24 题换种子。UNKNOWN 无法证明无解。

## 三、父版、来源与回滚

逐轮回放下列目录中的 `patch.csv`，每次在父版上应用补丁，与对应子版逐题完全相同。验证器和分析器均不另记降分。

| 批次 / 本机 data 目录 | 唯一改善 | 总分 | 核查来源 |
|---|---|---:|---|
| [R74](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7940719572) · wb_r74f | 0504 163→162 | 124,125 | dennis6886、goodpjw2008、ozertuu 等 |
| [R75](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7941587918) · wb_r75 | 0502 150→149 | 124,124 | gamerdsinghvi、ozertuu、sefacicek46 |
| [R77](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7945394995) · wb_r77 | 0660 159→158 | 124,123 | alexchilton、goodpjw2008 等 |
| [R78](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7947216232) · wb_r78 | 0081 110→109 | **124,122** | 公开 124,130 文件与多份同程序数据集 |

对同一 `submissions/local-verified-124122/candidate.csv` 运行 frontier 和独立 verify，1,000 行，0 失败，无缺失、额外或重复 ID，最短 2、最长 265。下面保留 SHA-256 供交叉核对。

| 文件 | SHA-256 |
|---|---|
| 父版 124,122 | `57cdc97ebd39a77b77d1a098096e8e8f5380748c2fab21e1fb2e203cda775fc5` |
| 回滚 124,123 | `e381e26eb7cd48ba3302b1d5059fab672d19b3779b148c7fdf99e69e6a8409ff` |
| R74 state.json | `49f8893d694744099d08d91c53632573d7ba1d77d3b6313a6bd16e5f1acac49f` |
| R74 detail_log.json | `ea84bdd807bd89ac62c9453b685b32339aff385d007cba754b479f41824776a2` |
| 本机 gcsnap.cpp | `180adefe220dcb5fab773c9807381e16963ea57a7b8a79567fec8dbfa7d70178` |
