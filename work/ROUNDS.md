# Santa 2026 提交流水账（WorkBuddy · 本机）

> 每次提交/校验一行，按时间顺序排列。分数只认 Kaggle 回执；当前最佳在末行标明。凭据绝不写本文件。

| 轮次 | 时间（北京） | 回执 ref | 版本 / 文件 | 父版本 | 回执分数 | 与上一最佳差值 | 校验 | 回执状态 | 备份位置 · SHA-256 |
|---|---:|---:|---|---|---:|---:|---|---|---|
| H1（账号历史） | 2026-12-17 23:20 | 60017119 | Notebook 6451ed v1，`submission.csv` | — | 124,423 | — | 独立回放 1000/1000 通过 | COMPLETE | `submissions/60017119/60017119.raw` · `e4a828a9e0aae15e948af19a39db552554ea1fccd89d1ae6931cb01549a85f15` |
| H2（账号历史） | 2026-12-18 23:16 | 60068218 | Notebook fc6e38 v1，`submission.csv` | H1 | 124,315 | −108 | 独立回放 1000/1000 通过 | COMPLETE | `submissions/60068218/60068218.raw` · `d5137b8816377e481a273e064aa978bb2f8150b2bdcfc946dea789fd36d0a2b2` |
| R0 | 2026-12-19 00:09 | 60069973 | sample_submission.csv 原样 | — | 1,490,379 | 锚点（非最佳） | 1000/1000 通过，总长 1,490,379 | COMPLETE | `work/baseline_sample_submission.csv` · `5b9d3ba58b58c6b3c158ba2e7cc98ae66994a0f21168c95e65297214e274ab5d` |
| **R1（当前最佳）** | **2026-12-19 00:59** | **60071555** | **124,314，`submitted-124314/candidate.csv`** | **H2（124,315）** | **124,314** | **−1** | **1000/1000 通过，总长 124,314；`frontier.py` + `verify.py` 双回放通过** | **COMPLETE** | **`submissions/submitted-124314/candidate.csv` · `48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c`** |

## R1 详情（2026-12-19）

- 起点：当前最佳 124,315（ref 60068218，`submissions/60068218/60068218.raw`，SHA-256 `d5137b88...`）。
- 输入核对（与 PLAN.md 表一致）：
  - 基线原件 `submissions/60068218/60068218.raw` → `d5137b8816377e481a273e064aa978bb2f8150b2bdcfc946dea789fd36d0a2b2`
  - 单题补丁 `data/run2/signal.csv` → `a3013262acdca0d60f1499a0ae6eb2e04e30fbfbaf64c7cfc940ea8f8914189f`
  - 完整候选 `submissions/cv124314/candidate.csv` → `48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c`
- 复核命令（仓库根目录）：
  - `python frontier.py submissions/60068218/60068218.raw submissions/cv124314/candidate.csv` → `base cv=124315`，`candidate length=124314`，`1W/0L incremental_saved=1`，`merged=124314 saved=1 changed=1`
  - `python frontier.py submissions/60068218/60068218.raw --patch data/run2/signal.csv --out submissions/wb-check-001` → `patch n=1 length=189 1W/0L`，`merged=124314 saved=1 changed=1`，`verified submissions/wb-check-001/candidate.csv n=1000 cv=124314 sha256=48d85a50...`
- 逐题差异：仅 `scored_0111`：190 → 189（saved 1；bound 29；gap 160；peak_live 48；source `data/run2/signal.csv`）；其余 999 题等长。明细：`submissions/wb-check-001/audit.csv`。
- 独立校验：`verify.py` 回放 `submissions/wb-check-001/candidate.csv` → valid=true，1000 行，总长 124,314，0 失败，ID 集合完整。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124314/candidate.csv -m "R1: 124314 = 60068218 base, only scored_0111 190->189; local replay 1000/1000 pass, sha256 48d85a50..."`。
  - 回执 ref 60071555，提交时间 2026-12-18 16:59:18 UTC（北京 2026-12-19 00:59）；提交后当日剩 97 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore 124,314。
  - 提交前检查：候选 124,314 严格短于当前最佳 124,315，scored_0111 未被吸收。
- 备份：`submissions/submitted-124314/candidate.csv`（SHA-256 `48d85a50...`）；同目录最早重建于 `submissions/wb-check-001/`。
- 回滚点：
  - 回上一最佳 124,315 → `submissions/60068218/60068218.raw`（ref 60068218，SHA-256 `d5137b88...`）
  - 回基线 1,490,379 → `submissions/60069973/60069973.raw` / `work/baseline_sample_submission.csv`（ref 60069973，SHA-256 `5b9d3ba5...`）

## 执行人归属

- **WorkBuddy（本机）**：60069973（R0，原样 sample 基线锚点）、60071555（R1，124,314 候选，本次提交）。
- **账号历史（Kaggle Notebook 提交，非本机 WorkBuddy CLI）**：60017119（Notebook 6451ed v1，124,423）、60068218（Notebook fc6e38 v1，124,315）。两份文件均为 Kaggle Notebook Version 1 的 `submission.csv`，私有 kernel `jiangyunsheng0601/santa-2026-public-program-portfolio-fc6e38`，本机无提交命令记录。

## 待办

- Codex 基于当前最佳 124,314 复盘并更新 PLAN.md；下一验收目标 124,313 或更低。
- 继续按提交纪律：仅在全量回放通过且本地总分下降时提交；保留备份与回滚记录；同步 Muse 的 Kaggle 空间 Santa 2026 条目。
