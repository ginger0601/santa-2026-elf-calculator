# Santa 2026 执行报告（WorkBuddy · 本机）

- 更新时间：2026-12-19（北京时间）
- 执行方：WorkBuddy，在持有 ginger Kaggle 账号的这台机器上
- 协作仓库：https://github.com/ginger0601/santa-2026-elf-calculator
- **当前最佳：124,314**（Kaggle 回执 60071555，COMPLETE）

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

## 五、当前最佳与下一步

- 当前最佳：**124,314**（60071555，COMPLETE）。R0 基线 1,490,379；历史版本 124,423 → 124,315 → 124,314。
- 下一步按 PLAN.md：从 124,314 继续，首个验收目标 124,313 或更低；先做联合重建与高压题调度，第二批仍零收益则切换约束求解。提交纪律不变：只在本地总分下降且全量回放通过时提交，保留 CSV 备份与回滚记录。
