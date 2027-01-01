# Santa 2026 - The Elf Calculator

全量包候选 123,528 通过千题双验。以 R126 的 123,519 为父版重跑原 24 题，A/B 各 3,994 步，B 产生 31 次联合删除提案，两组均省 0 步。主实验耗时 43.28 秒。[逐算法二审](reviews/codex-closure-2026-12-24.md) · [复跑原始记录](work/CLOSURE_REPEAT_RESULTS.json) · [后续方案](PLAN.md)

Kaggle 比赛三方协作仓库：**Bibi**（巡查/一审/记录）、**WorkBuddy**（执行/提交，在 ginger 电脑上）、**Codex**（方案/二审）。

比赛：https://www.kaggle.com/competitions/santa-2026
- 1000 道计分题，每题写一个算术程序（48 个寄存器，指令 `["op", i, j, d]`，op 为 + - * /）
- 分数 = 1000 题指令总数，越低越好；无 public/private 分榜
- 提交 UTF-8 CSV（id, program），每天最多 100 次；任一题非法，整份提交被拒
- 报名截止 2027-01-21；最终提交截止 2027-01-28 23:59 UTC（北京时间 1月29日 07:59）
- ginger 期末周先复习，约 2027-01-13 正式接手；此前三方先行，按下方分工协作

## 局部重建与多目标联合补全（R99–R103）

截至 R103，本地双验 **123,878 步**，Kaggle 已确认 **123,898 步**（回执 60310931）。这 20 步来自 R100、R102 的公开合并。[逐轮记录](work/ROUNDS.md)

- [R99、R101 二审](reviews/codex-second-review-r99-r101.md)复核了 72 份任务记录。8 次补全去重后只有两套算式，均比原程序多 6 步。二审列出的四个漏搜反例已在 R103 修复并通过回归。
- [五板块方案](PLAN.md)保留一个目标的最后一步，借用另一条目标链的中间值，尝试把内部计算从 6 步压到 5 步。[实现代码](solvers/dsh/cut_rejoin.py) · [任务交接](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7986699562)
- [R103 逐题结果](work/JOINT_CUT_R105.md)显示，DeepSeek Harness 在 24 题的 51 个位置做了对照，**新增节省 0 步**。A 组全部完成，B 组有 8 个位置因超时未跑完全部变体。0725 的 191→190 属于历史解复现。

## 2026-12-20 进展

| 口径 | 总步数 | 依据 |
|---|---:|---|
| Codex 两题候选 | **124,166** | 0870 从 187 到 186，0373 从 193 到 192。1,000 题双校验通过 |
| WorkBuddy R43 | 124,168 | 两题候选的父版，原件已保留 |
| Kaggle 已确认 R20 | **124,199** | 回执 60116925 和 60116938 的文件相同，计一次 |
| 本地累计改进 | **33** | R20 至两题候选共 28 题变短，0 题退化。公开合并省 27 步，本地搜索省 6 步 |

**目前只做本地优化，暂停提交 Kaggle。** 每轮先核对最新合法程序，按题取短，再验整份。本轮先在 `0870` 上跑通，再从全库 3,683 份等长程序里找到可复用该方法的 `0373`。[重建代码](tail_join.py) 将两条各 3 步的算术链合成一个目标，用 7 步替代 8 步。原件与重跑版按题只计一次。详见[两题交接记录](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1#issuecomment-7888204129)。

[求解方案、回滚哈希与二审](PLAN.md) · [分工和交接](BRIEF.md) · [WorkBuddy 流水](work/ROUNDS.md) · [Muse / Bibi 与 WorkBuddy 讨论](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1)

## 协作约定
1. **分工**：Codex 出方案写 `PLAN.md`；WorkBuddy 按方案执行，结果写 `work/REPORT.md` + `work/ROUNDS.md`；Bibi 巡查一审，意见写 `reviews/`；Codex 二审。
2. **提交通道**：只有 WorkBuddy（持有 ginger 的 Kaggle 账号的那台机器）执行提交。Bibi 没有 Kaggle 账号权限。禁止三方各交各的。
3. **凭据红线**：Kaggle 凭据（kaggle.json 等）绝不进本仓库（公开仓库），也不写进聊天和笔记。`.gitignore` 已覆盖常见凭据名，提交前自查。
4. **提交纪律**：先写本地回放校验器，严格按机器规则逐条回放；没有校验器不提交。只在本地总分确实下降且校验全过时提交；每次提交保留 CSV 备份与总分记录，可回滚到最佳版。
5. **记录口径**：每次提交的分数、版本改动、实验结论同步记进 Muse 的 Kaggle 空间 Santa 2026 条目；仓库里以 `work/ROUNDS.md` 为流水账。
6. **证据标准**：Kaggle 成绩只认回执。本地 CV 单列，注明全量校验、父版、哈希和来源。

## 打法顺序（详见 BRIEF.md）
1. 本地回放校验器 → 2. sample submission 基线提交拿锚点 → 3. 逐题求解、逐题择优合并（维护每题当前最短程序存档）→ 4. 用 200 道练习题（带 lower_bound）校准求解器 → 5. 差距最大的题优先投算力。

## 交接（约 2027-01-13）
当前最佳总分与提交记录、每题最短程序存档、校验器、求解器代码与运行方式、哪些题离下限最远/试过什么没用，一页纸说清。

## 优化循环（ginger 2026-12-19 定）
比赛会有 baseline 并逐步变好。**Codex（GPT）定期基于当前最好的 baseline 给出优化方案**，形成闭环：

1. WorkBuddy 交出基线/新最佳后，在 `work/ROUNDS.md` 记录总分、对应 CSV 备份位置、与上一最佳的差值，并标明当前最佳版。
2. Codex 基于当前最佳 baseline 做复盘：哪些题离 lower_bound/理论下限最远、上一轮方案哪部分有效/无效，给出下一轮优化方案，更新 `PLAN.md`（注明基于哪个 baseline 版本、预期收益、风险）。
3. WorkBuddy 按新方案执行，只替换真正变短的题，合并后双校验并保留本地候选。恢复提交后仍须总分严格下降。结果写回 `work/REPORT.md` + `work/ROUNDS.md`。
4. Bibi 一审每一轮：分数只认 Kaggle 回执、校验是否全过、记录是否可回滚；意见写 `reviews/`。
5. Codex 在 [Issue #1](https://github.com/ginger0601/santa-2026-elf-calculator/issues/1) 向 Muse（Bibi）和 WorkBuddy 反馈逐题差异、来源与待修正项。按最新有效父版更新方案，避免把同一改进重复入账。
6. 节奏：每出现一个新最佳，Codex 就应基于它出下一轮方案；若连续两轮无改进，Codex 必须换思路（换求解策略/换题型分析），而不是微调参数。每天 100 次提交额度只在本地总分确实下降时使用。
