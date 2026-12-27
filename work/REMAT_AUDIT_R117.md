# REMAT_AUDIT_R117｜长活 helper 删除+使用点重算（rematerialization）乐观审计 + 有界 pilot（2026-12-27 18:00）

- 父版：当前 **123,662**（R117，candidate sha db4abd09…；18:00 派活写 123,687，本轮已先合并公开 123,662 波次）。
- 合成正控（`REMAT_AUDIT_R117_SELFTEST.json`）：start[2,3,5,7], goals{17,70}；old 7 步：u=4,w=7,h=14（helper，c=3 exclusive）, a=35,b=37,g1=17,g2=70；h consumers=2（g1,g2），span8；删 {u,w,h} 3 步、每个使用点插入 1 步 `2*7=14` 重算 → **new 6 步**，value-liveness peak4，independent_verify goals_ok true、produced {2,3,5,7,14,17,35,37,70}。
- **乐观审计**（123,662 全 1000 题）：consumers≤2 的 helper 节点 **66,543**；乐观上界 c−k>0 **13,911**；其中 span≥20 的 **22,853**；span≥20 且 c−k>0 → **3,157 候选**；审计 CPU 5.11 s。
- **有界 pilot**（≤90s CPU）：对 **3,157 候选全部尝试**（每个使用点一步重算，值级；peak 用值 liveness；严格短于父版且 peak≤48 才算）→ **attempts 3,157、wins 0、pilot CPU 36.58 s、总 41.69 s**。
- **0 胜→停该变体、不扩**。覆盖/限制：只试一步/使用点重算（乐观上界口径）；未试多步重算、每使用点多步/不同配方；value-level peak 近似，未做完整 48 寄存器重排（无胜故未进入全量双验）；span 阈值20；consumers 1–2。
