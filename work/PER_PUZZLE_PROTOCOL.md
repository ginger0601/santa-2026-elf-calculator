# Santa 2026 逐题优化战役（1000 题逐题台账）

> 2026-12-19 宝砸（ginger）指示：不要再 1–2 分地挤牙膏、不要每次小步提交；把 1000 道计分题逐题扒出来系统地优化，一题一题地省步数。本地回放多少步，提交就是多少分；本地算完累计，最后统一交。并请 Muse 按题审查每一步优化的结果。

## 规则

1. **逐题独立**：1000 道计分题各自优化、各自记账；每题维护当前最短合法程序，只接受严格更短的替换，持平保留原件。
2. **本地等于分数**：所有候选先在本地双校验（`frontier.py` 全量回放 + 独立 `verify.py`），总分严格下降才进入下一步；不编造、不猜分。
3. **不逐分提交**：中间小步只落本地（`submissions/local-<分数>/candidate.csv`），战役批次结束后再统一提交一次拿 Kaggle 回执。
4. **逐题可审查**：每题记录 起始长度 → 结果、方法（triwalk / slow-cooling / GPU LNS）、种子/配置、是否更短、校验状态，汇总在 `work/PER_PUZZLE_LEDGER.md`，供 Muse 逐题复核。
5. **来源可追溯**：公开程序只做数据回放、逐题择短；借用公开求解器（如 goodpjw2008 triwalk/tri_driver、rosswade GPU MITM LNS）在报告注明出处。
6. **零收益也记账**：某题尝试后没有变短，如实记 0；批量台账保留每题尝试次数与最佳结果。

## 当前阶段

- 基线：124,213（本地合并 2026-12-19 06:25 UTC 公开前沿 2 题收益后的双校验候选，`submissions/local-124213/candidate.csv`，SHA-256 `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee`）。
- 已知线索：`liuzewen123/santa-2026-lengths-124053` 逐题长度提示显示 118 题比当前短（合计差 166 步，其中 32 题差 ≥2）。优先攻这批，再扫全量 1000 题。
- 已有工具：本地慢冷引擎 `data/engines/gc.exe`、triwalk `data/engines/tw.exe`、OR-Tools `joint_search.py`、精确改写 `rewrite.py`；本轮接入本机 RTX 5060 GPU 的 exact-repair LNS（rosswade `lns_gpu.py` + `gpu_mitm2.py`，CC0）。
