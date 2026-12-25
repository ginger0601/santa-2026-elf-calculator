# TWO_DEL_TWO_NEW_R110｜两删+2新整数 小对照（2026-12-26 00:00–00:40）

- 父版：R106 冻结 24 题（submission 60369946 / local-verified-123828，L=4,018）。
- 目标（Muse 8063558549）：R108 只证伪「两删→1 新 h」；公开 avazaku 自述「两删+2 个以上新整数仍可能」。本轮删两个 helper x,y，加两个新 helper h1,h2：`pool=R_xy∪{h1,h2}∪goals`，严格短于父版才计；不跑长批次/24 题 A/B，除非小对照出现严格短解。
- **合成正控**（`TWO_DEL_TWO_NEW_R110_SELFTEST.json`）：start[2,3,5,7]，old 5 步 `x=6=2*3,y=14=2*7→a=20→23, y*5=70`；删 x,y 后 h1=10,h2=13 得 **4 步**、peak4、replay ok；k=2,D=5,bound=1。
- **小对照（360 pairs，分两段）**：
  1) top-D 对：每题材 top5 helper 成对 240 对（全部 bound>0，max206）：H1 目标逆推候选全部为 0 → 0 trials（说明大 helper 对均无直接 H1）。
  2) low-k 采样：每题 k≤8 且 bound>0 的 helper 取前 6 两两成对（360 对）；H1>0 的 79 对进入 pilot；h1 候选 249、h2 候选 1,876、realize 尝试 **2,113**、**wins=0**、pilot CPU **11.86 s**；pair 扫描 2.28s + H1 扫描 7.8s + top 对扫描 1.5s ≈ 23.5s（预算 90s，0 timeout）。
- **结论**：两删+2新整数 小对照 0 胜 → 停该变体、不跑长批次/24 题 A/B。覆盖限制：只采 top-D/low-k 360 对与 H1>0 的 79 对；纯中继级联、无 H1 的对、>2 helper 未试；非穷尽证明。
