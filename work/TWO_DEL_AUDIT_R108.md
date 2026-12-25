# TWO_DEL_AUDIT_R108｜Two Deletions, One Shared Repair 全 1000 题审计（2026-12-25 12:00–12:20）

- 父版：**123,796**（`submissions/local-verified-123796/candidate.csv`，sha `02bbfb80…`）。
- 公开参照：`avazaku/elf-calc-two-deletions-one-shared-repair` 只对 123,798 波次 5 个变短程序（0071/0242/0411/0608/0671）做两删+1 共享 h 测试：32,418 对、8,094 次检查、0 hit；其自述「两删+2 个以上新整数仍可能」。
- 本轮扩展：在 **123,796 全 1000 题**上跑 `rewrite.audit`（直接单删 + 两旧 helper→一新 h；联合可达性/排程/回放；不搬生成器；不重跑 R99/101/103/闭包成本）。8 shards。
- 小对照（`work/TWO_DEL_AUDIT_R108_SELFTEST.json`）：直接单删 3→1 saved=1、replay ok；两删共享正控 start [2,4,5,10] goals{13,60} 原 4 步→3 步（h=15：15−2=13、15×4=60），direct=0、simultaneous_tests=3、feasible=1、saved=1、replay ok。
- 全量：CPU **36.39 s**；n=1000；direct=0；helpers=96,897；new_values=22,638,169；useful_pairs=669,033；simultaneous_tests=148；feasible=1（`scored_0051` repeats=1，等长实现）；**saved=0、saved_puzzles=0 → 0 胜**。
- 结论：两删一共享修复方向在当前 123,796 全 1000 题 0 胜，停线不扩；数据 `data/dsh_r108/two_del_audit/`（1000 行 stats）。
