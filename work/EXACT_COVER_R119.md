# EXACT_COVER_R119｜精确最小取值集覆盖小样本审计（2026-12-28 06:00–07:05）

- 父版：**123,605**（R119；candidate sha 9dfbb66f…）。
- 求解器：本地 `scipy 1.18.1` + `scipy.optimize.milp`（HiGHS）可用，无新装依赖。
- 池：`pool.json`（1000 题×24 程序）+ 当前候选；每题 union recipe；只保留 forward reachable ∩ backward goal-relevant 值/recipe。
- MILP：binary x_v（选非初值）、y_r（选 recipe）；goals x=1；Σ_{r→v} y_r = x_v；y_r≤x_operand；rank 变量防环；目标 min Σx_v；`mip_rel_gap=0`，每窗时限4s。status 0 = 最优性证明；status 1 = 时限（incumbent/dual bound）。
- **主样本（24题）：当前最短的 24 题**（长度2–19）：**24/24 status0 精确最优**；总 min **197 = 当前总 197**；逐题 min==cur；全部 schedule_graph 成功（48 reg，peak 1–9）、verify_ok、sched==min；**feasible_shorter 空**；CPU **12.16 s**。
- **压力样本（24题，当前长度20–24；用剩余预算）**：14/24 status0 全部 min==cur（合计309=309）；10/24 触及4s时限（8 incumbent=cur、1 incumbent25>cur22、1 无解/无 incumbent），**无任何 min<cur**；verify_ok 23/24（无更短）；CPU **69.84 s**。
- 合计 CPU **82.0 s ≤90**（主12.16 + 压69.84）。**24题全无更小或不可行 → 停该变体、不扩**（按主样本24精确最优）。不宣称覆盖路线证伪；仅此24题精确审计无增益。
- 限制：主样本偏短；压力样本10题未闭合（仅 incumbent/bound）；不跑求解器外重型依赖；覆盖集更小≠程序更短（已做 schedule+replay+peak 可行性检查，无更小故无胜）。
