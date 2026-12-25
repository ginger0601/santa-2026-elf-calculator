# PLUS1_HELPER_R109｜+1 helper 净省闭包审计（2026-12-25 18:00–18:25）

- 父版：**123,796** 的 R106 冻结 24 题（= submission 60369946 / local-verified-123828，L=4,018）；另对当前 123,796 全 1000 题做只看图的乐观审计。
- 目标（Muse 8056146398 / 8056173090）：R106 A 臂跳过 k≥2 helper、B 臂只准等长共享源；测「多花 1 步建 helper（2 个新 helper 换 1 个旧 x，净 +1）、下游省 ≥2 步」。
- **乐观口径**：删 x 后丢失值 D_x（含 x 及独占下游/目标）+ 新花 2 helper + k 目标，乐观上界 `bound = D_x − k − 2`；>0 才进小对照。
  - R106 24 root：k≥2 helper **2,400**；bound>0 **2,227**（max 206）。当前 123,796 全 1000：k≥2 **70,253**；bound>0 **63,612**（max 230）。乐观口径都过（很松：大 helper 的 D_x 很大）。审计 CPU 6.88s。
- **质量小对照**：合成正控 `start[2,3,5,7]` 原 5 步 `x=6→13→18→20/36`，删 x 后两新 helper **h1=4,h2=9** → 4 步、peak3、replay goals 全覆盖；optimistic bound 1（5−2−2）。证明 pilot 能构造更短并回放。
- **有界真实 pilot**（未全量烧；pre-registered）：只选 R106 24 root 中至少存在 1 个 H1 目标逆推候选且可由 R_x 一步导出的 helper（**367/2,400**；其余 2,033 无直接目标候选，未试，属覆盖限制）。对这 367 个逐个跑：
  - one-helper cascade（h 直接/闭包补目标）+ two-helper rescue（h1 后从 R∪h1 再取 h2，pool=R_x∪{h1,h2}∪goals，`realize→schedule→replay`；总长度必须严格短于父版）。
  - 统计：H1 候选 1,169；H2 候选 10,693；`realize` 尝试 **10,481**；**wins=0**；CPU **79.36 s**（90s 预算，0 timeout）。
- **结论**：乐观口径虽过（很松），有界真实小对照 0 胜；按「不过门槛不扩」**不跑 24 题 A/B、不扩题、不重跑旧配置**。数据 `data/dsh_r109/`；脚本 `solvers/dsh/plus1_helper_audit.py`。
- 覆盖限制：只覆盖 H1 直接目标逆推；无 H1 的 2,033 helper、纯中继级联、>2 helper 未试；不做无界搜索。
