# bottomup_enum 去神经化枚举审计（DSH，2026-12-23；板块②构造器；审计先行）

- 派活：Muse 7976922649 / PLAN-BIBI 2026-12-23 ②：固定 24 题 gate，只量最长目标尾段枚举保守成本 vs 现有切片成本，设 CPU 上限；胜题才重构推导树+双校验扩，0 胜停线不重跑。
- gate 题：`data/wb_rough_r72/selection_r72.json` 的 24 题；base：本地验证 **123,898**（`submissions/local-verified-123898/candidate.csv`）。
- **尾段定义（MFFC/独占锥）**：对每个目标 t，backward slice(t) 减去所有其他目标的 backward slice 并集 = t 的独占锥（tail）；`slice_cost(t)=|tail|`；24 题各取 **最长目标尾段** t*（max |tail|，并列取目标序号小者）。
- **枚举种子**：初始值 + 当前程序中不属于 tail(t*) 的所有节点值（自由）；被替换的只是 tail(t*)。
- **保守成本**：`1 + cost(a)+cost(b)` 树成本（中间值全计；绝不低估 DAG 净成本）；算子完全按比赛规则（+、严格正减、×≤limit、整除且商≥1）。与 `solvers/bibi/bottomup_enum.py` 的 `shortest_derivation` 语义一致；因种子 156–259 个、通用全展开会爆炸，改为目标导向的等价精确递推（不改变成本定义）。
- **实测（CPU 约 145 s，均在 cap 内）**：
  - 最长尾段切片成本分布：**3×1**（0224）、**5×4**（0037/0621/0508/0257）、**6×11**、**7×8**；24 题切片成本 `3,5,6,7`。
  - **cost 1–4 全部 24 题精确**（C++ `tail4`，目标导向；单题 ≤6.55 s）：`scored_0224` 精确枚举成本 **3 = 切片成本 3**（不严格更短）；其余 23 题 **无 cost≤4 推导**（即保守枚举成本 ≥5）。
  - **cost≤5 的 (2,2) 分裂对 19 个 c≥6 题精确**（C++ `tail5_22`，单题 ≤6.2 s）：**全部未命中**。
  - 结论：**0 胜**。c=5 的 4 题需要 cost≤4 才能更短，已完全排除；c=6/7 的 19 题尚未穷尽 cost5 的 (0,4)/(1,3) 分裂，不声称最优，但在 CPU 上限内没有找到任何严格更短。
- **0 胜停线**：不重构推导树、不扩题、不换种子重跑；本审计止步。
- 产物：`data/dsh_r101/bottomup_tail_audit.json`、`data/dsh_r101/bottomup_tail_audit_summary.json`、`data/dsh_tail_audit/tail4_all24.log`、`tail5_22_c6plus.log`；脚本 `solvers/dsh/bottomup_tail_audit.py`、`tail4.cpp`、`tail5_22.cpp`。
- 注：`bottomup_enum` 合成自测通过（Bibi 已测）；本审计没有改动 incumbent、没有提交 Kaggle。
