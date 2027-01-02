# Santa 2026 提交流水账（WorkBuddy → DeepSeek Harness · 本机）

全量包候选 123,528 通过千题双验。以 R126 的 123,519 为父版重跑原 24 题，A/B 各 3,994 步，B 产生 31 次联合删除提案，两组均省 0 步。主实验耗时 43.28 秒。[逐算法二审](../reviews/codex-closure-2026-12-24.md) · [复跑原始记录](CLOSURE_REPEAT_RESULTS.json) · [后续方案](../PLAN.md)

> 每次提交/校验一行，按时间顺序排列。分数只认 Kaggle 回执；当前最佳在末行标明。凭据绝不写本文件。

| 轮次 | 时间（北京） | 回执 ref | 版本 / 文件 | 父版本 | 回执分数 | 与上一最佳差值 | 校验 | 回执状态 | 备份位置 · SHA-256 |
|---|---:|---:|---|---|---:|---:|---|---|---|
| H1（账号历史） | 2026-12-17 23:20 | 60017119 | Notebook 6451ed v1，`submission.csv` | — | 124,423 | — | 独立回放 1000/1000 通过 | COMPLETE | `submissions/60017119/60017119.raw` · `e4a828a9e0aae15e948af19a39db552554ea1fccd89d1ae6931cb01549a85f15` |
| H2（账号历史） | 2026-12-18 23:16 | 60068218 | Notebook fc6e38 v1，`submission.csv` | H1 | 124,315 | −108 | 独立回放 1000/1000 通过 | COMPLETE | `submissions/60068218/60068218.raw` · `d5137b8816377e481a273e064aa978bb2f8150b2bdcfc946dea789fd36d0a2b2` |
| R0 | 2026-12-19 00:09 | 60069973 | sample_submission.csv 原样 | — | 1,490,379 | 锚点（非最佳） | 1000/1000 通过，总长 1,490,379 | COMPLETE | `work/baseline_sample_submission.csv` · `5b9d3ba58b58c6b3c158ba2e7cc98ae66994a0f21168c95e65297214e274ab5d` |
| R1 | 2026-12-19 00:59 | 60071555 | 124,314，`submitted-124314/candidate.csv` | H2（124,315） | 124,314 | −1 | 1000/1000 通过，总长 124,314；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124314/candidate.csv` · `48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c` |
| R2 | 2026-12-19 01:24 | 60072379 | 124,313，`submitted-124313/candidate.csv` | R1（124,314） | 124,313 | −1 | 1000/1000 通过，总长 124,313；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124313/candidate.csv` · `0a6b4d10b6d568620e328da561299f63cfe373d9a724a697c25cc16d254132f4` |
| R3 | 2026-12-19 02:22 | 60074413 | 124,311，`submitted-124311/candidate.csv` | R2（124,313） | 124,311 | −2 | 1000/1000 通过，总长 124,311；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124311/candidate.csv` · `eb866754a7de5d7a6d6a4946721f3bd961d95632656a7c2b6407e61d361b5348` |
| R4 | 2026-12-19 03:33 | 60076447 | 124,309，`submitted-124309/candidate.csv` | R3（124,311） | 124,309 | −2 | 1000/1000 通过，总长 124,309；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124309/candidate.csv` · `5fd0b45cdd36579c724cd58a1ed36565f27eae36d3ae0b5c5c807cd8789dda8e` |
| R5 | 2026-12-19 04:23 | 60077917 | 124,306，`submitted-124306/candidate.csv` | R4（124,309） | 124,306 | −3 | 1000/1000 通过，总长 124,306；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124306/candidate.csv` · `602b35b4085a6c66dff5c50d681840c453b73bda976fee521a34473915548e95` |
| R6 | 2026-12-19 04:29 | 60078145 | 124,305，`submitted-124305/candidate.csv` | R5（124,306） | 124,305 | −1 | 1000/1000 通过，总长 124,305；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124305/candidate.csv` · `2a2adedd6facd7d09267f3462c004e88dafe230a10016f1e40ccede5f521b0e3` |
| R7 | 2026-12-19 08:37 | 60085669 | 124,304，`submitted-124304/candidate.csv` | R6（124,305） | 124,304 | −1 | 1000/1000 通过，总长 124,304；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124304/candidate.csv` · `6eda93d225f27d07cbde3287baca9716d6960053511f9c112040ef8ad12debdf` |
| R8 | 2026-12-19 09:27 | 60087264 | 124,303，`submitted-124303/candidate.csv` | R7（124,304） | 124,303 | −1 | 1000/1000 通过，总长 124,303；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124303/candidate.csv` · `5f8b2ff507f2f85bd9146b5c60cba90afbdf3f53090c0941c8ee393f935c83d1` |
| R9 | 2026-12-19 10:32 | 60089521 | 124,302，`submitted-124302/candidate.csv` | R8（124,303） | 124,302 | −1 | 1000/1000 通过，总长 124,302；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124302/candidate.csv` · `31cc14f7afa22e61ffc62e46a8c94faf3688a375b1291dc80fc791d9bd627e19` |
| R10 | 2026-12-19 11:24 | 60091273 | 124,219，`submitted-124219/candidate.csv` | R9（124,302） | 124,219 | −83 | 1000/1000 通过，总长 124,219；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124219/candidate.csv` · `f11a2a013831f0ca8975cbfda916218b9f13090a560f8369f862adf0279d49a4` |
| R11 | 2026-12-19 12:35 | 60093450 | 124,218，`submitted-124218/candidate.csv` | R10（124,219） | 124,218 | −1 | 1000/1000 通过，总长 124,218；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124218/candidate.csv` · `1e73cefd6946a64f160a3a18d41b5877abf3d121aaf88a47903d2bb60d20d1e8` |
| R12 | 2026-12-19 13:28 | 60095492 | 124,215，`submitted-124215/candidate.csv` | R11（124,218） | 124,215 | −3 | 1000/1000 通过，总长 124,215；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124215/candidate.csv` · `72fee48b2af496fb302431146efc659b11ba5af076065eaffda62e8b610da87f` |
| R13 | 2026-12-19 14:34 | 60098185 | 124,213，`submitted-124213/candidate.csv` | R12（124,215） | 124,213 | −2 | 1000/1000 通过，总长 124,213；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124213/candidate.csv` · `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee` |
| R14 | 2026-12-19 15:22 | 60099909 | 124,212，`submitted-124212/candidate.csv` | R13（124,213） | 124,212 | −1 | 1000/1000 通过，总长 124,212；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124212/candidate.csv` · `ed3461dac3278fab1f7645ba7bbf19af45795eb9047ae3c591e08548c0c273a2` |
| R15 | 2026-12-19 15:42 | 60100707 | 124,211，`submitted-124211/candidate.csv` | R14（124,212） | 124,211 | −1 | 1000/1000 通过，总长 124,211；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124211/candidate.csv` · `c6210e810f28e5602112962379a8ba2d72efdf44fff633d195b489324e7bf9e9` |
| R16 | 2026-12-19 16:10 | 60101982 | 124,210，`submitted-124210/candidate.csv` | R15（124,211） | 124,210 | −1 | 1000/1000 通过，总长 124,210；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124210/candidate.csv` · `2c83cf8c47645b3485127c2eb799a3a8a62bb763c74dba5cc399495f138e435d` |
| R17 | 2026-12-19 16:23 | 60102473 | 124,209，`submitted-124209/candidate.csv` | R16（124,210） | 124,209 | −1 | 1000/1000 通过，总长 124,209；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124209/candidate.csv` · `b9a8ef7705840214c2562a3beb286abb64f42e93a16fec3332ae8bcb91649c20` |
| R18 | 2026-12-19 17:24 | 60105045 | 124,207，`submitted-124207/candidate.csv` | R17（124,209） | 124,207 | −2 | 1000/1000 通过，总长 124,207；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124207/candidate.csv` · `fadc7bd94bb911f96ca8260788d036f81e82aebffefe375f0f37d7d47ae6cb87` |
| R20 | 2026-12-19 22:04 | 60116925 / 60116938 | 124,199，`submitted-124199/candidate.csv` | R19（124,200）/ 本自动化合并自 R18（124,207） | 124,199 | −1（对 R19；本批相对 124,207 省 8 条 6 题） | 1000/1000 通过，总长 124,199；`frontier.py` + `verify.py` 双回放通过 | COMPLETE | `submissions/submitted-124199/candidate.csv` · `aa22c787000afce159d6b8d4be2c76d0f605ace30bbe3e6ce0032e34f61eb134` |
| **R20（历史 Kaggle 最佳）** | **2026-12-19 22:04** | **60116938 / 60116925** | **124,199，`submitted-124199/candidate.csv`** | **R19（124,200）** | **124,199** | **−1** | **1000/1000 通过，总长 124,199；`frontier.py` + `verify.py` 双回放通过** | **COMPLETE** | **`submissions/submitted-124199/candidate.csv` · `aa22c787000afce159d6b8d4be2c76d0f605ace30bbe3e6ce0032e34f61eb134`** |
| **R21（本地验证最佳，未提交 Kaggle）** | **2026-12-19 23:56** | **—（本地验证，按宝砸 22:07 口径暂不提交）** | **124,197，`submissions/local-verified-124197/candidate.csv`** | **R20（124,199）** | **124,197（本地双校验）** | **−2** | **1000/1000 通过，总长 124,197；`frontier.py` + `verify.py` 双回放通过** | **未提交（本地验证）** | **`submissions/local-verified-124197/candidate.csv` · `8f2d78857596f5efeda35966731cc1c4457d30757a5797195d0478c7b19dd49b`** |
| **R84（Kaggle 已确认最佳 · DSH）** | **2026-12-22 22:57** | **60281983** | **124,117，`submissions/submitted-124117/candidate.csv`** | **R82（124,118）** | **124,117** | **−1** | **1000/1000 通过，总长 124,117；frontier + recheck + verify 双回放通过** | **COMPLETE** | **`submissions/submitted-124117/candidate.csv` · `12a23471a62ac29ecfce4da84bd3cbbc2c093343abb24835ec94fca591bf493e`** |
| **R88（本地验证新最佳，未再提交）** | **2026-12-23 00:25** | **—（本地验证，尚未提交；已确认 Kaggle 124,117 ref 60281983）** | **124,107，`submissions/local-verified-124107/candidate.csv`** | **R84（124,117）** | **124,107（本地双校验）** | **−10** | **1000/1000 通过，总长 124,107；frontier+recheck+verify 双回放通过** | **未提交（本地验证）** | **`submissions/local-verified-124107/candidate.csv` · `77997f52cef1b957de78ebed75b50a82fc4f6b397796ab56076ab3b30d5d3bc1`** |
| **R89（本地验证新最佳，未再提交）** | **2026-12-23 00:33** | **—（本地验证，尚未提交；已确认 Kaggle 124,117 ref 60281983）** | **124,106，`submissions/local-verified-124106/candidate.csv`** | **R88（124,107）** | **124,106（本地双校验）** | **−1** | **1000/1000 通过，总长 124,106；frontier+recheck+verify 双回放通过** | **未提交（本地验证）** | **`submissions/local-verified-124106/candidate.csv` · `01305b88774ab795aa6632cad58f3cf9218c4abe5cadb443f584431d43ecc5b9`** |
| **R94（本地验证新最佳，未再提交）** | **2026-12-23 02:07** | **—（本地验证，尚未提交；已确认 Kaggle 124,117 ref 60281983）** | **124,007，`submissions/local-verified-124007/candidate.csv`** | **R89（124,106）** | **124,007（本地双校验）** | **−99** | **1000/1000 通过，总长 124,007；frontier+recheck+verify 双回放通过** | **未提交（本地验证）** | **`submissions/local-verified-124007/candidate.csv` · `6a93b0e4ab3ffe6a563467f7c9fc43c880d18b0430e4207bf8e46b2e82a77a33`** |
| **R96（本地验证新最佳，<124,000 达成，未再提交）** | **2026-12-23 02:40** | **—（本地验证，尚未提交；已确认 Kaggle 124,117 ref 60281983）** | **123,910，`submissions/local-verified-123910/candidate.csv`** | **R94（124,007）** | **123,910（本地双校验）** | **−97** | **1000/1000 通过，总长 123,910；frontier+recheck+verify 双回放通过** | **未提交（本地验证）** | **`submissions/local-verified-123910/candidate.csv` · `240a1a1102ffe9728daf3609ce85d5a6bd7bdc184d5d43e1df9131eeb9341052`** |
| **R97（隔夜公开合并，=当日公开最好，未提交）** | **2026-12-23 11:10** | **—（本地验证，尚未提交；已确认 Kaggle 124,117 ref 60281983）** | **123,898，`submissions/local-verified-123898/candidate.csv`** | **R96（123,910）** | **123,898（本地双校验）** | **−12** | **1000/1000 通过，总长 123,898；frontier+recheck+verify 三验通过** | **未提交（本地验证）** | **`submissions/local-verified-123898/candidate.csv` · `42cabf5c8a48df5e3bea1e932c036cc71eca2c56a1cde81688d28542728ccb39`** |
| **R98（bottomup_enum MFFC 尾段审计，0 胜停线）** | **2026-12-23 11:20** | **—（本地验证，未提交；已确认 Kaggle 124,117 ref 60281983）** | **123,898（不变）** | **R97（123,898）** | **123,898（不变）** | **0** | **审计 24 题，无严格更短；不重构不扩** | **未提交** | **—（审计报告 `work/BOTTOMUP_ENUM_AUDIT.md`）** |
| **R99（提交 123,898 一次；Codex 局部重建 0285 回归 196；24 题 A/B 基本式 0 胜）** | **2026-12-23 12:25** | **123,898（ref 60310931 COMPLETE，publicScore 123,898）** | **123,898（本地=Kaggle）** | **R97（123,898）** | **123,898（不变）** | **0** | **0285 197→196（旧 base 回归）；24 A/B 0 胜；未扩题** | **本地=Kaggle 123,898** | **`42cabf5c...`；ref 60310931** |
| **R100（公开 123,880 波次合并 14 题 −19 → 本地 123,879，尚未再提交）** | **2026-12-23 16:45** | **123,898（ref 60310931 COMPLETE；本次未提交）** | **123,879，`submissions/local-verified-123879/candidate.csv`** | **R99（123,898）** | **123,879（本地双验）** | **−19** | **1000/1000 通过，总长 123,879；frontier+recheck+verify 三验** | **未提交** | **`submissions/local-verified-123879/candidate.csv` · `8d0ef5bca61705fb754430f006d8e919f4bf49d394da261c6662846b64354afc`** |
| **R101（局部重建闭包版+符号/除法+B全乘改，24题0胜→停线）** | **2026-12-23 17:10** | **123,898（ref 60310931；未再提交）** | **123,879（不变）** | **R100（123,879）** | **123,879（不变）** | **0** | **5闭合全base；0短图；排程5/0；CPU1,084.4s；不扩题** | **未提交** | **—（`work/JOINT_RECON_R101.md`）** |
| **R102（公开 123,878 波次补扫 1 题 −1 → 本地 123,878；尚未再提交）** | **2026-12-23 17:30** | **123,898（ref 60310931；未再提交）** | **123,878，`submissions/local-verified-123878/candidate.csv`** | **R100（123,879）** | **123,878（本地双验）** | **−1** | **1000/1000 通过；frontier+recheck+verify** | **未提交** | **`1fa96eda...`** |
| **R103（PLAN 7df7a07 内部切口跨目标复用 24 题 A/B：0 胜，无算术命中；0725 190/单测8/四反例通过）** | **2026-12-23 18:35** | **123,898（ref 60310931；未再提交）** | **123,878（不变）** | **R102（123,878）** | **123,878（不变）** | **0** | **A 51/51 切口全阶段；B 43全+2截断；0候选；CPU1,313.4s；不扩题** | **未提交** | **—（`work/JOINT_CUT_R105.md`）** |
| **R104（123860/123828 非 DSH 说明+同步；公开123825波次−3 → 123825；按新规提交一次 ref 60373155 COMPLETE）** | **2026-12-24 12:35** | **123,825（ref 60373155 COMPLETE）** | **123,825，`submissions/local-verified-123825/candidate.csv`** | **R102/R103（123,878）** | **123,825** | **−53（含同步 −50 + 公开 −3）** | **1000/1000 通过；frontier+recheck+verify** | **本地=Kaggle 123,825** | **`266b9bf7...`；ref 60373155** |
| **R105（18:00巡检：公开123811→123810两波连并−15；各提交一次 ref 60388932/60389028；记录滞后修复）** | **2026-12-24 18:20** | **123,810（ref 60389028 COMPLETE）** | **123,810，`submissions/local-verified-123810/candidate.csv`** | **R104（123,825）** | **123,810** | **−15（123825→123811 −14；→123810 −1）** | **1000/1000 通过；frontier+recheck+verify** | **本地=Kaggle 123,810** | **`50862592...`；ref 60389028** |
| **R106（00:00巡检：公开123806波次3题−4→ref 60401790 COMPLETE；Codex闭包成本24题A/B 0胜 CPU908.1s 停线；ref笔误修）** | **2026-12-25 00:55** | **123,806（ref 60401790 COMPLETE）** | **123,806，`submissions/local-verified-123806/candidate.csv`** | **R105（123,810）** | **123,806** | **−4（公开）** | **1000/1000 通过；闭包成本24题0胜** | **本地=Kaggle 123,806** | **`70d6b9a1...`；ref 60401790** |
| **R107（06:00巡检：公开123798波次5题−8→ref 60411731 COMPLETE；三表刷新）** | **2026-12-25 06:15** | **123,798（ref 60411731 COMPLETE）** | **123,798，`submissions/local-verified-123798/candidate.csv`** | **R106（123,806）** | **123,798** | **−8（公开）** | **1000/1000 通过；frontier+recheck+verify** | **本地=Kaggle 123,798** | **`9b510833...`；ref 60411731** |
| **R108（12:00巡检：公开123796波次2题−2→ref 60425664 COMPLETE；两删一共享修复全1000题审计0胜CPU36.4s；ref源头修复）** | **2026-12-25 12:20** | **123,796（ref 60425664 COMPLETE）** | **123,796，`submissions/local-verified-123796/candidate.csv`** | **R107（123,798）** | **123,796** | **−2（公开）** | **1000/1000 通过；两删审计0胜** | **本地=Kaggle 123,796** | **`02bbfb80...`；ref 60425664** |
| **R109（18:00巡检：公开123792波次4题−4→ref 60440533 COMPLETE；+1helper乐观审计过、真实小对照0胜CPU86.2s不扩）** | **2026-12-25 18:25** | **123,792（ref 60440533 COMPLETE）** | **123,792，`submissions/local-verified-123792/candidate.csv`** | **R108（123,796）** | **123,792** | **−4（公开）** | **1000/1000 通过；+1 helper 小对照0胜** | **本地=Kaggle 123,792** | **`27ef284e...`；ref 60440533** |
| **R110（00:00巡检：公开4题−4→ref 60452948 COMPLETE 123788；两删+2新整数小对照0胜总CPU~23.5s停）** | **2026-12-26 00:40** | **123,788（ref 60452948 COMPLETE）** | **123,788，`submissions/local-verified-123788/candidate.csv`** | **R109（123,792）** | **123,788** | **−4（公开）** | **1000/1000 通过；两删+2新小对照0胜** | **本地=Kaggle 123,788** | **`abfe9ebb...`；ref 60452948** |
| **R111（06:00巡检：公开8题−8→ref 60463038 COMPLETE 123780；无新派活不重跑旧变体）** | **2026-12-26 06:15** | **123,780（ref 60463038 COMPLETE）** | **123,780，`submissions/local-verified-123780/candidate.csv`** | **R110（123,788）** | **123,780** | **−8（公开）** | **1000/1000 通过** | **本地=Kaggle 123,780** | **`e33040fa...`；ref 60463038** |
| **R112（12:00巡检：公开19题−22→ref 60478135 COMPLETE 123758；无新派活不重跑旧变体）** | **2026-12-26 12:20** | **123,758（ref 60478135 COMPLETE）** | **123,758，`submissions/local-verified-123758/candidate.csv`** | **R111（123,780）** | **123,758** | **−22（公开）** | **1000/1000 通过** | **本地=Kaggle 123,758** | **`f7978b5e...`；ref 60478135** |
| **R113（18:00巡检：公开19题−23→ref 60493486 COMPLETE 123735；连续窗口精确重合成小对照0胜CPU90.0s停；基线修）** | **2026-12-26 18:50** | **123,735（ref 60493486 COMPLETE）** | **123,735，`submissions/local-verified-123735/candidate.csv`** | **R112（123,758）** | **123,735** | **−23（公开）** | **1000/1000 通过；窗口重合成0胜** | **本地=Kaggle 123,735** | **`5e313877...`；ref 60493486** |
| **R114（00:00巡检：公开5题−7→ref 60507466 COMPLETE 123728；窗口4 room 240抽样90s内77 attempted/7全穷尽/70截断/0胜；未达停线门槛）** | **2026-12-27 00:25** | **123,728（ref 60507466 COMPLETE）** | **123,728，`submissions/local-verified-123728/candidate.csv`** | **R113（123,735）** | **123,728** | **−7（公开）** | **1000/1000 通过；窗口4 room 未达240全穷尽** | **本地=Kaggle 123,728** | **`018c2815...`；ref 60507466** |
| **R115（06:00巡检：公开7题−9→ref 60519160 COMPLETE 123719；窗口4 room 续扫累计152/240attempted/14全穷尽/138截断/0胜）** | **2026-12-27 06:45** | **123,719（ref 60519160 COMPLETE）** | **123,719，`submissions/local-verified-123719/candidate.csv`** | **R114（123,728）** | **123,719** | **−9（公开）** | **1000/1000 通过；窗口4累计152/240** | **本地=Kaggle 123,719** | **`c9eff4ba...`；ref 60519160** |
| **R116（12:00巡检：公开16题−32→ref 60534737 COMPLETE 123687；width5双向正控过、两窗上限0胜CPU6.06s停；记录源头修）** | **2026-12-27 12:45** | **123,687（ref 60534737 COMPLETE）** | **123,687，`submissions/local-verified-123687/candidate.csv`** | **R115（123,719）** | **123,687** | **−32（公开）** | **1000/1000 通过；width5双向原型停线** | **本地=Kaggle 123,687** | **`3d042922...`；ref 60534737** |
| **R117（18:00巡检：公开14题−25→ref 60551287 COMPLETE 123662；remat合成正控7→6、乐观审计3157候选全试0胜CPU41.69s停；基线/表头/口径修）** | **2026-12-27 18:55** | **123,662（ref 60551287 COMPLETE）** | **123,662，`submissions/local-verified-123662/candidate.csv`** | **R116（123,687）** | **123,662** | **−25（公开）** | **1000/1000 通过；remat pilot 0胜** | **本地=Kaggle 123,662** | **`db4abd09...`；ref 60551287** |
| **R118（00:00巡检：公开7题−11→ref 60567193 COMPLETE 123651；配方图覆盖审计1000/1000可删0 virtual=current CPU33.8s停线不进pilot；MODULES头落地）** | **2026-12-28 00:50** | **123,651（ref 60567193 COMPLETE）** | **123,651，`submissions/local-verified-123651/candidate.csv`** | **R117（123,662）** | **123,651** | **−11（公开）** | **1000/1000 通过；配方图覆盖gain0停线** | **本地=Kaggle 123,651** | **`205ae287...`；ref 60567193** |
| **R119（06:00巡检：公开11题−46→ref 60579432 COMPLETE 123605；精确最小取值集覆盖主24全最优min=cur、压力24无更小、CPU82.0s停退化；MODULES 00:32线）** | **2026-12-28 07:10** | **123,605（ref 60579432 COMPLETE）** | **123,605，`submissions/local-verified-123605/candidate.csv`** | **R118（123,651）** | **123,605** | **−46（公开）** | **1000/1000 通过；精确覆盖24题无更小停线** | **本地=Kaggle 123,605** | **`9dfbb66f...`；ref 60579432** |
| **R120（12-30补巡检：公开29题−49→ref 60726756 COMPLETE 123556；无新Issue派活；MODULES 123556+最后已知线）** | **2026-12-30 23:55** | **123,556（ref 60726756 COMPLETE）** | **123,556，`submissions/local-verified-123556/candidate.csv`** | **R119（123,605）** | **123,556** | **−49（公开）** | **1000/1000 通过；无新派活** | **本地=Kaggle 123,556** | **`98a7c7ff...`；ref 60726756** |
| **R121（00:00巡检：最新公开仍123556已追平；补扫剩余48k+14d→0胜无新低不提交；直读12-31 00:05官线；停自研只合并）** | **2026-12-31 00:25** | **123,556（ref 60726756 COMPLETE；不变）** | **123,556，`submissions/local-verified-123556/candidate.csv`** | **R120（123,556）** | **123,556** | **0（无新低，不提交）** | **1000/1000 通过；补扫0胜** | **本地=Kaggle 123,556** | **`98a7c7ff...`；ref 60726756** |
| **R122（06:00巡检：公开11题−22→ref 60737136 COMPLETE 123534；停自研只合并；官线06:30）** | **2026-12-31 06:45** | **123,534（ref 60737136 COMPLETE）** | **123,534，`submissions/local-verified-123534/candidate.csv`** | **R121（123,556不变）** | **123,534** | **−22（公开）** | **1000/1000 通过** | **本地=Kaggle 123,534** | **`d7e43852...`；ref 60737136** |
| **R123（12:00巡检：公开7题−8→ref 60751908 COMPLETE 123526；停自研只合并；官线12:35）** | **2026-12-31 12:45** | **123,526（ref 60751908 COMPLETE）** | **123,526，`submissions/local-verified-123526/candidate.csv`** | **R122（123,534）** | **123,526** | **−8（公开）** | **1000/1000 通过** | **本地=Kaggle 123,526** | **`5c74a265...`；ref 60751908** |
| **R124（18:00巡检：公开1题−1→ref 60765342 COMPLETE 123525；停自研只合并；官线18:30；mismatch0）** | **2026-12-31 18:45** | **123,525（ref 60765342 COMPLETE）** | **123,525，`submissions/local-verified-123525/candidate.csv`** | **R123（123,526）** | **123,525** | **−1（公开）** | **1000/1000 通过；mismatch0** | **本地=Kaggle 123,525** | **`500e4c39...`；ref 60765342** |
| **R125（00:00巡检：公开3题−4→ref 60778109 COMPLETE 123521；停自研只合并；官线00:15）** | **2027-01-01 00:30** | **123,521（ref 60778109 COMPLETE）** | **123,521，`submissions/local-verified-123521/candidate.csv`** | **R124（123,525）** | **123,521** | **−4（公开）** | **1000/1000 通过** | **本地=Kaggle 123,521** | **`12529bc8...`；ref 60778109** |
| **R126（06:00巡检：公开2题−2→ref 60787367 COMPLETE 123519；停自研只合并；官线06:25）** | **2027-01-01 06:40** | **123,519（ref 60787367 COMPLETE）** | **123,519，`submissions/local-verified-123519/candidate.csv`** | **R125（123,521）** | **123,519** | **−2（公开）** | **1000/1000 通过** | **本地=Kaggle 123,519** | **`452096b6...`；ref 60787367** |
| **R127（12:00巡检：最新公开仍123519=本地；新12k+9d→0胜无新低不提交；官线12:10）** | **2027-01-01 12:20** | **123,519（ref 60787367 COMPLETE；不变）** | **123,519，`submissions/local-verified-123519/candidate.csv`** | **R126（123,519）** | **123,519** | **0（无新低，不提交）** | **1000/1000 通过；新波0胜** | **本地=Kaggle 123,519** | **`452096b6...`；ref 60787367** |
| **R128（18:00巡检：公开4题−5→ref 60810648 COMPLETE 123514；停自研只合并；官线18:35）** | **2027-01-01 18:50** | **123,514（ref 60810648 COMPLETE）** | **123,514，`submissions/local-verified-123514/candidate.csv`** | **R127（123,519不变）** | **123,514** | **−5（公开）** | **1000/1000 通过** | **本地=Kaggle 123,514** | **`4a29c218...`；ref 60810648** |
| **R129（00:00巡检：wb_r133大波次→ref 60824894 COMPLETE 123246；100W/0L saved268；停自研只合并；补口径/出处；官线00:55）** | **2027-01-02 01:00** | **123,246（ref 60824894 COMPLETE）** | **123,246，`submissions/local-verified-123246/candidate.csv`** | **R128（123,514）** | **123,246** | **−268（对123514）** | **1000/1000 通过** | **本地=Kaggle 123,246** | **`5b01fefd...`；ref 60824894** |
| **R130（06:00巡检：公开3题−4→ref 60835869 COMPLETE 123242；停自研只合并；官线06:35）** | **2027-01-02 06:50** | **123,242（ref 60835869 COMPLETE）** | **123,242，`submissions/local-verified-123242/candidate.csv`** | **R129（123,246）** | **123,242** | **−4（公开）** | **1000/1000 通过** | **本地=Kaggle 123,242** | **`5260ac18...`；ref 60835869** |
| **R131（12:00巡检：公开5题−7→ref 60849247 COMPLETE 123235；停自研只合并；官线12:35）** | **2027-01-02 12:50** | **123,235（ref 60849247 COMPLETE）** | **123,235，`submissions/local-verified-123235/candidate.csv`** | **R130（123,242）** | **123,235** | **−7（公开）** | **1000/1000 通过** | **本地=Kaggle 123,235** | **`517f4770...`；ref 60849247** |
| **R132（18:00巡检：公开2题−3→ref 60861482 COMPLETE 123232；停自研只合并；官线18:35）** | **2027-01-02 18:50** | **123,232（ref 60861482 COMPLETE）** | **123,232，`submissions/local-verified-123232/candidate.csv`** | **R131（123,235）** | **123,232** | **−3（公开）** | **1000/1000 通过** | **本地=Kaggle 123,232** | **`677a8f66...`；ref 60861482** |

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

## R2 详情（2026-12-19）

- 起点：当前最佳 124,314（ref 60071555，`submissions/submitted-124314/candidate.csv`，SHA-256 `48d85a50...`）。
- 新最佳来源：拉取 2026-12-18 17:xx UTC 更新后的公开 124,314 前沿输出（`goodpjw2008/santa-2026-deep-rebuild-annealing-lb-124-314`、`sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-124-314`、`dennis6886/santa-2026-public-program-portfolio` 最新版），三者对 `scored_0105` 给出了同一份 138 条程序，较本机 R1 的 139 条短 1 条；其余 999 题均不短于本机。逐题取短后与 R1 基线合并。
- 输入核对：
  - R1 基线 `submissions/cv124314/candidate.csv` → `48d85a50f9f0c152343ec7d15a2b36d3433870ac30be11700ff9d3e743b6292c`
  - 单题补丁 `data/round2/patch_0105.csv` → `dea070a2046529c2a6212e2b1f78fbe71fef8a17a16f9ccc8642f8215479b41e`
  - 新候选 `data/round2/merge/candidate.csv` → `0a6b4d10b6d568620e328da561299f63cfe373d9a724a697c25cc16d254132f4`
- 复核命令（仓库根目录）：
  - `python frontier.py submissions/cv124314/candidate.csv --patch data/round2/patch_0105.csv --out data/round2/merge` → `base ... cv=124314`，`patch n=1 length=138 vs_base=1W/0L incremental_saved=1`，`merged=124313 saved=1 changed=1`，`verified ... cv=124313 sha256=0a6b4d10...`
  - `verify.py verify --submission D:/space/codex/data/round2/merge/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124313`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：仅 `scored_0105`：139 → 138（省 1 条；bound 30；gap 108；peak_live 45；source `data/round2/patch_0105.csv`）；其余 999 题等长。明细：`data/round2/merge/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124313/candidate.csv -m "R2: 124313 = 60071555 base 124314 + scored_0105 139->138 merged from public 124314 frontier ..."`。
  - 回执 ref **60072379**，提交时间 2026-12-18 17:24:17 UTC（北京 2026-12-19 01:24）；提交后当日剩 96 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,313**。
- 备份：`submissions/submitted-124313/candidate.csv`（SHA-256 `0a6b4d10b6d568620e328da561299f63cfe373d9a724a697c25cc16d254132f4`）。
- 回滚点：
  - 回上一最佳 124,314 → `submissions/submitted-124314/candidate.csv`（ref 60071555，SHA-256 `48d85a50...`）
  - 回 124,315 原件 → `submissions/60068218/60068218.raw`（ref 60068218，SHA-256 `d5137b88...`）
- 附加实验（未改变最佳，不计入提交）：按 PLAN 首批 20 题（0299/0733/0726/0903/0148/0287/0965/0944/0194/0826/0090/0576/0111/0993/0257/0508/0117/0154/0672/0773）跑慢冷引擎，12 线程、每题 60 秒、seed 121900、donor v221；输出 `data/round2/search-001`，20 题均回放通过，0 胜 18 负（2 题等长），合并节省 0。

## R2 并行补充实验（01:21–01:58，零收益，未提交）

> 基于 124,314 基线（R2 提交前后并行执行），均未产生严格更短候选，不改变当前最佳 124,313。

| 批次 | 题/预算 | 结果 | 产物 |
|---|---|---|---|
| next-001 | 20 题 × 150s × 4 线程，seed 121900，previous=engines/7，donor=v221 | 15 replayed，0W/13L（2 等长，5 未调度：0111/0183/0218/0051/0069），merged=124314 saved=0 | `data/next-001/` |
| 外部程序扫描 | watch 下 ishankarnick、raunakdey07、lucifer19 xray_anchor/xray_public_patch 全部 | 对 124,314 逐题回放 0 胜 | `data/watch/` |
| next-002 | 24 道外部提示“已知更短”题 × 300s × 24 线程，seed 122000 | 21 replayed，0W/18L（3 等长，3 未调度），merged=124314 saved=0 | `data/next-002/` |
| next-003 | 同队列 offset 20，20 题 × 150s × 20 线程 | 15 replayed，0W/15L，merged=124314 saved=0 | `data/next-003/` |
| LNS（raunakdey07 elf_lns.cpp，Zig 编译） | 24 题×30s；12 题×60s（PAIR=60,KMAX=5,LBEAM=60,DEEPK=3）；12 题×300s×2 随机序（PAIR=60） | 全部打平，0 条更短 | `data/local_lns/` |

结论：以上零收益；当前最佳仍为 R2 的 **124,313**（ref 60072379，COMPLETE）；回滚点不变（R1 124,314 → `submissions/submitted-124314/candidate.csv`）。

## R3 详情（2026-12-19）

- 起点：当前最佳 124,313（ref 60072379，`submissions/submitted-124313/candidate.csv`，SHA-256 `0a6b4d10...`）。
- 新最佳来源：拉取 2026-12-18 17:42–18:19 UTC 更新后的公开 124,312 前沿输出（kernels：boruikang live-intel-frontier、dennis6886 portfolio、ghazarosbarseghyan91 error-chunk-merge、goodpjw2008 deep-rebuild-annealing、omralinovtllama 20-dead-ends-measured、sefacicek46 hyperwalk-pollard-rho、viktorbarbarich search-animated；datasets：ishankarnick frontier-programs、ozertuu sota-portfolio-programs、sefacicek46 hyperwalk-programs、viktorbarbarich best/lns、goodpjw2008 dag-lns、ghazarosbarseghyan91 kg-state）。逐题回放扫描后，`scored_0576` 152→151（省 1 条）与 `scored_0760` 97→96（省 1 条）较本机基线更短，其余 998 题不短于本机（含本机保留的 `scored_0105` 138、`scored_0111` 189）。
- 输入核对：
  - R2 基线 `submissions/submitted-124313/candidate.csv` → `0a6b4d10b6d568620e328da561299f63cfe373d9a724a697c25cc16d254132f4`
  - 扫描产物 `data/pull_124312/`（7 份公开 kernel `submission.csv`）、`data/pull_124312_ds/`（8 份公开 dataset）
  - 新候选 `data/scan-124312-001/candidate.csv` → `eb866754a7de5d7a6d6a4946721f3bd961d95632656a7c2b6407e61d361b5348`
- 复核命令（仓库根目录）：
  - `python frontier.py submissions/submitted-124313/candidate.csv <7 份公开 submission.csv> --out data/scan-124312-001` → 各候选对基线 `2W/1L`（不同题 3 道），`merged=124311 saved=2 changed=2`，`verified data/scan-124312-001/candidate.csv n=1000 cv=124311 sha256=eb866754...`
  - `verify.py verify --submission D:/space/codex/data/scan-124312-001/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124311`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0576` 152 → 151（省 1 条；bound 28；gap 123；peak_live 45；source `data/pull_124312/boruikang__santa-2026-live-intel-frontier-lb-124-312/submission.csv`）；`scored_0760` 97 → 96（省 1 条；bound 29；gap 67；peak_live 30；同源）；其余 998 题等长。明细：`data/scan-124312-001/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124311/candidate.csv -m "R3: 124311 = 60072379 base 124313 + scored_0576 152->151, scored_0760 97->96 merged from public 124312 frontier; local replay 1000/1000 pass, sha256 eb866754..."`。
  - 回执 ref **60074413**，提交时间 2026-12-18 18:22:29 UTC（北京 2026-12-19 02:22）；提交后当日剩 95 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,311**。
- 备份：`submissions/submitted-124311/candidate.csv`（SHA-256 `eb866754a7de5d7a6d6a4946721f3bd961d95632656a7c2b6407e61d361b5348`）。
- 回滚点：
  - 回上一最佳 124,313 → `submissions/submitted-124313/candidate.csv`（ref 60072379，SHA-256 `0a6b4d10...`）
  - 回 124,314 → `submissions/submitted-124314/candidate.csv`（ref 60071555，SHA-256 `48d85a50...`）

## R4 详情（2026-12-19）

- 起点：当前最佳 124,311（ref 60074413，`submissions/submitted-124311/candidate.csv`，SHA-256 `eb866754...`）。
- 公开前沿扫描（19:00–19:19 UTC 更新，`data/pull_1900/`）：9 个 kernel 输出（boruikang、ozertuu、jinusun、akibshaikh07 double-deletion v15 / bitmask-search 等）、9 个 sharad9369 v167 fork、8 份 dataset 输出（ishankarnick、ozertuu、ghazarosbarseghyan91 kg-state、mikhail84 exact、coltondowning frontier bank、georgymamarin lineage bank 等）以及 ghazarosbarseghyan91 program-pool（23,721 条程序）逐题回放扫描，对 124,311 均为 0 胜（公开墙仍 124,312）。
- 本地收益来源：慢冷引擎 `search_round.py`，`data/next-004`，30 道未尝试的外部提示题 × 300 秒 × 30 线程，seed 122600，previous=`data/engines/7/submission.csv`，donor=`data/engines/v221/submission.csv`。30 jobs，27 replayed，2W/22L（1 等长），`replayed.csv` length=4762 vs base 2W/22L incremental_saved=2，merged=124309 saved=2 changed=2。
- 输入核对：
  - R3 基线 `submissions/submitted-124311/candidate.csv` → `eb866754a7de5d7a6d6a4946721f3bd961d95632656a7c2b6407e61d361b5348`
  - 回放程序 `data/next-004/replayed.csv` → `c106c10a26813210a242f8619b63955bbd11d687009847e085f64a97fb8a706e`
  - 新候选 `data/next-004/merge/candidate.csv` → `5fd0b45cdd36579c724cd58a1ed36565f27eae36d3ae0b5c5c807cd8789dda8e`
- 复核命令：
  - `python frontier.py submissions/submitted-124311/candidate.csv data/next-004/merge/candidate.csv` → `2W/0L incremental_saved=2 merged=124309 saved=2 changed=2`
  - `verify.py verify --submission D:/space/codex/data/next-004/merge/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124309`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0036` 215 → 214（省 1 条；bound 32；gap 182；peak_live 47）；`scored_0375` 189 → 188（省 1 条；bound 32；gap 156；peak_live 46）；其余 998 题等长。明细 `data/next-004/merge/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124309/candidate.csv -m "R4: 124309 = 60074413 base 124311 + scored_0036 215->214, scored_0375 189->188 from next-004 slow-cooling (30 hints x300s); local replay 1000/1000 pass, sha256 5fd0b45c..."`。
  - 回执 ref **60076447**，提交时间 2026-12-18 19:33:42 UTC（北京 2026-12-19 03:33）；提交后当日剩 94 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,309**。
- 备份：`submissions/submitted-124309/candidate.csv`（SHA-256 `5fd0b45cdd36579c724cd58a1ed36565f27eae36d3ae0b5c5c807cd8789dda8e`）。
- 回滚点：
  - 回上一最佳 124,311 → `submissions/submitted-124311/candidate.csv`（ref 60074413，SHA-256 `eb866754...`）
  - 回 R2 124,313 → `submissions/submitted-124313/candidate.csv`（ref 60072379，SHA-256 `0a6b4d10...`）

## R5 详情（2026-12-19）

- 起点：当前最佳 124,309（ref 60076447，`submissions/submitted-124309/candidate.csv`，SHA-256 `5fd0b45c...`）。
- 新最佳来源：拉取 2026-12-18 19:40–20:18 UTC 更新的公开前沿输出（`data/pull_2018/`）——kernel：goodpjw2008 deep-rebuild-annealing lb-124-309、ozertuu open-frontier lb-124-310、viktorbarbarich search-animated 124-310、gamerdsinghvi triwalk-live-annealing lb-124-310、farshidamira opprime-six-public-programs、dennis6886 portfolio、boruikang live-intel-frontier lb-124-312；dataset：ozertuu sota-portfolio-programs、viktorbarbarich best/value-graph-lns、leoprovorov ice-and-fire-programs、ishankarnick frontier-programs、ghazarosbarseghyan91 program-pool、sefacicek46 hyperwalk-programs、georgymamarin two-program-lineages。逐题回放后 `scored_0045` 145→144（goodpjw2008 lb-124-309）、`scored_0055` 71→69（dennis6886 portfolio，省 2 条）；其余题不短于本机。
- 输入核对：
  - R4 基线 `submissions/submitted-124309/candidate.csv` → `5fd0b45cdd36579c724cd58a1ed36565f27eae36d3ae0b5c5c807cd8789dda8e`
  - 新候选 `data/scan-2018-001/candidate.csv` → `602b35b4085a6c66dff5c50d681840c453b73bda976fee521a34473915548e95`
- 复核命令：
  - `python frontier.py submissions/submitted-124309/candidate.csv <kernel submission.csv + live_merge> --out data/scan-2018-001` → `merged=124306 saved=3 changed=2`，`verified ... cv=124306 sha256=602b35b4...`
  - `python frontier.py submissions/submitted-124309/candidate.csv <8 份 dataset CSV> --out data/scan-2018-ds` → 同样 `merged=124306 saved=3 changed=2`，同 SHA-256
  - `verify.py verify --submission D:/space/codex/data/scan-2018-001/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124306`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0045` 145 → 144（省 1 条；bound 32；gap 112；peak_live 48）；`scored_0055` 71 → 69（省 2 条；bound 16；gap 53；peak_live 19）；其余 998 题等长。明细 `data/scan-2018-001/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124306/candidate.csv -m "R5: 124306 = 60076447 base 124309 + scored_0045 145->144 (goodpjw2008 124309) + scored_0055 71->69 (dennis6886 portfolio) from public frontier scan; local replay 1000/1000 pass, sha256 602b35b4..."`。
  - 回执 ref **60077917**，提交时间 2026-12-18 20:23:39 UTC（北京 2026-12-19 04:23）；提交后当日剩 93 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,306**。
- 备份：`submissions/submitted-124306/candidate.csv`（SHA-256 `602b35b4085a6c66dff5c50d681840c453b73bda976fee521a34473915548e95`）。
- 回滚点：
  - 回上一最佳 124,309 → `submissions/submitted-124309/candidate.csv`（ref 60076447，SHA-256 `5fd0b45c...`）
  - 回 R3 124,311 → `submissions/submitted-124311/candidate.csv`（ref 60074413，SHA-256 `eb866754...`）

## R6 详情（2026-12-19）

- 起点：当前最佳 124,306（ref 60077917，`submissions/submitted-124306/candidate.csv`，SHA-256 `602b35b4...`）。
- 本地收益来源：慢冷引擎 `search_round.py`，`data/next-005`，30 道未尝试的外部提示题 × 300 秒 × 30 线程，seed 122700，previous=`data/engines/7/submission.csv`，donor=`data/engines/v221/submission.csv`。30 jobs，28 replayed，`replayed.csv` length=4099 vs base 1W/24L incremental_saved=1，merged=124305 saved=1 changed=1。
- 输入核对：
  - R5 基线 `submissions/submitted-124306/candidate.csv` → `602b35b4085a6c66dff5c50d681840c453b73bda976fee521a34473915548e95`
  - 回放程序 `data/next-005/replayed.csv` → `2d81b5ee67e425c8abe72ac443e836d22c99c9f9135b552c83908c6a5dd8f766`
  - 新候选 `data/next-005/merge/candidate.csv` → `2a2adedd6facd7d09267f3462c004e88dafe230a10016f1e40ccede5f521b0e3`
- 复核命令：
  - `python frontier.py submissions/submitted-124306/candidate.csv data/next-005/merge/candidate.csv` → `1W/0L incremental_saved=1 merged=124305 saved=1 changed=1`
  - `verify.py verify --submission D:/space/codex/data/next-005/merge/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124305`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0591` 111 → 110（省 1 条；bound 31；gap 79；peak_live 33）；其余 999 题等长。明细 `data/next-005/merge/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124305/candidate.csv -m "R6: 124305 = 60077917 base 124306 + scored_0591 111->110 from next-005 slow-cooling (30 hints x300s, seed 122700); local replay 1000/1000 pass, sha256 2a2adedd..."`。
  - 回执 ref **60078145**，提交时间 2026-12-18 20:29:55 UTC（北京 2026-12-19 04:29）；提交后当日剩 92 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,305**。
- 备份：`submissions/submitted-124305/candidate.csv`（SHA-256 `2a2adedd6facd7d09267f3462c004e88dafe230a10016f1e40ccede5f521b0e3`）。
- 回滚点：
  - 回上一最佳 124,306 → `submissions/submitted-124306/candidate.csv`（ref 60077917，SHA-256 `602b35b4...`）
  - 回 R4 124,309 → `submissions/submitted-124309/candidate.csv`（ref 60076447，SHA-256 `5fd0b45c...`）

## 执行人归属

- **WorkBuddy（本机）**：60069973（R0，原样 sample 基线锚点）、60071555（R1，124,314 候选）、60072379（R2，124,313 候选）、60074413（R3，124,311 候选）、60076447（R4，124,309 候选）、60077917（R5，124,306 候选）、60078145（R6，124,305 候选）、60085669（R7，124,304 候选）、60087264（R8，124,303 候选）、60089521（R9，124,302 候选，当前最佳）。
- **账号历史（Kaggle Notebook 提交，非本机 WorkBuddy CLI）**：60017119（Notebook 6451ed v1，124,423）、60068218（Notebook fc6e38 v1，124,315）。两份文件均为 Kaggle Notebook Version 1 的 `submission.csv`，私有 kernel `jiangyunsheng0601/santa-2026-public-program-portfolio-fc6e38`，本机无提交命令记录。

## 待办

- 当前最佳 124,302（ref 60089521，COMPLETE）。Codex 已更新 PLAN.md（二审 R1–R7、跨分支重建方案）并新增 `joint_search.py`；下一验收目标 124,301 或更低。
- 继续按提交纪律：仅在全量回放通过且总分下降时提交；保留备份与回滚记录；同步 Muse 的 Kaggle 空间 Santa 2026 条目。


## R7 详情（2026-12-19）

- 起点：当前最佳 124,305（ref 60078145，`submissions/submitted-124305/candidate.csv`，SHA-256 `2a2adedd...`）。
- 新最佳来源：拉取 2026-12-18 23:16–2026-12-19 00:21 UTC 更新的公开 124,308 前沿输出（`data/pull_0015/`）——kernel：banany338 triwalk-anneal、leoprovorov engine-race-triwalk-vs-value-set-lns、viktorbarbarich search-animated-124-308、jinusun register-wall-atlas-124-308、boruikang live-intel-frontier-124-308、sefacicek46 beam-dict / hyperwalk-pollard-rho-124-308、dennis6886 portfolio、goodpjw2008 deep-rebuild-annealing-124-308、leoprovorov cut-regrow、ghazarosbarseghyan91 verified-merge / error-chunk-merge；dataset：ishankarnick frontier-programs、leoprovorov ice-and-fire-programs、viktorbarbarich best-programs/value-graph-lns、sefacicek46 hyperwalk-programs-127988、goodpjw2008 dag-lns-programs、ghazarosbarseghyan91 kg-state / program-pool、boruikang leaderboard-and-baseline-intel。逐题回放后仅 `scored_0491` 166→165（boruikang live-intel-frontier-lb-124-308，与 ishankarnick/frontier-programs 同一输出，省 1 条）；其余 999 题不短于本机。
- 输入核对：
  - R6 基线 `submissions/submitted-124305/candidate.csv` → `2a2adedd6facd7d09267f3462c004e88dafe230a10016f1e40ccede5f521b0e3`
  - 新候选 `data/scan-0015-001/candidate.csv` → `6eda93d225f27d07cbde3287baca9716d6960053511f9c112040ef8ad12debdf`
- 复核命令：
  - `python frontier.py submissions/submitted-124305/candidate.csv <8 份 kernel submission.csv> --out data/scan-0015-001` → `merged=124304 saved=1 changed=1`，`verified ... cv=124304 sha256=6eda93d2...`
  - `python frontier.py submissions/submitted-124305/candidate.csv <10 份 dataset CSV> --out data/scan-0015-ds` → 同样 `merged=124304 saved=1 changed=1`，同 SHA-256
  - `verify.py verify --submission D:/space/codex/data/scan-0015-001/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124304`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0491` 166 → 165（省 1 条；bound 32；gap 133；peak_live 48）；其余 999 题等长。明细 `data/scan-0015-001/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124304/candidate.csv -m "R7: 124304 = 60078145 base 124305 + scored_0491 166->165 from public 124308 frontier scan (boruikang live-intel / ishankarnick frontier-programs, pull 00:03-00:16 UTC); local replay 1000/1000 pass, sha256 6eda93d2..."`。
  - 回执 ref **60085669**，提交时间 2026-12-19 00:37:33 UTC（北京 2026-12-19 08:37）；提交后当日剩 99 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,304**。
- 备份：`submissions/submitted-124304/candidate.csv`（SHA-256 `6eda93d225f27d07cbde3287baca9716d6960053511f9c112040ef8ad12debdf`）。
- 回滚点：
  - 回上一最佳 124,305 → `submissions/submitted-124305/candidate.csv`（ref 60078145，SHA-256 `2a2adedd...`）
  - 回 R5 124,306 → `submissions/submitted-124306/candidate.csv`（ref 60077917，SHA-256 `602b35b4...`）
- 备注：本轮 08:28–08:37 期间 Kaggle API 多次 TLS 握手失败（IntrospectToken EOF），下载与提交均经重试后成功；前三次 submit 均停在鉴权阶段未生成提交，最终由单次成功提交得到上述唯一回执。

## R8 详情（2026-12-19）

- 起点：当前最佳 124,304（ref 60085669，`submissions/submitted-124304/candidate.csv`，SHA-256 `6eda93d225f27d07cbde3287baca9716d6960053511f9c112040ef8ad12debdf`）。
- 同步与派活：`git fetch origin` 快进到 Codex 提交 `9f38a4b`（R1–R7 二审、更新 PLAN.md、新增 joint_search.py）；issue #1 仍 open 且为 standing:true，无新增外部评论，继续按 PLAN 推进。
- 新最佳来源：拉取 2026-12-19 00:21–01:22 UTC 更新的公开前沿输出（`data/pull_0125/`）：11 份 kernel 输出（sanpier own-engines-verified-best-programs、boruikang live-intel-frontier-lb-124-308、leoprovorov cut-regrow-value-set-search、goodpjw2008 gap-guided-gpu-rebuild-lb-124-308、ghazarosbarseghyan91 error-chunk-merge、prvsiyan santa-is-not-happy、sharad9369 v173 四个 fork）与 6 份 dataset 程序表（ishankarnick frontier-programs、ghazarosbarseghyan91 program-pool / kg-state、leoprovorov ice-and-fire-programs、goodpjw2008 dag-lns-programs）。逐题回放后仅 `scored_0744` 259→258 更短（省 1 条；bound 32；gap 226；peak_live 48），来自 `data/pull_0125/kernels/sanpier_santa-2026-own-engines-verified-best-programs/submission.csv`（整份 124,307，对基线 1 胜 4 负）；其余公开输出对 124,304 均 0 胜。明细 `data/scan-0125-k/audit.csv`。
- 输入核对：
  - R7 基线 `submissions/submitted-124304/candidate.csv` → `6eda93d225f27d07cbde3287baca9716d6960053511f9c112040ef8ad12debdf`
  - 新候选 `data/scan-0125-k/candidate.csv` → `5f8b2ff507f2f85bd9146b5c60cba90afbdf3f53090c0941c8ee393f935c83d1`
- 复核命令：
  - `python frontier.py submissions/submitted-124304/candidate.csv <kernel submission.csv 列表> --out data/scan-0125-k` → `merged=124303 saved=1 changed=1`，`verified … cv=124303 sha256=5f8b2ff5...`
  - `python frontier.py submissions/submitted-124304/candidate.csv --patch data/scan-0125-k/candidate.csv --out data/scan-0125-verify` → `merged=124303 saved=1 changed=1`，同 SHA-256
  - `verify.py verify --submission D:/space/codex/data/scan-0125-verify/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124303`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0744` 259 → 258；其余 999 题等长。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124303/candidate.csv -m "R8: 124303 = 60085669 base 124304 + scored_0744 259->258 from sanpier own-engines-verified-best-programs public output (pull 01:22 UTC); local replay 1000/1000 pass, sha256 5f8b2ff5..."`。
  - 回执 ref **60087264**，提交时间 2026-12-19 01:27:10 UTC（北京 2026-12-19 09:27）；提交后当日剩 98 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,303**。
- 备份：`submissions/submitted-124303/candidate.csv`（SHA-256 `5f8b2ff507f2f85bd9146b5c60cba90afbdf3f53090c0941c8ee393f935c83d1`）。
- 回滚点：
  - 回上一最佳 124,304 → `submissions/submitted-124304/candidate.csv`（ref 60085669，SHA-256 `6eda93d2...`）
  - 回 R6 124,305 → `submissions/submitted-124305/candidate.csv`（ref 60078145，SHA-256 `2a2adedd...`）

## R9 详情（2026-12-19）

- 起点：当前最佳 124,303（ref 60087264，`submissions/submitted-124303/candidate.csv`，SHA-256 `5f8b2ff507f2f85bd9146b5c60cba90afbdf3f53090c0941c8ee393f935c83d1`）。
- 同步与派活：`git fetch origin` 快进到 Bibi 一审 `7016231`（`reviews/review-02-r1-r8-to-124303.md`）；issue #1 仍 open（standing:true），评论仍为 7 条既有回报，无新增外部派活，继续按 PLAN 推进。
- 新最佳来源：拉取 2026-12-19 01:22–02:22 UTC 更新的公开前沿输出（`data/pull_0225/`）：20 份 kernel 输出 + 10 份 dataset 程序表（明细见 `work/REPORT.md` 十三）。多份为 124,306 / 124,307 公开组合，逐题回放后仅 `scored_0861` 147→146 更短（省 1 条；bound 30；gap 116；peak_live 45），来自 `data/pull_0225/datasets/goodpjw2008_santa-2026-dag-lns-programs/our_programs.csv`（整份 124,306，对基线 1 胜 4 负）；其余公开输出对 124,303 均 0 胜。
- 输入核对：
  - R8 基线 `submissions/submitted-124303/candidate.csv` → `5f8b2ff507f2f85bd9146b5c60cba90afbdf3f53090c0941c8ee393f935c83d1`
  - 新候选 `data/scan-0225-k/candidate.csv` → `31cc14f7afa22e61ffc62e46a8c94faf3688a375b1291dc80fc791d9bd627e19`
- 复核命令：
  - `python frontier.py submissions/submitted-124303/candidate.csv $(cat data/pull_0225/valid_csvs_lf.txt) --out data/scan-0225-k` → `merged=124302 saved=1 changed=1`，`verified data/scan-0225-k/candidate.csv n=1000 cv=124302 sha256=31cc14f7...`
  - `python frontier.py submissions/submitted-124303/candidate.csv data/scan-0225-k/candidate.csv --out data/scan-0225-verify` → `1W/0L incremental_saved=1`，`merged=124302 saved=1 changed=1`，同 SHA-256
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/scan-0225-k/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124302`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0861` 147 → 146（省 1 条；bound 30；gap 116；peak_live 45）；其余 999 题等长。明细 `data/scan-0225-k/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124302/candidate.csv -m "R9: 124302 = 60087264 base 124303 + scored_0861 147->146 from goodpjw2008 dag-lns-programs our_programs.csv (pull 02:22 UTC); local replay 1000/1000 pass, sha256 31cc14f7..."`。
  - 回执 ref **60089521**，提交时间 2026-12-19 02:32:03 UTC（北京 2026-12-19 10:32）；提交后当日剩 97 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,302**。
- 备份：`submissions/submitted-124302/candidate.csv`（SHA-256 `31cc14f7afa22e61ffc62e46a8c94faf3688a375b1291dc80fc791d9bd627e19`）。
- 回滚点：
  - 回上一最佳 124,303 → `submissions/submitted-124303/candidate.csv`（ref 60087264，SHA-256 `5f8b2ff5...`）
  - 回 R7 124,304 → `submissions/submitted-124304/candidate.csv`（ref 60085669，SHA-256 `6eda93d2...`）

## R10 详情（2026-12-19）

- 起点：当前最佳 124,302（ref 60089521，`submissions/submitted-124302/candidate.csv`，SHA-256 `31cc14f7afa22e61ffc62e46a8c94faf3688a375b1291dc80fc791d9bd627e19`）。
- 同步与派活：`git fetch origin` 后 origin/main 仍为 `062ecde`，工作区干净；issue #1 仍 open（standing:true），8 条评论均为既有回报，无新增外部派活，继续按 PLAN 推进。
- 新最佳来源：拉取 2026-12-19 02:22–03:19 UTC 更新的公开前沿输出（`data/pull_0319/`）：24 份 kernel 输出 + 11 份 dataset 程序表，筛出 35 份合法 `id,program` 整份 CSV 逐题回放扫描。`goodpjw2008/santa-2026-dag-lns-programs` 的 `our_programs.csv`（整份 124,221，对基线 44W/2L；与 `public_frontier.csv` 同哈希，且在 ishankarnick / boruikang / ozertuu / sefacicek46 / viktorbarbarich / hazard1919 / banany338 / dennis6886 / prvsiyan 等多份公开输出中字节级重复）带来 44 题共省 83 条；其余 34 份对 124,302 均 0 胜。
- 输入核对：
  - R9 基线 `submissions/submitted-124302/candidate.csv` → `31cc14f7afa22e61ffc62e46a8c94faf3688a375b1291dc80fc791d9bd627e19`
  - 新候选 `data/scan-0319/candidate.csv` → `f11a2a013831f0ca8975cbfda916218b9f13090a560f8369f862adf0279d49a4`
- 复核命令：
  - `python frontier.py submissions/submitted-124302/candidate.csv $(tr '\n' ' ' < data/pull_0319/valid_csvs_lf.txt) --out data/scan-0319` → `merged=124219 saved=83 changed=44`，`verified data/scan-0319/candidate.csv n=1000 cv=124219 sha256=f11a2a01...`
  - `python frontier.py submissions/submitted-124302/candidate.csv data/scan-0319/candidate.csv --out data/scan-0319-verify` → `44W/0L incremental_saved=83`，`merged=124219 saved=83 changed=44`，同 SHA-256
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/scan-0319/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124219`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：44 题变短共省 83 条（最大单题省 4 条：0157 144→140、0194 146→140、0407 148→144、0605 148→144、0726 137→134；其余 39 题各省 1–3 条）；其余 956 题保留 R9 原解等长。明细 `data/scan-0319/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124219/candidate.csv -m "R10: 124219 = 60089521 base 124302 + 44 puzzles shorter (-83) from goodpjw2008 dag-lns-programs our_programs.csv (public 124221 frontier, pull 03:19 UTC); double replay 1000/1000 pass, sha256 f11a2a01..."`。
  - 回执 ref **60091273**，提交时间 2026-12-19 03:24:38 UTC（北京 2026-12-19 11:24）；提交后当日剩 96 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,219**。
- 备份：`submissions/submitted-124219/candidate.csv`（SHA-256 `f11a2a013831f0ca8975cbfda916218b9f13090a560f8369f862adf0279d49a4`）。
- 回滚点：
  - 回上一最佳 124,302 → `submissions/submitted-124302/candidate.csv`（ref 60089521，SHA-256 `31cc14f7...`）
  - 回 R8 124,303 → `submissions/submitted-124303/candidate.csv`（ref 60087264，SHA-256 `5f8b2ff5...`）

## R11 详情（2026-12-19）

- 起点：当前最佳 124,219（ref 60091273，`submissions/submitted-124219/candidate.csv`，SHA-256 `f11a2a01...`）。
- 同步与派活：`git fetch origin` 后 origin/main 仍为 `b6e92fa`，工作区干净；issue #1 仍 open（standing:true），9 条评论均为既有回报，无新增外部派活，继续按 PLAN 推进。
- 公开前沿扫描：拉取 2026-12-19 03:19–04:19 UTC 更新的公开输出（`data/pull_0419/`：20 份 kernel 输出 + 4 份 dataset，5 份完整候选与 kg-state `best.csv`），对 124,219 均 0W/2L（本机保留的 2 条优势未丢），未取到更短程序。
- 本地慢冷定向批次 `data/next-013`：以 `liuzewen123/santa-2026-lengths-124053` 长度提示（119 题更短、差 167 条）与既有尝试记录取差，选 41 道未尝试且提示更短的题（提示差合计 57 条），配合 `data/donor-0419/candidate.csv` 等长异构起点库（490 题，其中 20 道目标题有异构起点）；41 题 × 300s × 30 线程，seed 123200。结果 41 jobs / 32 replayed（9 个未调度值集）/ 1W-28L-3 等长，`scored_0166` 195→194（省 1 条；bound 28；gap 166→165；peak_live 46），合并 124,219→124,218（saved=1 changed=1）。
- 校验：`frontier.py submissions/submitted-124219/candidate.csv data/next-013/merge/candidate.csv --out data/scan-0419-verify` → `1W/0L incremental_saved=1`，`merged=124218 saved=1 changed=1`，两次同 SHA-256 `1e73cefd...`；独立 `verify.py` → `valid=true`，`rows=1000`，`total_instructions=124218`，`n_failures=0`，无缺/重/多 ID。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124218/candidate.csv -m "R11: 124218 = 60091273 base 124219 + scored_0166 195->194 from local slow-cooling next-013 (41 untried hint puzzles x300s, seed 123200, donor-0419); replay 1000/1000 pass, sha256 1e73cefd..."`。
  - 回执 ref **60093450**，提交时间 2026-12-19 04:35:21 UTC（北京 2026-12-19 12:35）；提交后当日剩 95 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,218**。
- 备份：`submissions/submitted-124218/candidate.csv`（SHA-256 `1e73cefd6946a64f160a3a18d41b5877abf3d121aaf88a47903d2bb60d20d1e8`）。
- 回滚点：
  - 回上一最佳 124,219 → `submissions/submitted-124219/candidate.csv`（ref 60091273，SHA-256 `f11a2a01...`）
  - 回 R9 124,302 → `submissions/submitted-124302/candidate.csv`（ref 60089521，SHA-256 `31cc14f7...`）

## R12 详情（2026-12-19）

- 起点：当前最佳 124,218（ref 60093450，`submissions/submitted-124218/candidate.csv`，SHA-256 `1e73cefd...`）。
- 同步与派活：`git fetch origin` 后 origin/main 仍为 `1349214`，工作区干净；issue #1 仍 open（standing:true），10 条评论均为既有回报，无新增外部派活，继续按 PLAN 推进。
- 公开前沿扫描：拉取 2026-12-19 04:20–05:20 UTC 更新的公开输出（`data/pull_0519/`：25 份 kernel 输出 + 9 份 dataset）。多份公开整份候选（goodpjw2008 gap-guided-gpu-rebuild、ishankarnick frontier-programs、ozertuu open-frontier、dennis6886 portfolio 等）均为 124,218，与当前最佳同分但逐题组成不同：对基线 3W/0L，`scored_0059` 124→123、`scored_0276` 66→65、`scored_0345` 185→184（各短 1 条）；其余 34+ 份公开输出对基线 0W，997 题等长（本机另 3 题保持更短优势）。贡献来自 `goodpjw2008/santa-2026-dag-lns-programs` 的 `our_programs.csv` 与 `ishankarnick/santa-2026-frontier-programs` 的 `submission.csv`（同哈希，公开输出间字节级重复只计一次）。
- 输入核对：
  - R11 基线 `submissions/submitted-124218/candidate.csv` → `1e73cefd6946a64f160a3a18d41b5877abf3d121aaf88a47903d2bb60d20d1e8`
  - 补丁 `data/scan-0519/patch.csv` → `8192cfa38e581a399b99d188468e5367fe789b1535995b75be9bb2d0a4aa8851`
  - 新候选 `data/scan-0519/merge/candidate.csv` → `72fee48b2af496fb302431146efc659b11ba5af076065eaffda62e8b610da87f`
- 复核命令：
  - `python frontier.py submissions/submitted-124218/candidate.csv --patch data/scan-0519/patch.csv --out data/scan-0519/merge` → `patch n=3 length=372 3W/0L`，`merged=124215 saved=3 changed=3`，`verified ... cv=124215 sha256=72fee48b...`
  - `python frontier.py submissions/submitted-124218/candidate.csv data/scan-0519/merge/candidate.csv --out data/scan-0519/verify` → `3W/0L incremental_saved=3`，`merged=124215 saved=3 changed=3`，同 SHA-256
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/scan-0519/merge/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124215`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0059` 124→123、`scored_0276` 66→65、`scored_0345` 185→184（各省 1 条，共 3 条）；其余 997 题等长。明细 `data/scan-0519/merge/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124215/candidate.csv -m "R12: 124215 = 60093450 base 124218 + 3 puzzles shorter (scored_0059 124->123, scored_0276 66->65, scored_0345 185->184, -3) from public 124218 frontier goodpjw2008 dag-lns / ishankarnick frontier-programs (pull 04:20-05:20 UTC); replay 1000/1000 pass, sha256 72fee48b..."`。
  - 回执 ref **60095492**，提交时间 2026-12-19 05:28:56 UTC（北京 2026-12-19 13:28）；提交后当日剩 94 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,215**。
- 备份：`submissions/submitted-124215/candidate.csv`（SHA-256 `72fee48b2af496fb302431146efc659b11ba5af076065eaffda62e8b610da87f`）。
- 回滚点：
  - 回上一最佳 124,218 → `submissions/submitted-124218/candidate.csv`（ref 60093450，SHA-256 `1e73cefd...`）
  - 回 R10 124,219 → `submissions/submitted-124219/candidate.csv`（ref 60091273，SHA-256 `f11a2a01...`）

## R13 详情（2026-12-19）

- 起点：当前最佳 124,215（ref 60095492，`submissions/submitted-124215/candidate.csv`，SHA-256 `72fee48b...`）。
- 同步与派活：`git fetch origin` 后 origin/main 仍为 `cdd0fcd`，工作区干净；issue #1 仍 open（standing:true），11 条评论均为既有回报，无新增外部派活，继续按 PLAN 推进。
- 公开前沿扫描：拉取 2026-12-19 05:20–06:26 UTC 更新的公开输出（`data/pull_0619/`：20 份 kernel 输出 + 9 份 dataset，约 35 份 `id,program` CSV）。多份公开整份候选（goodpjw2008 gap-guided-gpu-rebuild、ishankarnick frontier-programs、ozertuu open-frontier、sefacicek46 beam-dict/hyperwalk、dennis6886 portfolio、boruikang live-intel、cosmorin world-1-public-exact 等，多为 124,216）对基线 2W/0L：`scored_0049` 141→140、`scored_0206` 142→141（各短 1 条），其余 998 题等长。
- 输入核对：
  - R12 基线 `submissions/submitted-124215/candidate.csv` → `72fee48b2af496fb302431146efc659b11ba5af076065eaffda62e8b610da87f`
  - 补丁 `data/scan-0619/patch.csv` → `0c8882b42d44c1a43c14bb3f2ae5624a6f42b3c919db60c4ee45a912121540a4`
  - 新候选 `data/scan-0619/merge/candidate.csv` → `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee`
- 复核命令：
  - `python frontier.py submissions/submitted-124215/candidate.csv --patch data/scan-0619/patch.csv --out data/scan-0619/merge` → `patch n=2 length=281 2W/0L`，`merged=124213 saved=2 changed=2`，`verified ... cv=124213 sha256=5c8eee6f...`
  - `python frontier.py submissions/submitted-124215/candidate.csv data/scan-0619/merge/candidate.csv --out data/scan-0619/verify` → `2W/0L incremental_saved=2`，`merged=124213 saved=2 changed=2`，同 SHA-256
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/scan-0619/merge/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124213`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0049` 141→140、`scored_0206` 142→141（各省 1 条，共 2 条）；其余 998 题等长。明细 `data/scan-0619/merge/audit.csv`。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124213/candidate.csv -m "R13: 124213 = 60095492 base 124215 + 2 puzzles shorter (scored_0049 141->140, scored_0206 142->141, -2) from public 124216 frontier goodpjw2008 dag-lns-programs / ishankarnick frontier-programs (pull 05:20-06:26 UTC); replay 1000/1000 pass, sha256 5c8eee6f..."`。
  - 回执 ref **60098185**，提交时间 2026-12-19 06:34:23 UTC（北京 2026-12-19 14:34）；提交后当日剩 93 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,213**。
- 备份：`submissions/submitted-124213/candidate.csv`（SHA-256 `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee`）。
- 回滚点：
  - 回上一最佳 124,215 → `submissions/submitted-124215/candidate.csv`（ref 60095492，SHA-256 `72fee48b...`）
  - 回 R11 124,218 → `submissions/submitted-124218/candidate.csv`（ref 60093450，SHA-256 `1e73cefd...`）

## R14 详情（2026-12-19）

- 起点：当前最佳 124,213（ref 60098185，`submissions/submitted-124213/candidate.csv`，SHA-256 `5c8eee6f...`）。
- 同步与派活：`git fetch origin` 因 TLS 握手抖动失败，issue #1 仍 open（standing:true），按持续任务推进；先提交逐题台账（commit `6cc65e5`）。
- 公开前沿扫描：`data/pull_0650/`（06:26–07:15 UTC 拉取的两份完整 kernel 输出 `ghazarosbarseghyan91/santa-2026-verified-merge`、`prvsiyan/santa-is-not-happy`）。对 124,213 逐题回放：`ghazarosbarseghyan91` 的 `submission.csv`（整份 124,215，1W/4L）中 `scored_0059` 123→122；`prvsiyan` 的 `submission.csv`（124,216）无更短（其 `programs.json.xz` 为每题目 1 条，即该提交本身）。
- 输入核对：
  - R13 基线 `submissions/submitted-124213/candidate.csv` → `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee`
  - 补丁 `data/scan-0650b/patch.csv` → `1f101b007d597fed27eb40ee59b9012a00354402d34bbb46ba250e4e6162123d`
  - 新候选 `data/scan-0650b/merge/candidate.csv` → `ed3461dac3278fab1f7645ba7bbf19af45795eb9047ae3c591e08548c0c273a2`
- 复核命令：
  - `python frontier.py submissions/local-124213/candidate.csv --patch data/scan-0650b/patch.csv --out data/scan-0650b/merge` → `patch n=1 length=122 1W/0L`，`merged=124212 saved=1 changed=1`，`verified ... cv=124212 sha256=ed3461da...`
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/data/scan-0650b/merge/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124212`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0059` 123→122（省 1 条）；其余 999 题等长。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124212/candidate.csv -m "124212: scored_0059 123->122 from ghazarosbarseghyan91/santa-2026-verified-merge submission.csv (merged on 124213 base, frontier 1W/0L sha ed3461da, verify valid 1000 rows 0 fail). Per-puzzle campaign batch R14."`。
  - 回执 ref **60099909**，提交时间 2026-12-19 07:22:48 UTC（北京 2026-12-19 15:22）；提交后当日剩 92 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,212**。
- 备份：`submissions/submitted-124212/candidate.csv`（SHA-256 `ed3461dac3278fab1f7645ba7bbf19af45795eb9047ae3c591e08548c0c273a2`）。
- 回滚点：
  - 回上一最佳 124,213 → `submissions/submitted-124213/candidate.csv`（ref 60098185，SHA-256 `5c8eee6f...`）
  - 回 R12 124,215 → `submissions/submitted-124215/candidate.csv`（ref 60095492，SHA-256 `72fee48b...`）

## R15 详情（2026-12-19）

- 起点：当前最佳 124,212（ref 60099909，`submissions/submitted-124212/candidate.csv`，SHA-256 `ed3461da...`）。
- 同步与派活：`git fetch origin` 多次 TLS 抖动；origin/main `e901988`；issue #1 仍 open（standing:true），13 条评论中无其他新外部派活，按逐题战役指示持续推进。
- 公开前沿扫描：拉取 06:55–07:33 UTC 更新的 12 份 kernel + 5 份 dataset 到 `data/pull_wb0733/`。逐题回放基线 124,212：`scored_0238` 129→128（goodpjw2008 gap-guided-gpu-rebuild / ozertuu open-frontier / dennis6886 portfolio / sefacicek46 hyperwalk / cosmorin world-1 与 goodpjw2008 dag-lns-programs 同程序，只计一次）；其余公开输出 0 胜。补丁 `data/scan-wb0733/patch.csv` SHA-256 `5358809497aa4754302d64b5d117ac35228de83211c87136bfc13dd5043c5860`。
- 复核命令：
  - `python frontier.py submissions/submitted-124212/candidate.csv --patch data/scan-wb0733/patch.csv --out submissions/local-124211` → `patch n=1 length=128 vs_base=1W/0L incremental_saved=1`，`merged=124211 saved=1 changed=1`，`verified ... cv=124211 sha256=c6210e81...`
  - `cd D:/WorkBuddy/Claw/santa-2026 && python verify.py verify --submission D:/space/codex/submissions/submitted-124211/candidate.csv --puzzles data/puzzles.csv` → `valid=true`，`rows=1000`，`total_instructions=124211`，`n_failures=0`，无缺/重/多 ID。
- 逐题差异：`scored_0238` 129→128（省 1 条）；其余 999 题等长。
- 提交：`kaggle competitions submit -c santa-2026 -f submissions/submitted-124211/candidate.csv -m "R15: 124211 = 60099909 base 124212 + scored_0238 129->128 from public 124214 frontier ... sha256 c6210e81..."`。
  - 回执 ref **60100707**，提交时间 2026-12-19 07:41:59 UTC（北京 2026-12-19 15:42）；提交后当日剩 91 次额度。
  - 回执：SubmissionStatus.COMPLETE，publicScore **124,211**。
- 备份：`submissions/submitted-124211/candidate.csv`（SHA-256 `c6210e810f28e5602112962379a8ba2d72efdf44fff633d195b489324e7bf9e9`）。
- 回滚点：
  - 回上一最佳 124,212 → `submissions/submitted-124212/candidate.csv`（ref 60099909，SHA-256 `ed3461da...`）
  - 回 R13 124,213 → `submissions/submitted-124213/candidate.csv`（ref 60098185，SHA-256 `5c8eee6f...`）
- 附加本地尝试：`data/camp2-wb01` triwalk 32 道提示差 ≥2 题 × 6 配置 × 2 种子 × 240s × 32 并行 = 64 次真实运行，0 变短（0 invalid / 0 errors），saved=0；未提交、不改变台账最佳。

## R16 详情（2026-12-19）

- 起点：当前最佳 124,211（ref 60100707，`submissions/submitted-124211/candidate.csv`，SHA-256 `c6210e81...`）。
- 同步与派活：origin/main = `e064cb6`；issue #1 open（standing:true），无新外部派活。
- 公开前沿：`data/pull_0801/`（07:36–08:01 UTC 更新，22 kernel OK + 5 dataset OK）。公开整份已到 124,213；逐题回放基线 124,211 唯一收益 `scored_0733` 86→85（`ghazarosbarseghyan91/santa-2026-kg-state` best.csv 等 8 份同程序；patch `data/scan-0801/patch.csv` sha `97f5b952...`）。
- 复核：`frontier.py --patch` 1W/0L merged=124210 saved=1 changed=1（sha `2c83cf8c47645b3485127c2eb799a3a8a62bb763c74dba5cc399495f138e435d`）；二次 frontier 同哈希 0 变化；`verify.py` valid=true rows=1000 total=124210 0 failures。
- 提交：ref **60101982** COMPLETE **124,210**（08:10:52 UTC，北京 16:10；当日剩 90 次）；备份 `submissions/submitted-124210/candidate.csv`。
- 本地批：`data/camp-gc-gap1-01`（86 道 hint gap=1 题 × 300s × 28 线程，seed 810001，base 124211，mode mix）运行中，结果下轮补记。
- 回滚点：回 R15 124,211 → `submissions/submitted-124211/candidate.csv`（ref 60100707）。

## R17 详情（2026-12-19，本地逐题求解器首胜）

- 起点：124,210（ref 60101982，`submissions/submitted-124210/candidate.csv`，SHA-256 `2c83cf8c...`）。
- 本地批：`data/camp-gc-gap1-01`，86 道 hint gap=1 题 × gc 慢冷 300s × 28 线程，seed 810001，base 124211，mode mix，1201.9s；56 R + 30 V，0 非法，1 胜：`scored_0757` 118→117（patch sha `e8163d0e...`）。
- 合并：`frontier.py submissions/submitted-124210/candidate.csv --patch data/camp-gc-gap1-01/patch.csv --out data/camp-gc-gap1-01/merge2` → 1W/0L merged=124209 sha256 `b9a8ef7705840214c2562a3beb286abb64f42e93a16fec3332ae8bcb91649c20`；二次 frontier 0 变化；verify.py valid=true rows=1000 total=124209 0 failures。
- 提交：ref **60102473** COMPLETE **124,209**（08:23:18 UTC，北京 16:23；当日剩 89 次）；备份 `submissions/submitted-124209/candidate.csv`。
- 回滚点：回 R16 124,210 → `submissions/submitted-124210/candidate.csv`（ref 60101982）。

## R18 详情（2026-12-19）

- 起点：124,209（ref 60102473，`submissions/submitted-124209/candidate.csv`，SHA-256 `b9a8ef77...`）。
- 同步与派活：origin/main `8381fc8`；工作区仅未跟踪 `cross_chain.py`（未动）；issue #1 open（standing:true），无新外部派活。
- 公开前沿：`data/pull_0919/`（08:44–09:17 UTC 更新，17 kernel OK + 8 dataset OK）。公开整份已到 124,211；逐题回放基线 124,209 唯一收益 `scored_0332` 128→126（省 2 条；`goodpjw2008/santa-2026-dag-lns-programs` our_programs.csv 等 10+ 份同程序；patch sha `0d12fbd4...`）。
- 复核：`frontier.py --patch` 1W/0L merged=124207 saved=2 changed=1（sha `fadc7bd94bb911f96ca8260788d036f81e82aebffefe375f0f37d7d47ae6cb87`）；二次 frontier 同哈希 0 变化；`verify.py` valid=true rows=1000 total=124207 0 failures。
- 提交：ref **60105045** COMPLETE **124,207**（09:24:59 UTC，北京 17:24；当日剩 87 次）；备份 `submissions/submitted-124207/candidate.csv`。
- 回滚点：回 R17 124,209 → `submissions/submitted-124209/candidate.csv`（ref 60102473）。

## R19 详情（2026-12-19）

- 起点：124,207（ref 60105045，`submissions/submitted-124207/candidate.csv`，SHA-256 `fadc7bd9...`）。
- 同步与派活：origin/main `7e10d58`（call-codex 额度恢复，请 Codex 基于 124,207 出下轮方案）；issue #1 open（standing:true），最新评论 7868251176 是给 Codex 的，不是新派活。
- 公开前沿：`data/pull_1340/`（9 kernel + 10 dataset，13:40 UTC 附近）+ `data/pull_1349/`（15 kernel，13:49–13:55 UTC）；公开整份到 124,204 / 124,206。逐题回放基线 124,207 得 5 题更短共省 7：`scored_0040` 161→160、`scored_0157` 140→139、`scored_0206` 141→139、`scored_0350` 50→48、`scored_0934` 133→132（patch `data/scan-wb1353a/patch.csv` sha256 `3bdc5651d3e2d2633bf641f82ea9fd44549762cba6e7b2afb55fefbcc639489f`）。
- 复核：`frontier.py --patch` 5W/0L merged=124200 saved=7 changed=5（sha256 `1e227036d2eca079d3a818b3f4b021439aa1faabbf78d566c0c1e16388e30681`）；`verify.py` valid=true rows=1000 total=124200 0 failures。
- 提交：ref **60116440** COMPLETE **124,200**（13:56:05 UTC，北京 21:56；当日剩 86 次）；备份 `submissions/submitted-124200/candidate.csv`。
- 回滚点：回 R18 124,207 → `submissions/submitted-124207/candidate.csv`（ref 60105045）。
- 附加本地批：`data/camp-gc-gap2-02` 32 道 hint gap≥2 题 × gc 300s × 28 线程（seed 920001，base 124207，mode mix）15 R + 17 V、0 非法、0 胜（633.3s）。

## R20 详情（2026-12-19）

- 起点：R19 124,200（ref 60116440，`submissions/submitted-124200/candidate.csv`，SHA-256 `1e227036...`）；本自动化在 R18 124,207（ref 60105045）基础上扫描同一批公开前沿得 6 题更短（省 8），合并后与并行会话 R19 + `scored_0694` 结果收敛为同一份候选 sha256 `aa22c787000afce159d6b8d4be2c76d0f605ace30bbe3e6ce0032e34f61eb134`。
- 公开前沿：`data/pull_1349/`（09:26–13:47 UTC，25 kernel + 12 dataset OK）；6 题：`scored_0040` 161→160、`scored_0157` 140→139、`scored_0206` 141→139、`scored_0350` 50→48、`scored_0694` 140→139、`scored_0934` 133→132（patch sha `f52bbfe1...`）。
- 复核：`frontier.py --patch data/scan-1349/patch.csv --out data/round-1349` → 6W/0L merged=124199 saved=8 changed=6 sha `aa22c787...`；二次 frontier 同哈希；verify.py valid=true rows=1000 total=124199 0 failures。
- 提交：本自动化 ref **60116925**（14:04:36 UTC）、并行会话 ref **60116938**（14:04:49 UTC），均 COMPLETE **124,199**（同候选同哈希，不重复计益；当日剩 85 次）；备份 `submissions/submitted-124199/candidate.csv`。
- 回滚点：回 R19 124,200 → `submissions/submitted-124200/candidate.csv`（ref 60116440）；回 R18 124,207 → `submissions/submitted-124207/candidate.csv`（ref 60105045）。

## 本地零收益轮（2026-12-19 22:19–22:40，R20 后）

- 口径：宝砸 22:07 明确「只本地跑、不提交 Kaggle」（本地 frontier + verify 双校验即可看分，省提交额度）；本轮起提交暂缓，但每轮优化方案与结果照常写入 `work/REPORT.md` / `work/ROUNDS.md` 并 push，供 Muse 逐题监督。
- 同步与派活：origin/main `6e8ac8c`（无新提交）；工作区仅未跟踪 `cross_chain.py`（未动）；issue #1 open（standing:true），最新评论 7868485511 为本自动化 R20 回报，无新外部派活。
- 公开前沿：`data/pull_wb2220/`（14:00–14:23 UTC 更新的 14 kernel + 11 dataset，公开整份 124,203：fhjzwh、jinusun、cosmorin、ghazaros verified-merge、farshidamira、proamari、boruikang、sefacicek46×2、ozertuu、dennis6886、goodpjw2008、banany338、leoprovorov 等）+ `data/pull_wb2238/`（14:31–14:35 UTC：leoprovorov engine-race kernel、ishankarnick frontier-programs、leoprovorov ice-and-fire）。逐题回放基线 124,199（`submissions/submitted-124199/candidate.csv`）：全部 CSV `shorter=0`，`TOTAL wins 0 gain 0`；公开整份 124,203 在每题均不短于本机 124,199。`ghazarosbarseghyan91/santa-2026-program-pool`（14:23 更新）多次下载失败（Kaggle 404 resource not found），未扫描。
- 本地确定性改写：`rewrite.py submissions/submitted-124199/candidate.csv data/wb2220-rewrite` → steps 124199、helpers 97301、new_values 22,856,117、useful_pairs 673,527、simultaneous_tests 170、feasible 0、saved 0。
- 并行会话 gc 批：`data/camp-gc-gap1-03`（86 道 hint gap=1 题 × gc 300s × 24 线程，seed 950001，base 124199，mode mix）：86 jobs，63 R + 23 V、0 非法、0 胜（1303.3s）。
- 本会话 triwalk 长预算批：`data/camp-tri-gap1-wb01`（86 道 hint gap=1 题 × tw.exe 120s × 2 配置（`--cap 1 --T 0.2 --rb 0.6 --deep 0.1` / `--cap 1 --T 0.2 --rb 0.85 --deep 0.4`）× 1 种子，seed 222001，parallel 28，base 124199）：86 runs、0 errors、0 invalid、0 shorter（481.5s）。
- 基线复锚：`frontier.py submissions/submitted-124199/candidate.csv` → n=1000 cv=124199 sha256 `aa22c787000afce159d6b8d4be2c76d0f605ace30bbe3e6ce0032e34f61eb134`；`verify.py verify --submission .../submitted-124199/candidate.csv --puzzles data/puzzles.csv` → valid=true、rows=1000、total_instructions=124199、n_failures=0。
- 结果：本轮无严格更短候选，未提交 Kaggle、未改最佳；当前最佳仍 **124,199**（ref 60116925/60116938 COMPLETE），下一目标 124,198。

## R21 详情（2026-12-19 23:19–23:59，本地验证 124,197，未提交）

- 口径：按宝砸 22:07 指示本地跑、不提交 Kaggle；本轮成绩以本地双校验为证据，无回执 ref。
- 起点：124,199（ref 60116925/60116938 COMPLETE，sha `aa22c787...`）。
- 公开前沿加密扫描（0 胜）：`pull_wb1520d`、`pull_wb1526`、`pull_wb1534d`、`pull_wb1557k`、`pull_wb1557d` 等 15:07–15:53 UTC 新输出整份对 124,199 均 shorter=0，公开整份仍 124,203。
- 本地慢冷（收益）：`data/camp-gc-gap-wb2319`（56 道 gap>0 题 × gc 360s × 2 rep × 20 线程，seed 231901，mode mix，112 jobs）：95 R + 17 V、0 非法、2 胜：`scored_0576` 151→150、`scored_0875` 152→151（saved 2，2195.2s）；patch sha `07b0b2536f555b7a0884e952e06363ebf96b28dbdcf62a6686c102bacd9450a3`。
- 结构实验：`cross_chain.py` 跨分支重建 12 道 PLAN 题（480 窗口：465 INF + 15 UNKNOWN）+ 83 道 gap/最长题（6,192 窗口：5,235 INFEASIBLE + 957 UNKNOWN），0 胜。
- 双校验：`frontier.py submissions/submitted-124199/candidate.csv --patch data/camp-gc-gap-wb2319/patch.csv --out data/verify-wb2319` → 2W/0L merged=124197 saved=2 changed=2 sha `8f2d78857596f5efeda35966731cc1c4457d30757a5797195d0478c7b19dd49b`；`verify.py` valid=true rows=1000 total=124197 n_failures=0。
- 备份：`submissions/local-verified-124197/candidate.csv`；回滚点：`submissions/submitted-124199/candidate.csv`（ref 60116925/60116938）。未提交 Kaggle。
- 当前状态：本地验证最佳 **124,197**；Kaggle 已确认最佳 124,199；下一目标 124,196。
- 本会话附加零收益实验（23:24–次日 00:00）：公开前沿 `data/pull_wb2325/2335/2342/2353/2358`（15:03–15:53 UTC 新 kernel/dataset）及 14:23 版 program-pool（23,721 条程序）对 124,199 逐题回放均 0 胜；新增公开等长异构变体池 `data/wb_pubvariants.jsonl`（106 道 hint 题、414 条等长异构程序）；以变体为起点的 triwalk 两批均 0 缩短：`data/camp-tri-var-gap2-wb01`（39 道 gap≥2 题 × tw.exe 150s ×2 配置，seed 232501，parallel 10，39 runs 0 错 0 非法 0 变短，601.0s）、`data/camp-tri-var-gap1-wb01`（67 道 gap=1 题 × 110s，seed 232601，parallel 10，67 runs 0 错 0 非法 0 变短，771.4s）。本会话另存同候选备份 `submissions/local-124197/candidate.csv`（sha `8f2d7885...`）。

## R22 详情（2026-12-20 00:19–00:37，本地验证 124,194，未提交）

- 口径：宝砸 2026-12-19 22:07 / 23:40「只本地跑、不提交 Kaggle」；成绩以本地双校验为证，无回执 ref；按 23:25 要求每轮结果（含零收益实验）写入 work 文档并 push。
- 起点：本地验证 124,197（`submissions/local-verified-124197/candidate.csv`，sha `8f2d7885...`）；Kaggle 已确认 124,199（ref 60116925/60116938 COMPLETE）。
- 同步：origin/main `264c3a7` 无新提交；工作区仅未跟踪 `cross_chain.py` 未动；issue #1 open（standing:true）、31 条评论无新外部派活（最新 7870155791 为本自动化 R21 回报）。
- 公开前沿（收益）：`data/pull_wb1622/`（16:03–16:20 UTC 新 5 kernel + 4 dataset；program-pool 15:54 更新下载 404 未扫）逐题回放 124,197 得 2 题省 3：`scored_0400` 210→208、`scored_0677` 211→210（ozertuu sota-portfolio / sefacicek46 hyperwalk 等 4 份同程序；公开整份 124,200）。patch `data/scan-wb1622/patch.csv` sha `133e8dd6...`。
- 双校验：`frontier.py submissions/local-verified-124197/candidate.csv --patch data/scan-wb1622/patch.csv --out data/round-wb1622` → 2W/0L merged=124194 saved=3 changed=2 sha `e54faa13d6f8794167d3f17e5a719fac274d9fd711fa9d137554217f853e339f`；二次 frontier 同哈希 0 变化；`verify.py` valid=true rows=1000 total=124194 n_failures=0。
- 备份：`submissions/local-verified-124194/candidate.csv`（同哈希）。未提交 Kaggle。
- 附加实验：① `data/radix_wb1625.py` PLAN-BIBI P0② 隐藏基数检测首版全扫 1000 题：严格阈值检出 3 题（scored_0149 B=156、scored_0901 B=183、scored_0892 B=32），其中基数缺失 2 题（0149/0901），清单 `data/radix_wb1625.json`，仅检测未改求解器、0 收益；② `data/camp-gc-gap2-wb1625`（32 道 gap≥2 题 × gc 240s × 24 线程 ×1 rep，seed 162501，base 124194，mode mix）：14 R + 18 V、0 非法、0 胜（515.0s）。
- 当前：本地验证最佳 **124,194**，Kaggle 已确认 124,199，下一目标 124,193。
- 回应 Bibi 派活 v2（7870583020）与 review-03：① gap 口径更正——对 124,194 与 `liuzewen123 lengths-124053` 比较，`hint<cur` 共 116 题、差值总和 **164**（gap1 84/ gap2 19 / gap3 12 / gap6 1；提示合计 124,030），R21 所说「75」系误写；② NAF/w-NAF 理论试点 `data/naf_pilot_wb1650.py`：最长 50 题（现总长 12,275）w2–w5 估算合计 119,972 / 112,461 / 107,737 / 104,264，0/50 题短于现程序，纯 NAF 构造不可行（仅记 0 收益，未写完整构造器）；③ MCM CP-SAT / e-graph / STOKE 排后续轮次。
- 目标修订（宝砸 2026-12-20 00:44 指示）：下一目标由 124,193 改记为 **124,094**（在本地验证最佳 124,194 基础上再降 100 条）。随后 16:45 UTC 复查公开前沿（`data/pull_wb1645/`：6 个 16:21–16:39 新 kernel + 3 个更新 dataset）对 124,194 逐题回放 0 胜（公开整份 124,200），本地最佳保持 124,194。

## R23 详情（2026-12-20 01:00–01:12，零收益本地实验轮，未提交）

- 起点：本地验证 124,194（sha `e54faa13...`，未提交）；目标 124,094；origin/main `c193097`（无新提交）；issue #1 新派活 v3 7870828652（GA+repair / SA 长跑 / IDA* / MCTS 试点，只本地跑回报 Bibi）。
- 公开前沿 0 胜：`data/pull_wb1700/`（16:45–16:59 UTC 新输出，fhjzwh/cosmorin/omralinovtllama/jinusun/leoprovorov/azrial/quantilimitedcrystal + ghazaros kg-state 16:58 等）与 `data/pull_wb1710/`（17:02–17:03：boruikang live-intel、jakiduy sota-portfolio-merge-lb-124-795 + dataset）对 124,194 逐题回放均 0 胜（公开整份 124,200）。
- STOKE 式窗口 MCMC 试点（0 收益）：`data/stoke_pilot_wb1700.py` 30 道最长题 ×8 进程 ×30s（wall 121.1s），3,815,439 次迭代、0 等长合法接受、0 缩短；随机构造不保语义，现最佳程序下几乎全非法/掉目标，需配 e-graph 等式保持变换。
- gc 慢冷（0 收益）：`data/camp-gc-gap1-wb1700`（24 道 gap=1 题，种子1700抽样 × gc 240s ×24 线程 ×1 rep，seed 170001，base 124,194，mode mix）：13 R + 11 V、0 非法、0 胜（275.2s）。
- 当前：本地验证最佳 **124,194**（未提交，无 ref），Kaggle 已确认 124,199，下一目标 **124,094**。


## R24（2026-12-20 01:19–01:35，本地验证 124,193，未提交）

- 起点/目标：本地验证 124,194（sha `e54faa13...`，未提交）；目标 124,094；origin/main `acbd5e0` 无新提交；issue #1 open standing、无新外部派活。
- 公开前沿 0 胜：`data/pull_wb1730/`（17:10–17:19 UTC 新输出）对 124,194 逐题回放 0 胜（公开整份 124,200）。
- 新目标发现：`data/watch/hints_all.csv`（pawekonrad/yashashmathur01 提示表）有 106 道 hint<cur 题、差值合计 171；取前 30 差值题（`data/ids_wb1730_pk.txt`）跑 gc。
- 本地 gc `data/camp-gc-pk-wb1730`（30 题 ×300s ×30 线程 ×1 rep，seed 173001，base 124,194，mode base）：21 R + 9 V、0 非法，1 胜 `scored_0826` 186→185（329.8s）。
- 双校验：`frontier.py submissions/local-verified-124194/candidate.csv --patch data/camp-gc-pk-wb1730/patch.csv --out data/round-wb1730` → 1W/0L merged=124193 changed=1 sha256 `0673c2c65b9fff41941bfdee62a9ef3848bc0801f810fe50cdd4de736f3d0c67`；`verify.py` valid=true rows=1000 total=124193 n_failures=0。
- 备份：`submissions/local-verified-124193/candidate.csv`（同 sha）；未提交 Kaggle（无 ref）。回滚：`submissions/local-verified-124194/candidate.csv`。
- 附加实验 0 收益：① 单指令删除窥孔 `data/peephole_wb1730.py` 124,194 次测试 0 胜；② 重复值复制传播改名 `data/dupreg_wb1730.py` 0 候选；③ 尾部窗口重合成束搜索 `data/tailbeam_wb1730.py`（2–8 条尾窗口、beam64、深度≤4，3031 窗口）0 胜（87.9s）。
- 当前：本地验证最佳 **124,193**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。

## R25（2026-12-20 02:19–02:40，本地验证 124,192，未提交；响应 Bibi 紧急派活 7872304255 / v4 7872328197）

- 起点/目标：本地验证 124,193（sha `0673c2c6...`，未提交）；目标 124,094；origin/main 快进到 `598b0d8`（PLAN-BIBI v4）；工作区仅未跟踪 `cross_chain.py` 未动；issue #1 新派活 7872304255（紧急：前沿扫描、隐藏基数 20 题强制 hub、MCM-CP/e-graph/GA/MCTS 并行试点、gc/triwalk 长预算）与 7872328197（v4：神经引导合成 / LLL 整数关系 / 库学习）。
- 公开前沿扫描（收益）：`data/pull_wb0240/`（17:24–18:21 UTC 新 22 kernel + 8 dataset，全部 OK）33 份合法 CSV 逐题回放 124,193 → 唯一收益 `scored_0658` 158→157（ghazaros kg-state best.csv 等 20 份同程序）。
- 双校验：`frontier.py submissions/local-verified-124193/candidate.csv --patch data/scan-wb0240/patch.csv --out data/round-wb0240` → 1W/0L merged=124192 saved=1 sha256 `557db49bcd2a6bf31a85b1641f95e437b3720e18300a95f95236793b43daafd5`；`verify.py` valid=true rows=1000 total=124192 n_failures=0。备份 `submissions/local-verified-124192/candidate.csv`；未提交 Kaggle（无 ref）。
- 隐藏基数强制 hub 试点（P0②，0 收益）：`data/radix_scan_wb0220.py` 放宽阈值检出 25 题、17 题基数缺失（`data/radix_scan_wb0220.json`）；`data/radix_hub_pilot_wb0220.py` 对 17 题 CP-SAT 强制 `y[B]=1`（60s×17 并行，加 1..16 倍 B 候选）→ 17/17 FEASIBLE 但 obj 均 ≥ 现行长度，0 变短（`data/radix_hub_wb0220/summary.json`）。
- 附加 gc（0 收益）：`data/camp-gc-radix-wb0220`（17 题 ×150s ×17 线程 ×1 rep，seed 202001，base 124,193，mode mix）：17 R/0 V、0 非法、0 胜（150.4s）。
- 当前：本地验证最佳 **124,192**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**；MCM-CP/e-graph/GA/MCTS 及 v4 三条线续跑。


## R26（2026-12-20 03:19–03:40，本地验证 124,191，未提交）

- 起点/目标：本地验证 124,192（sha `557db49b...`，未提交）；目标 124,094；origin/main `0518bb4` 无新提交；issue #1 open standing、无新外部派活。
- 公开前沿（收益）：`data/pull_wb0319/`（18:21–19:16 UTC 新 9 kernel + 7 dataset，全部 OK；公开整份到 124,198）22 份合法 CSV 对 124,192 逐题回放 → 唯一收益 `scored_0934` 132→131（goodpjw2008 dag-lns our_programs.csv 等 6 份同程序）。
- 双校验：`frontier.py submissions/local-verified-124192/candidate.csv --patch data/scan-wb0319/patch.csv --out data/round-wb0319` → 1W/0L merged=124191 saved=1 changed=1 sha256 `c97fb46dc9c2a9e597238cb4362eab1ad57c351639f5623bbb0c22d1be5a250b`；`verify.py` valid=true rows=1000 total=124191 n_failures=0。
- 备份：`submissions/local-verified-124191/candidate.csv`（同 sha）；未提交 Kaggle（无 ref）。回滚：`submissions/local-verified-124192/candidate.csv`。
- 提示表更新：105 道 hint<cur 题、差值合计 169；定向 gc `data/camp-gc-hint2-wb0319`（top24 题 ×240s ×24 线程 ×1 rep，seed 319001，base 124,191，mode mix）：18 R + 6 V、0 非法、0 胜（273.6s）。
- 当前：本地验证最佳 **124,191**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。


## R27（2026-12-20 04:18–04:36，本地验证 124,187，未提交）

- 起点/目标：本地验证 124,191（sha `c97fb46d...`，未提交）；目标 124,094；origin/main `8cb9b11` 无新提交；issue #1 open standing、无新外部派活。
- 公开前沿（收益）：`data/pull_wb2020/`（19:16–20:20 UTC 新 23 kernel + 10 dataset，除 program-pool 404 外全部 OK；公开整份到 124,195/124,196）38 份合法 CSV 对 124,191 逐题回放 → 3 题更短省 3：`scored_0034` 157→156、`scored_0202` 108→107、`scored_0934` 131→130（goodpjw2008 dag-lns 等 16 份同程序）；patch sha `a16b8bff...`；frontier 3W/0L merged=124188 sha `6fcf9504...`；verify valid=true rows=1000 total=124188 n_failures=0。备份 `submissions/local-verified-124188/`。
- 本地 gc `data/camp-gc-hint-wb2020`（top28 hint 差值题 ×240s ×24 线程 ×1 rep，seed 2020001，base 124,188，mode mix）：21 R + 7 V、0 非法，1 胜 `scored_0671` 168→167（506.4s）。
- 双校验（最终）：`frontier.py submissions/local-verified-124188/candidate.csv --patch data/camp-gc-hint-wb2020/patch.csv --out data/round-wb2020b` → 1W/0L merged=124187 saved=1 changed=1 sha256 `ca56a7c73a69eb5554753b09126440144c1edfe0e476e0ac8bb2ac362494ae17`；二次 frontier 同哈希；`verify.py` valid=true rows=1000 total=124187 n_failures=0。
- 备份：`submissions/local-verified-124187/candidate.csv`（同 sha）；未提交 Kaggle（无 ref）。回滚：`submissions/local-verified-124188/candidate.csv`、`submissions/local-verified-124191/candidate.csv`。
- 当前：本地验证最佳 **124,187**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。


## R28（2026-12-20 05:19–05:45，本地验证 124,186，未提交）

- 起点/目标：本地验证 124,187（sha `ca56a7c7...`，未提交）；目标 124,094；origin/main `8d769d4` 无新提交，仅未跟踪 `cross_chain.py` 未动；issue #1 open standing、41 条评论无新外部派活。
- 公开前沿（收益）：`data/pull_wb2120/`（19:20–21:19 UTC 新 16 kernel + 6 dataset，22 个目标全部 OK；公开整份 merge 档位 124,194）27 份合法 CSV 对 124,187 逐题回放 → 唯一收益 `scored_0694` 139→138（goodpjw2008 dag-lns `our_programs.csv` 及另 17 份整份候选同程序）；patch sha `db90b0e0...`。
- 双校验：`frontier.py submissions/local-verified-124187/candidate.csv --patch data/scan-wb2120/patch.csv --out data/merge-wb2120` → 1W/0L merged=124186 saved=1 changed=1 sha256 `857269c152ffdcf54c698ccefae8c0ed5f798c1845bac9f3ef046bdfd7ad5a6a`；`verify.py` valid=true rows=1000 total=124186 n_failures=0。备份 `submissions/local-verified-124186/candidate.csv`；未提交 Kaggle（无 ref）。回滚：`submissions/local-verified-124187/candidate.csv`。
- 提示表更新：105 道 hint<cur 题、差值合计 168；定向 gc `data/camp-gc-hint-wb2120`（top28 题 ×240s ×28 线程 ×1 rep，seed 520001，base 124,186，mode mix）：21 R + 7 V、0 非法、0 胜（274.7s）。
- 21:38 UTC 复查列表无更新输出。
- 当前：本地验证最佳 **124,186**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。


## R29（2026-12-20 07:18–07:45，本地验证 124,185，未提交）

- 起点/目标：本地验证 124,186（sha `857269c1...`，未提交）；目标 124,094；origin/main `8940bd9` 无新提交，仅未跟踪 `cross_chain.py` 未动；issue #1 open standing、43 条评论无新外部派活。
- 公开前沿第一段 `data/pull_wb0718/`（21:19–23:17 UTC 新 7 kernel + 6 dataset，全部 OK）12 份合法 CSV 对 124,186 0 胜；program-pool `pool.json` 23,721 条程序 0 胜 0 非法。
- 公开前沿第二段 `data/pull_wb0738/`（23:20–23:35 UTC 新 5 kernel + 4 dataset，dag-lns 404，其余 8 目标 OK）11 份合法 CSV 对 124,186 → 唯一收益 `scored_0549` 100→99（ozertuu sota-portfolio `best_programs.csv` 等 7 份同程序）；patch sha `b77661c5...`。
- 双校验：`frontier.py submissions/local-verified-124186/candidate.csv --patch data/scan-wb0738/patch.csv --out data/merge-wb0738` → 1W/0L merged=124185 saved=1 changed=1 sha256 `55f34f98da218f0e7e49cf5d84d3cb5301456e09af7e703e77017931dfef2338`；二次 merge 同哈希；`verify.py` valid=true rows=1000 total=124185 n_failures=0。备份 `submissions/local-verified-124185/candidate.csv`；未提交 Kaggle（无 ref）。回滚：`submissions/local-verified-124186/candidate.csv`。
- 附加本地 gc `data/camp-gc-hint-wb0718`（top30 提示差值题 ×300s ×28 线程 ×1 rep，seed 718001，base 124,186，mode mix）：22 R + 8 V、0 非法、0 胜（600.6s）。
- 当前：本地验证最佳 **124,185**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。


## R30（2026-12-20 08:23–08:47，零收益轮，本地最佳保持 124,185，未提交）

- 起点/目标：本地验证 124,185（sha `55f34f98...`，未提交）；目标 124,094；origin/main `7929083` 无新提交，仅未跟踪 `cross_chain.py` 未动；issue #1 open standing、43 条评论无新外部派活。
- 公开前沿 `data/pull_wb0825/`（00:23–00:30 UTC 新 14 kernel + 5 dataset，19 目标全部 OK）逐题回放 124,185 全部 0 胜；program-pool `pool.json` 23,721 条 0 胜 0 非法；`data/pull_wb0835_ishan/`（ishankarnick 00:31 更新）submission.csv 0 胜；00:40 UTC 复查无更新输出。
- 本地 gc `data/camp-gc-hint-wb0825`（提示差值 top28 题 ×300s ×28 线程 ×1 rep，seed 825001，base 124,185，mode mix）：23 R + 5 V、0 非法、0 胜（335.9s）。
- 本地 gc `data/camp-gc-hint2-wb0825`（余下 gap=1 提示题按长度 top28 ×300s ×28 线程 ×1 rep，seed 825151，base 124,185，mode mix）：21 R + 7 V、0 非法、0 胜（334.2s）。
- 新试点 `data/peephole2_wb0825.py`（2→1 相邻指令穷举折叠）全 1000 题 14.7s 0 胜；`data/peephole3_wb0825.py`（3→2 相邻三指令穷举超优化 + 封闭式中间值枚举）全 1000 题 459.2s 0 胜。
- 零收益：未产生新候选、未提交（无 ref）、未改验证产物；按宝砸 23:25 口径已写 work 文档并 push / 回帖简报供 Muse 监督。
- 当前：本地验证最佳 **124,185**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。


## R31（2026-12-20 09:34–09:55，本地验证 124,182，未提交）

- 起点/目标：本地验证 124,185（sha `55f34f98...`，未提交）；目标 124,094；origin/main `a4e5e6d` 无新提交，仅未跟踪 `cross_chain.py` 未动；issue #1 open standing、44 条评论无新外部派活（最新 `7877680196` 为自身 R30 简报）。
- 公开前沿第一段 `data/pull_wb0935/`（01:03–01:35 UTC，14 kernel + 8 dataset，除 georgymamarin 404 外全部 OK）：26 份合法 CSV 对 124,185 → 2 胜省 2：`scored_0085` 85→84、`scored_0206` 139→138（ghazaros kg-state best.csv 等多份同程序）；frontier 2W/0L merged=124183 sha `3bf4b0dd...`；二次 frontier 同哈希；verify.py valid=true 1000 行 total=124183 0 失败。备份 `submissions/local-verified-124183/`。
- 公开前沿第二段 `data/pull_wb0945/`（01:38–01:43 UTC，3 kernel + ishankarnick frontier-programs / goodpjw2008 dag-lns-programs 更新）：8 份合法 CSV 对 124,183 → 1 胜省 1：`scored_0739` 135→134（goodpjw2008 gap-guided-gpu-rebuild-lb-124-190 submission.csv 与 dag-lns 01:43 our_programs.csv 同程序）；frontier 1W/0L merged=124182 sha `b3133023...`；二次 frontier 同哈希；verify.py valid=true 1000 行 total=124182 0 失败。备份 `submissions/local-verified-124182/`。
- 01:43 UTC 复查：kernel 最新仍 01:40（cosmorin），dataset 仅 dag-lns 01:43 更新（已并扫），无更多新输出。
- 未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124185/candidate.csv`、`submissions/local-verified-124183/candidate.csv`。
- 当前：本地验证最佳 **124,182**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。


## R32（2026-12-20 10:28–10:52，本地验证 124,179，未提交）

- 起点/目标：本地验证 124,182（sha `b3133023...`，未提交）；目标 124,094；origin/main `6029f81` 无新提交，仅未跟踪 `cross_chain.py` 未动；issue #1 open standing、45 条评论无新外部派活（最新 `7878467598` 为自身 R31 回报）。
- 公开前沿 `data/pull_wb1030/`（01:43–02:29 UTC 新 35 kernel + 7 dataset，42 目标全部 OK；公开整份标注档位 124,188/124,189/124,190）：30 份合法 CSV 对 124,182 → 3 胜省 3：`scored_0229` 132→131（goodpjw2008 dag-lns our_programs.csv 等）、`scored_0290` 131→130（ozertuu sota-portfolio best_programs.csv）、`scored_0673` 152→151（goodpjw2008 gap-guided-gpu-rebuild-lb-124-188 submission.csv）；patch sha `729ecf2a...`；frontier 3W/0L merged=124179 sha `1160961f...`；二次 frontier 同哈希；verify.py valid=true 1000 行 total=124179 0 失败。备份 `submissions/local-verified-124179/`。
- program-pool `pool.json` 23,721 条程序对 124,182 0 胜 0 非法。
- 本地 gc 慢冷 `data/camp-gc-hint-wb1030`（提示差值 top28 题 ×300s ×28 线程 ×1 rep，seed 1030001，base 124,179，mode mix）：28 jobs/22 R + 6 V、0 非法、0 胜（335.8s）；提示表对 124,179 仍 105 道 hint<cur、差值和 159。
- 未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124182/candidate.csv`。
- 当前：本地验证最佳 **124,179**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。


## R33（2026-12-20 11:19–11:45，本地验证 124,177，未提交）

- 起点/目标：本地验证 124,179（sha `1160961f...`，未提交）；目标 124,094；origin/main 快进 `b3c2679`→`627b25d`（PLAN-BIBI v5+daily、逐题算法组合 portfolio），未跟踪 `cross_chain.py` 未动；issue #1 open standing、49 评论，新派活 7879449746 / 7879494981 / 7879542755。
- 公开前沿 `data/pull_wb1120/`（02:29–03:21 UTC 新 25 kernel + 6 dataset，31/31 OK；公开整份档位 124,185/124,186）：33 份合法 CSV 对 124,179 → 2 胜省 2：`scored_0287` 173→172、`scored_0341` 112→111（goodpjw2008 dag-lns our_programs.csv 等）；patch sha `6b82f976...`；frontier 2W/0L merged=124177 sha `f6acbe44...`；二次 frontier 同哈希；verify.py valid=true 1000 行 total=124177 0 失败。备份 `submissions/local-verified-124177/`。
- 寄存器墙图谱：1000 题峰值活跃值最大 48；231 题顶满 48（register-bound），324 题 ≥44（`data/regwall_wb1125.json`）。
- 光滑/Pollard-Rho 审计：26,898 目标中 100/1000/10000-光滑 3.07%/11.30%/22.94%；素余项 16,847、合数余项 3,881（Pollard 预算 3000：找到因子 3,868、失败 13）；111 题 1000-光滑占比 ≥50%（`data/smooth_pollard_wb1128.json`）。
- GRASP 试点：30 道最长寄存器墙题 ×1.2s，991 次重启，0 题在 300 步内覆盖目标，0 胜（`data/grasp_pilot_wb1130.json`）。
- 路由表初版 `work/PER_PUZZLE_ROUTING.md`：gc/triwalk 658、寄存器墙窗口/打包 231、光滑/Pollard 111。
- 未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124179/candidate.csv`。当前本地验证最佳 **124,177**，Kaggle 已确认 124,199，下一目标 124,094。


## R34（2026-12-20 12:40–13:05，零收益轮，本地验证保持 124,177，未提交）

- 起点/目标：本地验证 124,177（sha `f6acbe44...`，未提交）；目标 124,094；origin/main 快进 `b47fa66`→`db3a0d9`（`b47fa66` Codex 二审 R33 + cross_chain/PLAN 落地；`db3a0d9` review-04 一审 R27–R33）。issue #1 open standing、54 评论；新派活 `7879824421`（三档全扫协议）、`7879861416`/`7879936493`/`7880067335`（Codex 二审：寄存器统计修正、0870 新方法试点、首档覆盖/胜场回报）。
- 公开前沿 `data/pull_wb1248/`（03:21–04:45 UTC，22 kernel + 6 dataset 拉取；`data/pull_wb1248/unz/` 解包）：23 份 kernel CSV + 11 份 dataset CSV 对 124,177 逐题回放 **0 胜**；program pool JSON 无新程序。
- 三档全扫首档（`data/fullscan_tier1_wb1218.py`，父版 124,177，预算 3s/题/算法，1000 题 × 8 算法，全部真实运行，`data/tier1-wb1218/`）：
  - `gc` 1000 题：301 等长 + 632 更长 + 67 值集（批耗时 267.3s，30 线程）；0 胜。
  - `triwalk` 1000 题（30 线程，~105s）：914 等长 + 86 超时（3s 内无输出）；0 胜。
  - `grasp` 1000 题：5 等长 + 4 更长 + 991 无解；0 胜。
  - `cpsat_cg` 1000 题（16 进程，~150s）：1000 等长；0 胜。
  - `radix_hub`：17 道隐藏基数缺失题强制 hub，17 等长或更长、983 不适用；0 胜。
  - `rewrite` 1000 题 1000 等长；`splice` 1000 题 1000 等长；`peephole2` 1000 题 1000 等长；均 0 胜。
  - 汇总 `data/tier1-wb1218/summary.json`：虚拟最佳总量 **124,177**（= 父版，joint_saved=0）；各算法独赢/并列胜场均 0。逐题表 `work/TIER1_RECORDS.md`（1000 行 × 8 算法状态/长度）。
- 寄存器墙统计修正（Codex 二审 `7879936493`）：`data/regwall_wb1125.py` 在删目的节点前计入峰值，`frontier.peak_live` 全量交叉核对不一致数 **0**；修正后 **233 题 peak_live=48**、**327 题 ≥44**（原误报 231/324，漏 119 题各 1）。`work/PER_PUZZLE_ROUTING.md` 已按修正数据重生成（寄存器墙 233、光滑数 111、gc/triwalk 656）。
- 0870 新方法试点（Codex `7880067335`，负结果）：`data/pilot_0870_wb1218.py` + `pilot_0870_ext_wb1218.py`：父版 187 步，锚点 `467406345672` 依赖 5 目标、独占 13 节点，保留值 S0 178 个；从 S0 一步正推得到 38,411 个候选 hub；其中仅 8 个能在 1–2 步内触达任一受影响目标，单 hub 最多覆盖 **2/5** 目标；单 hub 上界评估 0 个达到 <13 新节点（`data/pilot_0870_wb1218.json`、`data/pilot_0870_ext_wb1218.json`）。结论：单 hub 替换锚点链无法在 12 步内命中；下一步需允许 2 个以上共享 hub 联合覆盖，或换 0373/0251/0527/0729/0992 中边界更宽的题。
- Bibi 四条候选线小目标试点（`data/newlines_pilot_wb1218.py` → `data/newlines_pilot_wb1218.json`，均无严格变短）：① Re-Pair 文法压缩 1000 题 14,666 条规则，但 Santa ISA 无宏指令，节省上界 62,431 仅为理论值不可兑现；② Knuth 最轻推导/超图 Dijkstra 选 20 道小目标题，16 题计算成功（4 题 max_target>2000 跳过），每目标树成本不含共享，仅上界，0 胜；③ 整数复杂度 DP（限制 `{+,*}`）50 题仅 16 题可算，算子集残缺仅作上界，0 胜；④ 最优加法链 l(n) Schönhage 下界 50 题中位亏空 183 步（忽略共享与起始值），界太松，0 胜。
- 其它修复：`phase_summarize` 列表推导变量名 bug 修复；triwalk 空输出改记 `timeout`（原误记 error）。
- 未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124177/candidate.csv`。文档 commit 见本轮推送；issue #1 回帖回报首档覆盖/胜场/虚拟最佳与方法试点负结果。
- 当前：本地验证最佳 **124,177**（未提交），Kaggle 已确认 124,199，下一目标 **124,094**。

## R35（2026-12-20 12:50–13:05，零收益轮，本地验证保持 124,177，未提交）

- 起点/目标：本地验证 124,177（sha `f6acbe44...`，未提交）；目标 124,094；origin/main 仍 `3802c37`、工作区干净；issue #1 open standing、55 评论、无新外部派活（最新 `7880723183` 为本自动化 R34 回报）。
- 公开前沿 3 批全 0 胜：`data/pull_wb1250/`（4 kernel OK + 1 permission FAIL；3 dataset OK，7 份 CSV + `pool.json` 23,721 程序 + tuncaymamedov lengths（0 题 hint<cur，12 题其记录反而比本地长 1））；`data/pull_wb1250b/`（cosmorin 2 kernel）；`data/pull_wb1250c/`（ishankarnick frontier-programs 04:58:45 更新 + jakiduy sota-portfolio-merge-lb-124-795）。
- 三档二档 triwalk（`data/tier2_tri_wb1250.py`，`data/tier2-wb1250/records_triwalk.jsonl`）：首档 3s 超时的 86 题 ×45s、seed 125000+题号、30 线程、wall 136s → 37 等长 / 49 仍超时，0 胜 0 非法。
- gc 慢冷 `data/next-015-wb1250`：hints_all 对 124,177 有 104 题 hint<cur（和 166），取 top24 差值题 ×300s ×24 线程 seed 125001（previous=engines/7，donor=v221）→ 24 jobs / 20 replayed / 0W-17L / 0 非法，merged=124177 saved=0（319s）。
- 未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124177/candidate.csv`。当前本地验证最佳 **124,177**，Kaggle 已确认 124,199，下一目标 124,094。


## R36（2026-12-20 13:18–13:52，本地验证 124,176，未提交；前沿 1 胜 + Atakan 全量试点 0 胜）

- 起点/目标：本地验证 124,177（sha `f6acbe44...`，未提交）；目标 124,094；origin/main 仍 `af2e720`、工作区干净；issue #1 open standing、56 评论、无新外部派活（最新 `7880877404` 为本自动化 R35 回报）。
- 公开前沿 `data/pull_wb1318/`（05:00–05:20 UTC 新 6 kernel + 5 dataset 全部 OK，16 份合法 CSV）→ 唯一收益 **`scored_0829` 158→157**（goodpjw2008 dag-lns `our_programs.csv` 等 9 份同程序），patch sha `5732a345...`；frontier 1W/0L merged=124176 sha `5a7918e3...`；二次 frontier 同哈希 + verify.py valid=true 1000 行 total=124176 0 失败。追加 `data/pull_wb1332/`（3 个新 kernel，2 份 CSV）仅重复同一程序，0 新胜。
- Atakan 优化器试点（Apache-2.0，goodpjw2008 数据集 `atakan_optimizers/`，RedPanda MinGW g++ 11.4 编译 17 个到 `data/atakan_bin/`，驱动 `data/atakan_run_wb1318.py`）：elf_multiplier_frontier（`8 4200 9 10 9 {salt} 1500`，16×4，82.7s）1000 等长 0 胜；elf_interface_closure（`90 26 7 {salt} 4150`，16×2，97.5s）1000 等长 0 胜；均 0 非法。
- 备份 `submissions/local-verified-124176/candidate.csv`（sha `5a7918e3...`）；未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124177/candidate.csv`。当前本地验证最佳 **124,176**，Kaggle 已确认 124,199，下一目标 124,094。


## R37（2026-12-20 14:20–15:00，零收益轮；本地验证保持 124,176，未提交；Bibi GCF/LLL 真实 1000 题实测 + 路由/首档表刷新）

- 起点/目标：本地验证 124,176（sha `5a7918e3...`，未提交）；目标 124,094；origin/main 快进到 `7cfbc99`（Bibi 新增 GCF/LLL 构造器）；issue #1 open standing，新派活 `7881370863`/`7881382654`/`7881569745`。
- 公开前沿 `data/pull_wb0638/`（06:00–06:38 UTC，23 kernel + 5 dataset 全 OK）：25 份合法 CSV + `pool.json` 23,721 程序对 124,176 均 0 胜。
- GCF 配对构造真实 1000 题：全 1000 题编译并 replay 合法，总长 473,920 vs 124,176（均 473.9 vs 124.2），0 胜 / 7 等长 / 993 更长（`data/bibi-wb0638/gcf_records.json`）。
- LLL 关系检测：988/1000 题命中（98.8%）、168,852 条 |c|max≤64 关系；构造 988 题中 945 题编译+回放合法（43 题寄存器压力 >48 未编译，0 超 4096），902 题用 17,959 条关系，0 胜 / 2 等长（0061、0676）/ 其余更长，平均 891.2 vs 125.6（`data/bibi-wb0638/lll_detect.json`、`lll_build.json`）。
- 表刷新（基于 124,176 重算 peak_live）：`scored_0829` 157 步 peak_live 41→48 → **234 题 peak=48 / 328 题 ≥44**（原 233/327 不再成立）；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`data/regwall_wb0638.json` 已更新。
- 当前最佳复核 frontier cv=124176 sha `5a7918e3...` + verify.py valid=true 1000 行 0 失败；无新候选、未提交 Kaggle（无 ref）。


## R38（2026-12-20 15:19–15:40，本地验证 124,174，未提交；公开前沿 −2 + triwalk 二档加预算 0 胜 + Atakan 8 个全量 0 胜）

- 起点/目标：本地验证 124,176（sha `5a7918e3...`，未提交）；目标 124,094；origin/main 仍 `c3f1191`、工作区干净；issue #1 open standing、61 评论、无新外部派活（最新 `7882130973` 为本自动化 R37 回报）。
- 公开前沿 `data/pull_wb1520/`（06:38–07:18 UTC，14 kernel + 8 dataset 全 OK）：29 份合法 CSV 逐题回放 124,176，唯一收益 **`scored_0012` 168→166（−2）**（goodpjw2008 dag-lns `our_programs.csv` 等 14 份同程序）；patch sha `cae9d8cf...`；`frontier.py` → 1W/0L merged=124174 saved=2 changed=1 sha `4d3f9280...`；二次 frontier 同哈希；`verify.py` valid=true 1000 行 total=124174 0 失败；`pool.json` 23,721 程序 0 胜。
- triwalk 二档加预算 `data/tier2_tri_wb1520.py`（上轮 45s 超时 49 题 ×120s ×25 线程，seed 152000+题号）：8 等长 / 41 仍超时，0 胜 0 非法（4m02s）。
- Atakan 余下 8 个 ms 型优化器全 1000 题（base 124,174，400ms/job，12 jobs × batch 4）：block_rebuild / interface_relay / joint_interfaces / outside_alias / cumulative_sets / product_distance / reverse_bridges / tail_rollout 全部 1000 等长 0 胜 0 非法（`data/atakan-wb1520/`）。
- 备份 `submissions/local-verified-124174/candidate.csv`；按口径未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124176/candidate.csv`。当前本地验证最佳 **124,174**，Kaggle 已确认 124,199，下一目标 124,094。


## R39（2026-12-20 16:18–16:40，本地验证 124,172，未提交；公开前沿 −2 + gc 提示差题慢冷 0 胜）

- 起点/目标：本地验证 124,174（sha `4d3f9280...`，未提交）；目标 124,094；origin/main 仍 `c6574c1`、工作区干净；issue #1 open standing、62 评论、无新外部派活（最新 `7882706554` 为本自动化 R38 回报）。
- 公开前沿 `data/pull_wb1618/`（07:23–08:17 UTC，18 kernel + 9 dataset，27/27 OK）：逐题回放 124,174 得 2 题更短省 2 —— **`scored_0291` 150→149**、**`scored_0544` 161→160**（georgymamarin two-program-lineages `best_programs.csv` 等 10+ 份同程序，goodpjw2008 dag-lns、ozertuu sota-portfolio、sefacicek46 hyperwalk 等）；patch sha `b77751db...`；`frontier.py` → 2W/0L merged=124172 saved=2 changed=2 sha `55b6ecc6...`；二次 frontier 同哈希；`verify.py` valid=true 1000 行 total=124172 0 失败；`pool.json` 23,721 程序 0 胜。
- 本地 gc 慢冷 `data/camp-gc-hint-wb1618`（hints_all 对 124,172：103 题 hint<cur 和 164；差值前 28 题 ×300s ×1rep ×28 线程 seed 161801 mode mix）：28 jobs → 22R+6V、0 非法、0 胜（335.4s）。
- 备份 `submissions/local-verified-124172/candidate.csv`；按口径未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124174/candidate.csv`。当前本地验证最佳 **124,172**，Kaggle 已确认 124,199，下一目标 124,094。


## R40（2026-12-20 17:18–17:55，本地验证 124,170，未提交；公开前沿 −2 + 三表刷新至 124,170 + gc 慢冷 0 胜）

- 起点/目标：本地验证 124,172（sha `55b6ecc6...`，未提交）；目标 124,094；origin/main 快进至 `dbffc58`（Bibi review-05），工作区仅未跟踪 `cross_chain.py` 未动；issue #1 open standing、63 评论，最新 `7883395717` 为本自动化 R39 回报；review-05 定向任务（刷新三表并回报墙数）已完成。
- 公开前沿 `data/pull_wb0919/`（08:17 UTC 后更新，46 kernel + 8 dataset；5 数据集另由 `pull_wb0919b/` 重拉 7 个 OK，共扫描 19+18 份合法 CSV）：逐题回放 124,172 得唯一收益 **`scored_0038` 136→134（−2）**（ishankarnick frontier-programs `submission.csv` 等 19 份同程序，katsudonchan `124-171` 日志同结论）；patch sha `252cf634...`；`frontier.py` → 1W/0L merged=124170 saved=2 changed=1 sha `8fcd8ac5...`；二次 frontier 同哈希；`verify.py` valid=true 1000 行 total=124170 0 失败；`pool.json` 23,721 程序 0 胜；长度表 0 题 hint<cur。
- 三表刷新（基于 124,170）：全量重算 peak_live → **236 题 peak=48 / 329 题 ≥44**（124,176 时 234/328；0012 peak 47→48、0544 36→48 进墙，0038 46→44、0291 40→39 不改变墙数）；路由 236/111/653；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 已刷新（快照 `data/regwall_wb0919.json`）。
- 本地 gc 慢冷 `data/camp-gc-g1-wb0919`（hints_all 对 124,170：103 题 hint<cur 和 164；gap=1 题中按长度取 28 题 ×240s ×1rep ×28 线程 seed 91901 mode mix）：28 jobs → 26R+2V、1 TIE / 25 LONGER、0 非法、0 胜（284.5s）。
- 备份 `submissions/local-verified-124170/candidate.csv`；按口径未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124172/candidate.csv`。当前本地验证最佳 **124,170**，Kaggle 已确认 124,199，下一目标 124,094。



## R41（2026-12-20 18:19–18:50，本地验证 124,168，未提交；公开前沿 −2 + gc 慢冷 0 胜）

- 起点/目标：本地验证 124,170（sha `8fcd8ac5...`，未提交）；目标 124,094；origin/main 仍 `83409d9`，工作区仅未跟踪 `branch_join.py`、`focus_search.py` 未动；issue #1 open standing、65 评论，最新 `7884406080` 为 Codex 0870 进展（无新 WorkBuddy 派活）。
- 公开前沿 `data/pull_wb1819/`（09:20–10:20 UTC，18 kernel + 4 dataset，22/22 OK）：10 份合法 CSV 对 124,170 得 0 胜；cut-regrow `variants.txt` 为 builder 内部增量快照（非完整程序），未采用。
- 公开前沿 `data/pull_wb1835/`（10:26–10:33 UTC 数据集刷新，4/4 OK，dag-lns 404）：7 份合法 CSV 得唯一收益 **`scored_0154` 143→141（−2）**（ishankarnick frontier-programs `submission.csv`、ozertuu sota-portfolio `best_programs.csv`、sefacicek46 hyperwalk `best_programs.csv` 同程序）；patch sha `6faea267...`；`frontier.py` → 1W/0L merged=124168 saved=2 changed=1 sha `26565620...`；二次 frontier 同哈希；`verify.py` valid=true 1000 行 total=124168 0 失败；`scored_0154` bound 30 / gap 111 / peak_live 40。
- 本地 gc 慢冷 `data/camp-gc-hint-wb1825`（hints_all 对 124,170：103 题 hint<cur 和 164；差值前 28 题 ×300s ×1rep ×24 线程 seed 182501 mode mix）：28 jobs → 22R+6V、6 TIE / 16 LONGER、0 非法、0 胜（600.5s）。
- 备份 `submissions/local-verified-124168/candidate.csv`；按口径未提交 Kaggle（无 ref）；回滚点 `submissions/local-verified-124170/candidate.csv`。当前本地验证最佳 **124,168**，Kaggle 已确认 124,199，下一目标 124,094。


## R42（2026-12-20 19:19–20:16，本地验证保持 124,168，未提交；公开前沿 0 胜 + 池外审计/试点 9 项 0 胜 + Bos-Coster 0 胜 + 首个 Kaggle GPU kernel 0 胜 / 0.67h 额度）

- 起点/目标：本地验证 124,168（sha `26565620...`，未提交）；目标 124,094；origin/main 快进 `7fa8edb`（Bibi bos_coster solver），工作区仅未跟踪 `branch_join.py`、`focus_search.py` 未动；issue #1 open standing、69 评论，新派活 `7885502843`（池外局部构造 9 项）、`7885515250`（Kaggle GPU，仅算力不提交）、`7885739369`（Bos-Coster 数学线）。
- 公开前沿 `data/pull_wb1119/`（10:33–11:07 UTC，17 kernel + 6 dataset 23/23 OK，29 份合法 CSV）+ `data/pull_wb1145/`（11:06–11:43 UTC，6 kernel + 3 dataset 全 OK，8 份合法 CSV，含 katsudonchan 124-168 lab）：对 124,168 均 **0 胜**；本地 gc `data/camp-gc-hint-wb1935`（top28 hint-gap ×300s ×1rep ×24 线程 seed 193501 mix）：22R+6V、5 TIE/17 LONGER、0 非法、**0 胜**（601s）。
- 审计 (1)(2)(3) 全 1000 题：死代码可删 0；重复造值 0 / 重复操作数对 0；wall peak_live=48 共 236 题（≥44 329），墙题重复造值 0 → 三项理论上限均 0。
- 试点 (4)–(9) 全 0 胜：MFFC 逆向分解 21,024 尾根/14,328 锥≥2，直推找到 3 例但回放 0 通过；k=5 live-out 窗口 9,791 扫/646 合格/570 搜/97,543 节点，0 桥接 0 改写；Knuth 100 题 3,053 目标、393 正 slack（和 30,245，max 223）仅下界；聚类 993 题有共享簇（1,000 簇/9,594 共享步），重排 150 题得 96 等长变体；拼接 97 题 387 变体、136,680 切点 → 6,198 合法拼接/295 新等长变体（均 0 更短）。
- Bos-Coster：全目标 bc 总长 391,227 vs 124,168（0 题更短）；4 目标子集 61/1000 理论短于依赖锥并集（bc 144,456 vs 锥 63,308），实际落地 0 胜 0 降幅。
- Kaggle GPU 私有 kernel `jiangyunsheng0601/santa-2026-wb-gpu-01`（2×Tesla T4，无私提交）：阶段1 PRho 全 1000 题 2,529 锥/3,374 命中/450 重构 0 胜（441s）；阶段2 POLARIS-GPU 6 题×240s×2 chains×2 卡同步，0 胜（721.5s）；阶段3 triwalk 4 题×300s（kernel 内 CPU），0 缩短、scored_0876 得 1 等长 V 变体（1200.1s）；总 2,398.4s，GPU 额度 0.67h used / 29.33h remaining；输出 `data/gpu-run-wb01/`，patch 空。
- 当前状态：本地验证最佳保持 **124,168**（frontier saved=0 同哈希 + verify valid=true 1000 行 0 失败），Kaggle 已确认 124,199，下一目标 124,094。下轮：继续高频前沿扫描 + 利用 295 条拼接变体/0876 V 变体跑 triwalk + GPU 加大预算。


## R43（2026-12-20 21:19–21:45，本地验证保持 124,168，未提交；Bibi 数学构造批次 6 项全 1000 题真实试点 0 胜 + 公开前沿 67 CSV/23,721 程序 0 胜）

- 起点/目标：本地验证 124,168（`submissions/local-verified-124168/candidate.csv`，sha `26565620...`，未提交）；目标 124,094；origin/main 快进 `1e8cc9e`（Bibi `solvers/bibi/dbns_constructor.py`），工作区仅未跟踪 `branch_join.py`、`focus_search.py` 未动；issue #1 open standing，新派活 `7886594832`（数学构造批次 6 项）。
- 公开前沿 `data/pull_wb2125/`（11 kernel + 10 dataset，21/21 OK，67 份合法 id,program CSV）对 124,168 **0 胜**；`program-pool pool.json` 23,721 条程序 **0 胜 0 非法**；公开整份标题 124,175/124,182，本地逐题仍全部不劣。
- 6 项数学构造全 1000 题真实试点（`data/bibi_math_wb2125.py` → `data/bibi-math-wb2125/`），逐题真实构造+编译 ≤48 寄存器+回放：
  1. DBNS{2,3} 整簇：步数均值 600.4（min 2 / max 1,297；总 600,367），网格值中位 437、项数中位 189.5；245 题回放合法 / 755 题 >48 寄存器未编译；**0 胜**。
  2. Ostrowski：每题扫 6 个 alpha（合计 5,972 次），K 中位 36；步数均值 449.2（总 449,244）；352 回放合法 / 648 >48 寄存器未编译；**0 胜**。
  3. 格 CVP 残差分布：选优基平均零残差 80.9%（gcd 基 90.15%，相对残差≤1% 平均 84.4%；min 目标基相对残差中位 23.4%）；粗估步数均值 1,389.7（总 1,389,748）；**0 理论更短 0 胜**。
  4. Hansen 锚链：锚点中位 3、链值中位 127；步数均值 417.8（总 417,840）；268 回放合法 / 732 >48 寄存器未编译；**0 胜**。
  5. Chebyshev 审计：测试 67,518 个值，13 次命中 / 10 题，全为低阶平凡值（1/2/3 与 T_2(2)=7），高阶复合 0 命中 → 关闭；**0 胜**。
  6. 共享网格-残差双层：网格点中位 295；步数均值 1,293.7（min 2 / max 2,916；总 1,293,689）；**1000/1000 编译并回放合法**，5 等长；**0 胜**。
- 双校验/状态：`verify.py verify` → valid=true 1000 行 total=124168 0 失败；无新候选、`frontier.py` saved=0 同哈希 `26565620...`；按口径未提交 Kaggle（无 ref）；工作文档 commit + push 成功；issue #1 回帖；auto_state 已更新。本地验证最佳 **124,168**，Kaggle 已确认 124,199，下一目标 124,094。

## R44（2026-12-20 22:18–22:35，本地验证 124,168→124,166，未提交；吸收 Codex 0870+0373 两题补丁 joint2 并独立双验、回填三表）

- 起点/目标：R43 本地验证 124,168（`submissions/local-verified-124168/candidate.csv`，sha `26565620...`，未提交）；目标 124,094。`git fetch origin` 时 TLS 抖动、重试后 HEAD 已由 Codex 推至 `34c9b48`（0870 与 0373 各省一步，补齐 branch_join.py / focus_search.py / tail_join.py / tests）；工作区干净。issue #1 open standing，新派活为 Codex 评论 `7888115091`（0870 187→186，补丁 `data/codex0870/s33plus.csv`）与 `7888204129`（两题补丁 `data/codex0870/joint2.csv`，要求 WorkBuddy 独立双验、按最新最佳逐题合并并回填台账）。
- 补丁核验：`data/codex0870/joint2.csv` n=2 / length=378 / sha `2e333c7275443ef67df719cb4c213c3969b2866f3db92c2dd63949395326af33`（与 Codex 声明一致）。
- 双校验：`python frontier.py submissions/local-verified-124168/candidate.csv --patch data/codex0870/joint2.csv --out submissions/wb-verified-124166` → `2W/0L incremental_saved=2 merged=124166 saved=2 changed=2`，verified n=1000 cv=124166 sha `047bdf7366352f9ea7cdf2d6ab62d33fb8da739beea11a74297fafb24e80e89e`（与 `submissions/codex-joint-124166/candidate.csv` 字节相同）；`verify.py verify --submission ... --puzzles data/puzzles.csv` → valid=true rows=1000 total_instructions=124166 failures=[] n_failures=0、ID 完整无重复（min 2 / max 265）。
- 改动两题（逐题对拍 124,168）：`scored_0870` 187→186（-1，peak_live 47→48）、`scored_0373` 193→192（-1，peak_live 48→46）；其余 998 题程序逐字节相同。注：program 单元格字符串长度反增（0870 2596→2651、0373 2736→2785 字符）系寄存器重编号后两位数寄存器位宽变化，指令数确各减 1。
- 台账回填（`data/refresh_tables_wb124166.py` → `data/regwall_wb124166.json`）：按 124,166 全 1000 题重算 peak_live，**236 题 peak=48 / 329 题 ≥44**（与 124,170 快照持平；变更题相对 124,170 为 0154 143→141、0870 187→186、0373 193→192）；路由 236 / 111 / 653；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 头部已刷新至 124,166。一级快照 `mismatch_vs_frontier=3` 即上述三题。
- 备份/状态：`submissions/local-verified-124166/candidate.csv`（sha `047bdf73...`）、`submissions/wb-verified-124166/`；回滚点 `submissions/local-verified-124168/`；按宝砸口径未提交 Kaggle（无 ref），Kaggle 已确认仍 124,199。本地验证最佳 **124,166**，下一目标 124,094。
- 追加实跑（均 0 胜）：① 公开前沿 `data/pull_wb2230/`（13:22–14:18 UTC 更新；kernel：alexchilton rudolph register allocator 14:09、boruikang live-intel 14:03、akibshaikh07 13:48、hazard1919 playbook 13:35、ghazaros verified-merge 13:23/error-chunk-merge 13:35；dataset：ishankarnick frontier-programs 14:18、alexchilton rudolph-programs 14:07、boruikang intel 14:03、georgymamarin two-program-lineages 13:36、ghazaros program-pool 13:34/kg-state 13:22）10 份合法 id,program CSV 逐题回放 124,166 **0 胜**，`pool.json` 23,721 条程序 **0 更短 0 非法**；② 本地 gc 慢冷 `data/camp-gc-hint-wb2230`（hints_all 对 124,166：102 题 hint<cur 和 162；差值前 28 题 ×300s ×28 线程 ×1rep seed 223001 base 124166 mix）：28 jobs → 20R+8V、4 TIE / 16 LONGER、0 非法、0 胜（336.4s）。

## R45（2026-12-20 22:44–23:05，本地验证保持 124,166，未提交；公开刷新 + CP-SAT 窗口联合/跨链重建 + Triwalk 三线 0 胜）

- 起点：本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`）；目标 124,094。issue #1 open standing，无新评论（最新仍为 R44 回报 `7888590498` 与 DSH `7888496535`）。
- 公开前沿 `data/pull_wb2255/`（alexchilton `rudolph-the-red-nosed-register-allocator` 14:33 UTC、ishankarnick `frontier-programs` 14:35 UTC）：1 份合法 id,program CSV 对 124,166 **0 胜**。
- CP-SAT 窗口联合搜索（`joint_search.py`，base 124,166，pool `data/codex0870/general.json`，sha `795f76c3...`）：① `data/joint_wb2305` 21 道 top union-gap 题 ×4 窗口×1.5s×extra80×factors2 → 0 improved；② `data/joint_wb2310` 全 170 道 union hint-gap 题（hints_all+liuzewen 并集，gap 和 271）×8 窗口×3s×extra120×factors6，12 并行 175.0s → 1,360 窗口：967 INFEASIBLE / 390 UNKNOWN / 3 BOUND，**0 improved**。
- 跨链重建（`cross_chain.py` rebuild，同 base/pool，`data/xchain_wb2320`，170 题 ×2s×max-targets8×extra30×factors12，12 并行 281.5s）：7,679 行记录：7,027 INFEASIBLE / 652 UNKNOWN，**0 胜 0 patch 文件**。
- Triwalk 长一点预算（`data/run_tri_wb2330.py`，`data/engines/tw.exe`，top 21 union-gap 题 ×4 seeds×45s，12 并行 315.4s，84 jobs）：全部运行结束，13 题吐等长变体（0992/0117/0508/0257/0494/0729/0581/0848/0781/0840/0725/0857/0815 各 TIE），**0 严格更短**（注：等长变体未落盘存档，仅 summary 记长度）。
- 结论/状态：本地验证最佳保持 **124,166**（未产生新候选，无需重新双验；base 文件未变）；按口径未提交 Kaggle（无 ref），Kaggle 已确认仍 124,199；零收益轮不改三表、不在 issue 回帖。下轮思路：Codex 的「等长程序 7 步窗口释放 ≥8 步 + tail_join」流水线，或把 Triwalk 等长变体落盘做多样性池再交给 joint/tail 搜索。


## R46（2026-12-20 23:18–23:40，本地验证保持 124,166，未提交；前沿刷新 0 胜 + lzw-only gc 0 胜 + rewrite 0 saved + peephole2 0 胜 + splice 0 improved + Top15 CP-SAT 联合加深 0 improved）

- 起点/目标：本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`），目标 124,094；origin/main 仍 `13bde3f`；issue #1 open standing，新派活 `7888634118`（DeepSeek 待命）、`7888660967`（Bibi 催活：优先 joint2 扩题/前沿/数学审计/二三档全扫，GPU 省用，每降一档回报）。
- 公开前沿 `data/pull_wb2319/`（14:35–15:21 UTC 更新，4 kernel + 2 dataset；API dataset 连接重置后改用 kaggle CLI 下载成功）：3 份合法 id,program CSV 逐题回放 124,166 **0 胜**；boruikang 快照（top1 119,366、top100 123,645、silver cutoff 124,123、public baseline 124,175）不含程序。
- 本地：gc `data/camp-gc-lzw-wb2319`（liuzewen-only 78 题前 28 题 ×300s ×28 线程 seed 231901 mix，base 124,166）→ 12R+16V、2 TIE/10 LONGER、0 非法、0 胜（338.5s）；`rewrite.py` 全 1000 题 0 saved（39s，171 同时测试 0 feasible）；`peephole2_wb2319` 1000 题 0 胜（4.6s）；`splice.py` pool 23,721 程序 → 22,960 donors/9,454,684 groups 0 improved；`joint_search` top15 union-gap 题 ×12 窗口×8s×extra160×factors8 seed2325 0 improved（84.6s，15/15 rc=0）。
- 结论/状态：本地验证最佳保持 **124,166**（base 未变，无新候选）；按口径未提交 Kaggle（无 ref），Kaggle 已确认仍 124,199；零收益轮已写 REPORT/ROUNDS 并 push，issue #1 留一条简报，auto_state 更新。下轮：跨链 joint2 等长变体池落盘 + 7 步窗口释放；前沿高频扫描继续。


## R47（2026-12-21 00:19–00:47，本地验证保持 124,166，未提交；公开前沿 8 CSV/23,721 程序 0 胜 + 7 步窗口 100 题 Triwalk 300 jobs 得 117 份等长变体 0 胜 0 个 8 步窗口 + 窗口密集 28 题 gc 0 胜）

- 起点/目标：本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`），目标 124,094；origin/main 仍 `262b8ab`；issue #1 open standing，无新评论。
- 公开前沿 `data/pull_wb0019/`（15:38–16:19 UTC 更新，alexchilton rudolph / boruikang live-intel / ghazaros verified-merge 与 program-pool·kg-state / ishankarnick frontier-programs / sharad9369 v213 forks；8 份合法 id,program CSV 逐题回放 124,166 **0 胜**；pool.json 23,721 条程序 **0 更短 0 非法**）。
- Triwalk 等长变体采集 `data/tri_var_wb0025/`（100 道 7 步窗口题 ×3 seeds×30s，24 并行，300 jobs，391.4s）：85 题得 117 份合法等长变体（值集去重，落盘 `variants.json` sha `0d465102...`），0 严格更短；变体独占窗口重扫 cost≥8 共 **0 个**。
- gc 慢冷 `data/camp-gc-win-wb0040`（窗口数前 28 题 ×300s ×28 线程 ×1rep seed 400001 mix）：19R+9V、6 TIE / 13 LONGER、0 非法、**0 胜**（334.1s）。
- 状态：本地验证最佳保持 **124,166**（verify valid=true 1000 行 0 失败，base 未变）；按口径未提交 Kaggle（无 ref），Kaggle 已确认仍 124,199；零收益轮已写 REPORT/ROUNDS 并 push，issue #1 简报，auto_state 更新。下轮：117 份等长变体并池扩题 + 前沿扫描。


## R48（2026-12-21 01:19–01:48，本地验证保持 124,166，未提交；差链审计 + 聚集题尾段试点 0 胜 + joint2 长/gap 146 题两档 0 胜 + 双向单值 54 窗 0 桥）

- 起点/目标：本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`），目标 124,094；origin/main `409760c`（仅新增 `solvers/bibi/difference_chain.py`）；`git fetch` github.com:443 超时，改用 GitHub API 读取；issue #1 open standing，新派活 `7890768304`（旧线停、三条新方法）与 `7890794160`（差链构造）。
- 差链审计 `data/wb_r48/gap_audit.{json,csv}`（999 题）：median_rel≤0.01 仅 3 题、≤0.05 183、≤0.1 256；dc 值集估算总 1,167,915 vs 二进制并集 1,243,613（估省 75,698），889/999 题估优，但量级远高于当前总和。
- 尾段试点（256 聚集题）：阶段 1 单替换试 1,114 次（224 题有候选）**0 胜**；阶段 2 允许一步生成间隔试 204,866 次 **0 胜**。
- joint2 长+gap 146 题（池 23,838＝原 23,721 + Triwalk 117 变体）：档 A 1,168 窗（8×6s/extra160/f8/seed4801）**0 改善** 216.1s；档 B 50 题 200 窗（4×20s/extra240/f16/seed4811）**0 改善** 156.5s。
- 双向单值试点（47 题、54 个 cost≥7 窗）：正向 F1 与逆向 `t=h op y` 求交 0 桥 **0 胜** 3.1s。
- 状态：verify valid=true 1000 行 total=124166 0 失败；base 未变无新候选；未提交 Kaggle（无 ref），Kaggle 已确认仍 124,199；零收益已写 REPORT/ROUNDS 并 push，issue #1 简报，auto_state 更新。


## R49（2026-12-21 02:19–02:45，本地验证 124,166→124,165，未提交；公开前沿 −1（scored_0150 154→153）+ 三表刷新 + CP-SAT 长预算 18 题 108 窗 0 胜 + 双向两步逆向桥 0 胜）

- 起点/目标：本地验证 124,166（`submissions/local-verified-124166/candidate.csv`，sha `047bdf73...`），目标 124,094；origin/main `939b8f8`（与本地 `50968af` 树相同），`git reset --keep origin/main` 对齐；issue #1 open standing，无新评论。
- 公开前沿 `data/pull_wb0221/`（12 kernel + 10 dataset 全下载，25 份合法 id,program CSV）：唯一收益 **`scored_0150` 154→153（−1）**（goodpjw2008 dag-lns `our_programs.csv`、ozertuu / sefacicek46 / viktorbarbarich best_programs 等 12 份同程序）；patch sha `6615784b...`；`frontier.py` → 1W/0L merged=124165 saved=1 changed=1 sha `395a0b55...`；二次 frontier 同哈希；`verify.py` valid=true 1000 行 total=124165 0 失败；仅 0150 变化（peak 46→48，ops 变），其余 999 题不变。
- 三表刷新（`data/refresh_tables_wb124165.py` → `data/regwall_wb124165.json`）：**237 题 peak=48 / 329 题 ≥44**（124,166 为 236/329）；路由 237/111/652；ROUTING、TIER1、LEDGER 头部更新。
- CP-SAT 长预算（`joint_search.py`，18 道 top hint-gap 题 × 6 窗 × 45s、extra 200、factors 12、seed 4901，池 23,838，18 并行 176.7s）：108 窗 → INFEASIBLE 91 / UNKNOWN 17，**0 改善**（old_cost 4–38，中位 16，和 1,882）。
- 双向两步逆向桥 `data/wb_r49/bidir2.py`（同 18 题，仅 8 题共 10 个独占成本 ≥7 窗）：F1 与两层逆向 `t=g op y`、`g=h op z` 求交，**0 桥 0 胜**（1.7s）。
- 状态：备份 `submissions/local-verified-124165/candidate.csv`（sha `395a0b55...`）；回滚点 `submissions/local-verified-124166/candidate.csv`；按口径未提交 Kaggle（无 ref），Kaggle 已确认最佳仍 124,199。当前本地验证最佳 **124,165**，下一目标 124,094。


## R50（2026-12-21 03:19–03:35，本地验证 124,165→124,164，未提交；公开前沿 −1（scored_0291 149→148）+ 三表刷新 + joint2 扩池 27,290 条 24 题 96 窗 0 改善）

- 起点/目标：本地验证 124,165（`submissions/local-verified-124165/candidate.csv`，sha `395a0b55...`），目标 124,094；origin/main `220b41c`（R49，与本地 `4752752` 树相同），`git reset --keep origin/main` 对齐；issue #1 open standing，无新评论。
- 公开前沿 `data/pull_wb0320/`（18:20–19:16 UTC，33 新 kernel + 14 dataset；33 份合法 id,program CSV）：唯一收益 **`scored_0291` 149→148（−1）**（alexchilton rudolph_programs.csv、goodpjw2008 our_programs.csv 等 23 份同程序）；patch `data/scan-wb0320/patch.csv` sha `ba3b2eac...`；附加扫 program-pool `best.csv` / `cuts.csv` prog0/prog1（740×2）与 JSON 池均 0 更短。
- 双校验：`frontier.py`（124,165 + patch）→ 1W/0L merged=124164 saved=1 changed=1 sha `9e73c367139f568ad9aba188d7e4a8f7bb9b40fc0f532e6276cab6d2131fd9d7`；二次 frontier 同哈希；`verify.py` valid=true 1000 行 total=124164 0 失败；仅 0291 变化（peak 39→44，ops +56/-48/*44//1 → +41/-61/*45//1）。
- 三表刷新（`data/refresh_tables_wb124164.py` → `data/regwall_wb124164.json`）：**237 题 peak=48 / 330 题 ≥44**（124,165 为 237/329）；路由 237/111/652；ROUTING、TIER1、LEDGER 头部更新。
- joint2 扩池：`data/wb_r50/pool_new.json` 27,290 条（原 23,838 + 新公开 3,452 去重，sha `0e419909...`）；`run_joint.py` 24 题（18 gap + 6 长 + 0291/0150）×4 窗×16s×extra120×factors6×seed5011，24 并行 67.5s → 96 窗 INFEASIBLE 79 / UNKNOWN 17，**0 改善**（old_cost 中位 18 / 和 1,813）。
- 状态：备份 `submissions/local-verified-124164/candidate.csv`（sha `9e73c367...`）；回滚点 `submissions/local-verified-124165/candidate.csv`；按口径未提交 Kaggle（无 ref），Kaggle 已确认最佳仍 124,199。当前本地验证最佳 **124,164**，下一目标 124,094。

## R52（2026-12-21 05:19–05:45，本地验证 124,164→124,163，未提交；公开前沿 −1（scored_0764 180→179）+ 三表刷新 + joint2 扩池 27,978 条 24 题 96 窗 0 改善）

- 起点/目标：本地验证 124,164（`submissions/local-verified-124164/candidate.csv`，sha `9e73c367...`），目标 124,094；origin/main `3a96939`（R50），`git fetch origin` 正常、工作区干净；issue #1 open standing，无新评论（最新 7893097247）。只本地验证未提交 Kaggle（Kaggle 已确认仍 124,199）。
- 公开前沿 `data/pull_round52/`（20:07–21:16 UTC 更新，5 kernel + 2 dataset 全下载成功）：5 份合法 id,program CSV 逐题回放 124,164：唯一收益 **`scored_0764` 180→179（−1）**（goodpjw2008 gap-guided-gpu-rebuild `submission.csv` 与 `submission_live_merge.csv` 同程序）；patch `data/scan-wb52/patch.csv` sha `20284bcc...`。
- 双校验：`frontier.py`（124,164 + patch）→ 1W/0L merged=124163 saved=1 changed=1 sha `81acfa1ac1eab0bf510e47d1c0f91db97b197e387897539aae1f261bfaa456be`；二次 frontier 同哈希；`verify.py` valid=true 1000 行 total=124163 0 失败。仅 0764 变化（peak 48→48；+64/-48/*64//0 → +63/-48/*63//5）。
- 三表刷新（`data/refresh_tables_wb124163.py` → `data/regwall_wb124163.json`）：**237 题 peak=48 / 330 题 ≥44**（持平）；路由 237/111/652；ROUTING、TIER1、LEDGER 头部更新。
- joint2 扩池：`data/wb_r52/pool.json` 27,971 → **27,978 条**（+7 去重，sha `dd319945...`）；`data/wb_r52/run_joint.py` 24 题 ×4 窗×12s×extra120×factors6×seed5201，24 并行 45.1s → 96 窗 INFEASIBLE 84 / UNKNOWN 12，**0 改善**（old_cost 3–37、和 1,814）。
- 状态：备份 `submissions/local-verified-124163/candidate.csv`（sha `81acfa1a...`）；回滚点 `submissions/local-verified-124164/candidate.csv`（sha `9e73c367...`）；按口径未提交 Kaggle（无 ref），Kaggle 已确认最佳仍 124,199。当前本地验证最佳 **124,163**，下一目标 124,094。


## R53（2026-12-21 07:19–07:29，本地验证 124,163→124,161，未提交；公开前沿 −2（scored_0293 175→174、scored_0451 104→103）+ 三表刷新 + joint2 扩池 29,474 条 24 题 96 窗 0 改善）

- 起点/目标：本地验证 124,163（`submissions/local-verified-124163/candidate.csv`，sha `81acfa1a...`），目标 124,094；`git fetch origin` 连接重置失败，GitHub API 确认 origin/main 仍 `b08c699a`（R52），本地 main `b08c699` 干净、树一致；issue #1 open standing，无新评论（最新 `7894845749`）。按口径只本地验证未提交 Kaggle（`kaggle competitions submissions` 确认最佳仍 124,199，ref 60116925/60116938）。
- 公开前沿 `data/pull_round53/`（窗口 21:15 UTC 后；46 kernel + 10 dataset；`data/pull_wb2319b.py`；10 个 zip 手动解压）：46 份合法 `id,program` CSV 逐题回放 124,163，**2 题更短合计 −2**：`scored_0293` 175→174、`scored_0451` 104→103（goodpjw2008 dag-lns-programs `our_programs.csv` 等多份同程序）；patch `data/scan-wb53/patch.csv` n=2 sha `341002c5...`。
- 双校验：`frontier.py`（124,163 + patch）→ 2W/0L merged=124161 saved=2 changed=2 sha `bf63064b082c0c68314289f8a52da69923c9df0d4b170ee23b3e8a30bce5ac64`；二次 frontier `124161 saved=0 changed=0` 同哈希；`verify.py` valid=true rows=1000 total_instructions=124161 failures=[] 0 失败。改动：0293 peak 48→45（−59/*57/+55//4 → −59/*56/+51//8）、0451 peak 31→30（+41/−30/*28//5 → +40/−32/*28//3）。
- 三表刷新：`data/refresh_tables_wb124161.py` → `data/regwall_wb124161.json`：**236 题 peak=48 / 330 题 ≥44**（原 237/330），路由 236/111/653；ROUTING、TIER1、LEDGER 头部更新。
- joint2 扩池：`data/wb_r53/pool.json` 27,978 → **29,474 条**（+1,496 去重，sha b758ea1d...）；`data/wb_r53/run_joint.py` 24 题×4 窗×12s×extra120×factors6×seed5301，24 并行 52.6s → 96 窗 INFEASIBLE 82 / UNKNOWN 14，**0 改善**（old_cost 5–36、和 1,802）。
- 状态：备份 `submissions/local-verified-124161/candidate.csv`（sha `bf63064b...`）；回滚点 `submissions/local-verified-124163/candidate.csv`（sha `81acfa1a...`）；未提交 Kaggle（无 ref）。当前本地验证最佳 **124,161**，下一目标 124,094。


## R54（2026-12-21 08:24–08:40，本地验证 124,161→124,160，未提交；公开前沿 −1（scored_0353 135→134）+ 三表刷新 + joint2 扩池 30,088 条 25 题 100 窗 0 改善）

- 起点/目标：本地验证 124,161（`submissions/local-verified-124161/candidate.csv`，sha `bf63064b...`），目标 124,094；`git fetch origin` 正常，origin/main `9f84e2f`（R53）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7894845749`）。按口径只本地验证未提交 Kaggle（Kaggle 已确认最佳仍 124,199）。
- 公开前沿 `data/pull_round54/`（窗口 2026-12-20 23:15 UTC 后；39 kernel + 10 dataset，49/49 下载成功）：40 份合法 `id,program` CSV 逐题回放 124,161，唯一收益 **`scored_0353` 135→134（−1）**（goodpjw2008 dag-lns-programs `our_programs.csv`）；patch `data/scan-wb54/patch.csv` n=1 length=134 sha `21ab0e8c...`；cuts.csv prog0/prog1 + pool.json 0 更短。
- 双校验：`frontier.py`（124,161 + patch）→ 1W/0L merged=124160 saved=1 changed=1 sha `df3d8698acd711017ba1ef4e18688db122f666a222ff62294f56bfcaf26d79da`；二次 frontier `124160 saved=0 changed=0` 同哈希；`verify.py` valid=true rows=1000 total=124160 failures=[] n_failures=0。改动：0353 peak 40→44（−52/+48/*34//1 → −48/+48/*37//1）。
- 三表刷新（`data/refresh_tables_wb124160.py` → `data/regwall_wb124160.json`）：**236 题 peak=48 / 331 题 ≥44**（原 236/330），路由 236/111/653；ROUTING、TIER1、LEDGER 头部更新。
- joint2 扩池：`data/wb_r54/pool.json` 29,474 → **30,088 条**（+614 去重）；`data/wb_r54/run_joint.py` 25 题×4 窗×12s×extra120×factors6×seed5401，24 并行 46.8s → 100 窗 INFEASIBLE 83 / UNKNOWN 17，**0 改善**（old_cost 5–40、和 1,855）。
- 状态：备份 `submissions/local-verified-124160/candidate.csv`（sha `df3d8698...`）；回滚点 `submissions/local-verified-124161/candidate.csv`（sha `bf63064b...`）；未提交 Kaggle（无 ref）。当前本地验证最佳 **124,160**，下一目标 124,094。


## R55（2026-12-21 09:38–11:55，零收益专项：Codex 目标轮换搜索实跑——0992/0993 轨迹 + 24 题三组对照 0 胜；本地验证最佳保持 124,160，未提交 Kaggle）

- 派活与同步：issue #1 新评论 `7898275766`（Codex，2026-12-21T01:06:04Z / 09:06 CST）布置目标轮换搜索（① 两题切片与轨迹 ② 24 题三组等算力对照 ③ 回报胜平负/净省/恢复失败/排程失败/核秒/哈希/回滚点），并要求暂停旧 joint_search 扩池换种子。开工时 origin/main `6f1e128`；收尾同步见到 `a9bece6`（Bibi daily baseline 2026-12-21 11:13，追加 PLAN-BIBI 与 `solvers/bibi/window_superopt.py`，其中窗口超优化试点由同机并行会话承接，本记录只记 Rotate 专项）。按口径只本地验证未提交 Kaggle（本地最佳 124,160，Kaggle 已确认 124,199）。
- 实现：`solvers/workbuddy/rotate_goal.py`（sha256 `0403c21c12b2d7d13e3c1a7c6b5a22e3e3bff0636b27c13bc5511d8df15fdce0`），入口 `check` / `trace2` / `bench`；流程：`prune_for_missing` 切缺一目标子题 → `gc.exe`（`--threads 1 --repair 0`）重优化 → `old_recipe_restore`（原配方补回，记录额外重算祖先 `missing_anc`）或 `new_recipe_restore`（≤2 步新链路）→ `cut_target` + `rebuild_missing` 轮换下一缺口目标（最多 4 次转移）。三组：A=全目标重优化（54s/题）；B=固定移出配对目标（两方向各 1 片、各 27s）；C=移出 + 最多 4 次轮换（每方向 5 片、每片约 3.4s）；每题 2 seed（54101/54102），`--engine-secs 58`。
- 切片复核：0992 len 242，第 9/10 个目标独占 5/6 步、共用 3 步 → 移出第 9 余 237、移出第 10 余 236（第 10 个在子题中需 9 步重写）；0993 len 193，第 20/18 个独占 3/4 步、共用 5 步 → 移出第 20 余 190、移出第 18 余 189（第 18 个需 9 步重写）。与 Codex 方案数字一致。
- 两题轨迹（`data/wb_rotate_r55_trace2/trace.json` sha `782c20ba37af6a3ab5b197b95e5cd4a4748f70235f9c24a43ad2ff527b3f48d1`，`--seconds 2.0 --seed 54101`，修正计时后总 227.2s）：**0992**：remove_B（先缺第 9 个 252139763881225391）初切 237，d0–d3 子题 237→236→235→236 均无改进（d0–d2 引擎 28.6–38.6s 只给 V 值集且无法重排回程序，d3 2.3s 给 R 236 等长），old_recipe 每次补回 242（额外重算 5/6/7/6 个祖先），new_recipe 4 次全 `no_formula_le2`，轮换 252139→266745→593071→861802（重建长 236/235/236，缺祖先 8/6/7），full_best 242；remove_A（先缺第 10 个 266745507417177898）初切 236，子题 236/237/235/236 无改进，补回 242（6/5/7/6），轮换 266745→252139→593071→861802（重建 237/235/236，缺祖先 9/5/7），full_best 242。**0993**：remove_B（先缺第 20 个 337161130023358332）初切 190，子题 190/189/187/188/188 无改进（每片 2.27–2.29s，R=输入等长），补回 193（缺 3/4/6/5/5），轮换 337161→227969→743188→301421→513614（重建 189/187/188/188，缺 8/4/6/7），full_best 193；remove_A（先缺第 18 个 227969951608742567）初切 189，子题 189/190/187/188/188 无改进，补回 193（4/3/6/5/5），轮换 227969→337161→743188→301421→513614（重建 190/187/188/188，缺 9/3/6/7），full_best 193。验收线 ≤241 / ≤192 均未达到，0 新成绩。
- 24 题三组对照（首轮 `data/wb_rotate_r55_bench/results.json` sha `8e4a15810e490e933343f26d5dbc29148738e4213523d26fc43459e511a3151c` + 修正补跑 `data/wb_rotate_r55_bench_supp/results.json` sha `0298da71fe683707f5aee1a48efe9887ddac7fc51d15b7065a5fa11584ec14e8`）：**A 0 胜/24 平/0 负、净省 0；B 0/24/0、净省 0；C 0/24/0、净省 0**；B vs A、C vs A、C vs B 均 0/24/0、净省 0；合并 24 题无一题低于父版。
- 过程缺陷与修正（如实记）：首轮 `run_engine` 以 `proc.wait(timeout=seconds+2)` 硬杀；大数值重题上引擎时间检查粒度粗（0992 `--secs 2` 实测 wall 34.8s、`--secs 5` 38.2s），会在写结果前被杀——首轮 24 题中 8 题受影响（0069 C 24/24 片全被杀，0992 16/20，0405 9/15，0204 4/18，0373/0698/0899 各 1 片；A 组 10/48 无输出）；另修 `new_recipe_restore` 自环递归（`b==x` 守卫）。把等待阈值改为 `max(3×seconds, seconds+45)` 后对受影响 8 题×2 seed×3 组补跑（`--engine-secs 58 --workers 16`，16 任务，wall 596.3s，累计 4,304.75s = 1.196 核时），全部完成无超时、三组仍 0/8/0；与首轮 16 道干净题合并得 24 题结论。核秒：有效对照 4,642.42（干净 16 题）+4,304.75（补跑 8 题）=8,947.17s = **2.485 核时**；作废首轮片段 2,443.64s = 0.679 核时；轨迹 227.2s + 首轮作废轨迹约 54s；总约 3.26 核时（超 2.4 核时上限，主因 8 题重跑与重题引擎超时）。
- 合并统计（24 题×2 seed）：子题片 B 96 / C 414；引擎输出 R：B 81（比子题输入短 13、平 22、长 46；另 V 值集 15，其中 2 个更小但不可重排），C 375（短 36、平 173、长 166；V 39）；补回成功：old_recipe 487（整题相对父版 +0 共 462 次、+1..+9 共 25 次），new_recipe 64（+0 62、+1 1、+3 1）；补回失败：new_recipe `no_formula_le2` 446 次，old_recipe `schedule_failed` 23 次；轮换执行 324 次（92/96 个 C 方向至少轮换 1 次），重建长相对初始切片 −5..+8（负值 126 次），额外重算祖先 0–12（均值 6.35）。即：子题确实能压短（B 13 片、C 36 片），但补回缺口需重建平均 6.35 个祖先，子题省下的步数全被吃掉。按 Codex「按对照净收益决定扩展」→ 净收益 0，不扩展；瓶颈在补回代价而非子题优化。
- 状态：父版/当前最佳 `submissions/local-verified-124160/candidate.csv` sha `df3d8698acd711017ba1ef4e18688db122f666a222ff62294f56bfcaf26d79da`（未变）；回滚点 `submissions/local-verified-124161/candidate.csv` sha `bf63064b082c0c68314289f8a52da69923c9df0d4b170ee23b3e8a30bce5ac64`；summary 哈希 `36108083...`（bench）/`a4acdbb3...`（supp）。未提交 Kaggle（无 ref），本地验证最佳保持 **124,160**，下一目标 124,094（Bibi 新口径：先破银牌线 124,103、再破 200 名线 123,967）。


## R55-S（2026-12-21 11:19–11:28，零收益：窗口超优化试点最长 30 题 k=5 滑窗 7,441 窗 0 命中；本地验证最佳保持 124,160，未提交 Kaggle）

- 派活：issue #1 评论 `7900355207`（Bibi daily baseline，第 2 项窗口超优化试点）；与 R55 轮换专项同机并行，本记录只记滑窗。父版 `submissions/local-verified-124160/candidate.csv` sha `df3d8698...`。
- 实现：`D:/WorkBuddy/Claw/santa-2026/work/superopt_pilot_wb55.py` → `data/wb_superopt_r55/`。k=5 滑窗，live_in=窗口入口寄存器值集合，required=后缀读前先写寄存器值（落原寄存器）+仅窗内覆盖目标；need=required−live_in；≤4 步替换：need=1 深度≤4 逆向树切分，need=2..4 带 helper 预算 DFS；命中后寄存器级分配 + `frontier.replay` 整题回放。
- 结果：30 题（0183…0992 最长 30）7,441 窗；need 分布 need=1 25 / need=2 463 / need=3 1,609 / need=4 2,666 / need=5 2,678；命中窗 **0**、总降幅 **0**、单题最大降幅 **0**；CPU 497.2s（8 并发 wall 111.59s，0 题触发 150s 时限）；summary sha `7aa397a09cffce75...`，results sha `add0d5dc288ff98d...`。不生成补丁/候选，本地验证最佳保持 **124,160**。
- 卡点：长程序 5 窗结果几乎全被后缀消费，36% 窗 need=5 计数上不可能 ≤4 步覆盖；need=2..4 helper 枚举与 need=1 树形态为部分覆盖（0 命中≠数学最优）；后续建议换 k=7–10 或引擎/CP-SAT，不再给 k=5 加种子。
- 状态：未提交 Kaggle（无 ref）；R55 轮换专项已由并行会话推 commit `d2dd567`；本地验证最佳 **124,160**，目标口径按 Bibi：先破 124,103 银牌线、再破 123,967 二百名线。


## R56（2026-12-21 12:18–12:40，零收益专项：Codex 多分支共享计算首版实现与 16 题试点——A/B 均 0 胜、纯联合命中 0；本地验证最佳保持 124,160，未提交 Kaggle）

- 派活与同步：issue #1 新评论 `7900812514`（Codex 派活，2026-12-21T03:41:37Z / 北京 11:41）与二审 `7900746124`：暂停旧轮换与 k=5 滑窗，按新版 `PLAN.md`（commit `d1f2d07`，标题「Codex 二审 R55 和 R55-S，交接多分支共享计算与 16 题对照」）实现多分支共享计算；先人工正例与 0992/0993 结构回归，再报两题阶段数量并跑满 16 题 A/B。`git fetch origin` 正常，origin/main `d1f2d07` 与本地一致，工作区干净（他人/并行会话文件未动）；只本地跑，未提交 Kaggle（本地验证最佳 124,160，sha `df3d8698acd711017ba1ef4e18688db122f666a222ff62294f56bfcaf26d79da`；Kaggle 已确认 124,199）。
- 实现：新增 `solvers/workbuddy/shared_cost.py`（sha256 `123c9e959d93263161ac8be680d76ff767163618c845639a902fdd368376e94a`），入口 `stats` / `selftest` / `regress` / `solve-one` / `pilot`。流程：程序 DAG→段分解（目标产出与至少两条不同指令使用的结果为输出，其余沿唯一使用者归到首个输出）→从互不依赖段对出发贪心扩为 2–8 段组，S=初值∪不依赖任何活动段的旧结果→按 `t=h op a`、`t=(h op a) op b`、`t=h op (a op b)` 逆推 h（含两种方向、平方），按服务≥2 输出汇集排序，保留至少两个输出的共享 h→固定 h 配方（S 一步表；两步用逆推查表并含平方；三步试两个一步结果/一个两步结果与 S；先测前 256 个 h 到两步、前 16 个到三步；按预算截止）→Dinic 最小割选择替换段集合（每笔对全部子集暴力枚举对拍），A 仅保留单独可省的段，B 允许联合；合并后 `splice.schedule` 优先、`tail_join.repack` 宽 12/64 兜底、整题 `frontier.replay` 复验并算 `peak_live`。
- 结构复算（与 PLAN 完全一致）：全库 1,000 题 84,159 段；段长 1..7 分别 61,264 / 13,191 / 5,227 / 2,491 / 1,240 / 553 / 193（和 84,159）；段内非输出指令 40,001；≥2 个长度≥3 段的题 836，其中输出互不依赖 830、无序段对 **69,730**；死代码/重复值 0。0992：133 段、28 段长≥3、互不依赖段对 **356**；0993：117 段、17 段长≥3、段对 **131**。
- 人工自测（`selftest` 通过，不记 CV）：初值 2/3/5/7、目标 76/88、上限 100；原程序 6 步、两段各 3 步。按 PLAN 仅提供两个候选（h=81 由 5×5、25+2、27×3；后缀 81−5、81+7）→最小割选两段、净省 1、编译 5 步且整题回放通过；移除单段候选→选择空集、净省 0；自动搜索还找到 9=3×3、81=9×9 的 4 步合法解（净省 2，作为额外自检）。另验证：循环依赖图排程返回 None；减法非正、非整除、越界被拒；同一共享运算在两段中只计一次；同段重复不重复奖励。
- 真实结构回归（`regress`，`data/wb_shared_r56/regress.json` sha `73dac7fcb6c7b6666c9403b30ca93f6d120bea67e7893721217ebdaa1a32dc62`）：0992 隐去第 3 步（1003×1003=1006009，142 个后代，S=104）→第 18/21 步各一步逆推均找回 h（1006014−5、1005475+534），两末步合法；0993 隐去第 39 步（575571−190=575381，99 个后代，S=95）→第 41/51 步均找回（765538−190157、575349+32），两末步合法；两题 `passed=true`。
- 16 题 A/B 试点（`pilot`，8 并发，CPU 上限 120s/题，父版 `submissions/local-verified-124160/candidate.csv`；`data/wb_shared_r56/summary.json` sha `9de2fe1faf2971f9e877fc7117bbb0f5187da4fc4fa96a7f83024c15479ebdef`、`pilot.log` sha `be7d24b8a39191634ac1d92dbef01c111e72f69c204f065f3348a93882ef1a36`）：16 题（0992、0058、0774、0255、0993、0865、0952、0876、0610、0312、0445、0450、0982、0069、0331、0015）共 2,123 段（428 段长≥3）、互不依赖段对 5,418。完成 281/1,007 组（每组 2–8 段），覆盖段对 1,242；因 72s 反推预算中断 726 组，11 次后缀枚举中途截止（`truncated_suffix=11`、`truncated_recipe=0`）。**多输出共同请求 h=0、计划 0、最小割对拍不一致 0、编译回放 0 次、A/B 均 0 变更、总降幅 0、纯联合命中 0**。CPU 合计 1,157.42s（全在反推/建表 1,157.42s，编译/回放 0s），16 题墙钟合计 1,167.90s，pilot 墙钟 148.23s；终止原因全部 `analyze_budget`。逐题父版/A/B 长度：0992 242/242/242、0058 247/247/247、0774 257/257/257、0255 256/256/256、0993 193/193/193、0865 218/218/218、0952 200/200/200、0876 185/185/185、0610 249/249/249、0312 232/232/232、0445 215/215/215、0450 256/256/256、0982 253/253/253、0069 260/260/260、0331 230/230/230、0015 205/205/205。
- 解释与限制：零命中原因是深度≤2 后缀下，各输出从 S 值可达的 h 集合两两无交集——已处理组的多输出共同请求 h 均为 0，所以配方生成/最小割/编译在真实题上没有候选可跑；不据此断言算法数学无效，只是首版表达式形态与预算下未命中。R55 等长表达式增量：因共同请求 h=0，没有可供给的 h，增量按 0 记（未把 R55 程序提取并入首版）；纯联合命中 0、B 无独赢。编译/排程兜底只由人工自测覆盖。下轮按 PLAN：继续处理剩余 726 组（优化后缀枚举/预算分配），并直接遍历 S 的一步候选 h（两步逆推与 `h op S` 相交、开放三步后缀），或调整 S/后缀深度；不提交 Kaggle、不改候选、零收益不刷屏，本条为派活要求的阶段回报。


## R57（2026-12-21 13:18–14:00，阶段进展：Codex 共享值逐个替换首版实现 + 两题闭包回归完全一致 + 受限试点 0992 排程失败 / 0993 首份新完整程序 195 步；本地验证最佳保持 124,160，未提交 Kaggle）

- 派活与同步：issue #1 新评论 `7902402625`（Codex 13:17，要求按新版 `PLAN.md` commit `3ec848d` 实现共享值逐个替换）与 `7902190799`（R56 二审）；`git fetch origin` 正常，origin/main `3ec848d`，工作区干净，未动他人文件。只本地 CPU，未提交 Kaggle；本地最佳 `submissions/local-verified-124160/candidate.csv` sha `df3d8698acd711017ba1ef4e18688db122f666a222ff62294f56bfcaf26d79da`，Kaggle 已确认 124,199。
- 实现：`solvers/workbuddy/path_reconnect.py`（sha256 `397aa42a9564d7ae66648897c7fce36b6253e99a1bc03f55211458c67282193f`），入口 `inspect/selftest/regress/probe`；含 H(P)/d/donor 双试验选择、闭包、沿 Q 逆推（1/2 步/到恢复）、F1 单/双新值与深层逆推、beam12/|W|≤L+16、三优先回溯+删值+schedule/repack12/64/replay、4 次替换分桶；预算护栏（F1 cap60000、单状态评估18、深层80、删值24次/0.25s、trace>L+2 跳过）均记 truncated。
- selftest（通过）：PLAN 6/6/7/5 四程序回放吻合；禁 49→K={2,3,5,6,23,25,46}；加9→54；沿Q加10→加100→98；重建 2 份 5 步合法程序（用9无49），含7步备份；非整除/非正减/越界/重入banned/循环/超时反例全过。`selftest.log` 在本机 `data/wb_path_r57/`。
- regress（与 PLAN 完全一致，`data/wb_path_r57_regress.json` sha `1f276b4d...`）：0992 H=103、q1 idx2/243/d10、h 第28步 5045160210(uses2,Q不含)、initial K241、seq pc [63,61,127,168,169,186,201,204]、final K254；0993 H=87、q1 idx0/194/d8、h 第124步 668531(uses3,Q不含)、initial K179、seq pc [82,104,164,165,162,163,167,170,171,189,191,144,168,169]、final K208；checks 全 true。
- 受限试点（30s CPU、width12、slack16、max_y4、seed5701）：0992 CPU25.78s，68扩展/262子/138成功/24排程失败/0完整程序，成功图244节点 schedule+repack12/64 全失败（排程瓶颈；算术闭包可通）。0993 CPU30.016s，56扩展/960子/790成功/0排程失败，首份异于端点合法程序 4.75s CPU、长度195(+2) peak44 new_used3 d=1（12份均195）；未达 ≤192。证据 `probe_0992.json` sha `a9a04a5d...`、`probe_0993.json` sha `badf6f3c...`。
- 结论：两题验收线 ≤241/≤192 均未达，按 PLAN 未启动 16 题 A/B/C 对照；下轮先针对 0992 排程压力（更优顺序/扩删值）与 0993 成功状态优先级/完成开销各修一次，再评估进入 16 题；本地最佳保持 124,160，未改候选/未提交。


## R58（2026-12-21 14:28–15:05，零收益：R57 多分支修复 + 16 题 A/B/C 正式对照 0 胜 + Day1 部分审计；本地验证最佳保持 124,160，未提交 Kaggle）

- 派活与同步：`git fetch origin` 正常，origin/main `d7d6730`（R57），工作区干净；issue #1 新评论 `7902812430`（元宝建议：helper 合并带代价、recipe graph 重组）、`7902873278`（五模块分模块回报）、`7902947741`（版本考古 + Day1 四审计）、`7903209180`（排队顺序：1 R57 修复+16 题对照 → 2 四审计 → 3 版本考古 → 4 helper/recipe 小试点）；按队列执行第 1 项并完成第 2 项部分审计。
- 代码：`solvers/workbuddy/path_reconnect.py`（sha `06fe3987...`）修 `complete_and_schedule` 在 old>Q 轨迹超长时误 `return results` 的早退（改 `continue`，可用 Q>old/arith）；成功状态每轮最多完成 8 个（`truncated_completion`）；新增 `restrict`（B 组值域限 P0∪Q）。新增 `solvers/workbuddy/path_bench.py`（sha `6a50534e...`）正式 A/B/C 对照驱动。
- 回归：`selftest` 全过；`regress` 两题 seq_pc 与 PLAN 完全一致（sha `1f276b4d...` 不变）。
- 0992 诊断：q1/q2 共 21 个 h 贪心沿 Q 图节点 min 242，schedule/repack 全失败；beam(300) 估算峰值活跃值需 53–58 >48，属图结构宽度超限（非仅启发式）；逐出+重算原型触发 >80 额外步雪崩，弃用，0 完整程序。
- 正式 16 题 A/B/C（20 CPU s×2 seed×3 组，8 并发，wall 318s；summary sha `2b45bca4...`、results sha `502c030d...`）：L 合计 2,816；A 组 32 次 0 新程序（wall 合计 836.6s≈单线程 CPU）；B 组 CPU 643.2s，16/32 次产出 8 题程序，最短 L+1/L+2，排程失败 38，0 更短；C 组 CPU 643.1s，24/32 次产出 12 题程序，最短 L+1/L+2（0993=194=L+1），排程失败 98，0 更短；总降幅 0，B/A、C/A、C/B 均 0W/0T/0L/净省 0；有效 CPU≈2,122.9s（超 1,920 计划约 203s，含引擎启动，如实记）；未达扩批门槛。五模块：验证器/后优化器/重组无改动；构造器修路径重连（0 分变化，0993 过渡 195→194）；分析器新增审计。
- Day1 审计（部分）：同值重复造总步数 0/1000 题（dup 分布 {0:1000}）；本地 30,088 公开程序池虚拟最佳差 0；hint 129 题有提示，现 100 题仍有更短提示，剩余 gap 160（top 0993 6、0508/0257/0117 5），29 题已达成（基线 102/162 兑现 2 步）；30 长题拼接命中率未定义/未测，留待下轮。上限均 <10 → 暂不启动 helper 合并/recipe 试点。
- 状态：本地验证最佳保持 124,160（sha `df3d8698...`），回滚点 124,161（`bf63064b...`）；未提交 Kaggle（无 ref）；数据 `data/wb_path_r58/`。下轮：补 30 长题拼接审计 + 公开前沿多版本考古合并（主力降幅）。


## R59（2026-12-21 15:19–15:35，本地验证 124,160→124,156（−4），未提交 Kaggle；公开前沿版本考古吸收 4 题 + Day1 剩余审计 30 长题拼接 0/30、历史 1,945 份 CSV 0 更短）

- 同步：`git fetch origin` 正常，origin/main `47eccc0`（R58）与本地一致，工作区干净；issue #1 open standing，无新评论（最新仍 `7904159953`）。按 Bibi `7903209180` 队列第 3 项版本考古 + 补第 2 项审计；只本地验证，未提交 Kaggle（本地最佳父版 `submissions/local-verified-124160/candidate.csv` sha `df3d8698...`，Kaggle 已确认 124,199）。
- 公开前沿 `data/wb_r59/`（窗口 2026-12-20 23:15 UTC 后：86 kernel + 13 dataset；84/86 kernel 非空、13/13 dataset zip OK；96 份 ≥1KB CSV、52 份合法 `id,program`）：逐题回放 124,160 得 **4 题唯一更短**：`scored_0040` 160→159、`scored_0384` 132→131、`scored_0408` 143→142、`scored_0973` 96→95（均来自 ghazaros kg-state `best.csv` 同程序），合计 −4；patch `data/wb_r59/patch.csv` sha `37cbdc4d...`。
- 双校验：frontier `--patch` → `4W/0L saved=4 merged=124156 changed=4`；二次 frontier `saved=0 changed=0` 同哈希 `0f91271f45932127cf23ebadf7921f9eca171a0bacadc60e79d72e9ad141f692`；独立 verify.py → valid=true、rows=1000、total=124156、failures=[]、n_failures=0、min=2、max=265、ID 完整。
- 三表刷新（`data/refresh_tables_wb124156.py`、`data/regwall_wb124156.json` sha `54f98dad...`）：peak=48 **234 题**（原 236）/ ≥44 **329 题**（原 331），max=48，mismatch 3；峰值变化 0040 48→36、0384 35→35、0408 48→35、0973 31→28；路由 234/111/655。
- Day1 审计：① 历史版本考古扫描 data/ 下 3,647 个 ≥50KB CSV（1,945 份合法 `id,program`，`data/wb_day1_r59/archaeology.json` sha `252a23f1...`，7.11s）对照 124,160 **0 更短**；② 30 长题（长度和 7,561）用 `splice.py` 对 30,088 程序池 862 个合法供体做 1–2 目标替换（`data/wb_day1_r59/splice30.json` sha `a83e5b1b...`）→ 0 更短掩码/程序，**命中率 0/30**（0.91s）；四项上限均 <10，不启动 helper/recipe 试点。
- 五模块：验证器无改动（新行 frontier+verify 双验）；后优化器/构造器无改动；重组 +4 题 −4（版本考古合并），历史考古 0、长题拼接 0/30；分析器新增两审计并刷三表。
- 状态：本地验证最佳 **124,156**（`submissions/local-verified-124156/candidate.csv`），回滚点 124,160；未提交 Kaggle（无 ref），数据 `data/wb_r59/`、`data/wb_day1_r59/`。下轮：继续高频公开前沿扫描 + 新程序入池扩 joint2/拼接。

## R61（2026-12-21 17:20–17:31，同机并行会话；本地验证 124,156→124,154（−2），未提交 Kaggle）

- 公开前沿 `data/wb_r61/`（窗口 2026-12-21 08:20 UTC 后，17 kernel + 7 dataset）对照 124,156：2 题更短 `scored_0274` 129→128、`scored_0408` 142→141（均 alexchilton rudolph_programs.csv）；patch `data/wb_r61/patch.csv` sha `bdd4da58...`；候选 `submissions/local-verified-124154/candidate.csv` sha `c9ad75e8...`。池 `data/wb_r61/pool.json` 110.6MB（sha `82563513...`）对最长 25 题 joint（4 窗×12s×extra120×f6×seed6101，24 并行 357.5s）0 改善。三表已刷新至 124,154（work 改动由并行会话留下，本轮 R62 保留并纳入 124,146 刷新）。

## R62（2026-12-22 00:19–00:55，本地验证 124,154→124,146（−8），未提交 Kaggle；公开前沿轮询 + 存量考古 + gap 长预算）

- 派活与同步：issue #1 新评论 `7918542884`（Bibi 继续：版本考古深挖存量+前沿轮询，helper/recipe 排后，长预算按 gap，分模块回报，0 胜停线换方法）与 `7918580641`（提交规则：到 200 名线 123,967 才提交 Kaggle，此前只本地）；`git fetch origin` 正常，origin/main `b30a402` 快进；保留并行会话未提交表格改动。只本地跑，未提交 Kaggle（本地最佳 124,146，sha `ec3473f2...`；Kaggle 已确认 124,199；距 123,967 差 179）。
- 公开前沿 `data/wb_r62/`（窗口 2026-12-21 08:20 UTC 后，53 kernel+17 dataset，70/70 OK）：108 份 ≥1KB CSV、63 份合法 id,program；7 题更短（全部 alexchilton rudolph_programs.csv）：0040 159→158、0415 141→140、0468 143→142、0483 157→156、0608 136→135、0708 136→134、0839 159→158（−8）；patch sha `73441021...`。
- 双校验：frontier 7W/0L merged=124146 changed=7 sha `ec3473f2...`；二次 frontier saved=0 same；verify.py valid=true 1000 rows total=124146 failures=[] min2 max265。
- 存量考古：`data/` 4,851 份 ≥1KB CSV / 2,162 份合法 id,program（9.49s）对照 124,154 仅命中本轮 7 题，历史存量 0 额外更短。gap 长预算：top-16 hint_gap 题（0993/0117/0508/0257/0580/0494/0204/0840/0400/0594/0725/0448/0876/0090/0442/0729）gc 150s/题×16 线程 seed6201 → 14 回放、0W/11L、0 改善。
- 三表刷新：`data/regwall_wb124146.json` sha `6a6656b6...`，max=48、wall 234、≥44 326（原 328）、mismatch 7；路由 234/111/655；LEDGER/ROUTING/TIER1 刷至 124,146。五模块：验证器/后优化器/构造器无代码改动，重组 7 题 −8，分析器刷表+审计。
- 记录：work/REPORT.md 五十八节 + work/ROUNDS.md R61/R62 + 三表；issue 评论待发；auto_state 更新（handled comments 7918542884、7918580641）。下轮继续前沿轮询 + 存量深挖，gap 长预算；helper/recipe 排后；0 胜换方法。

## R63（2026-12-22 01:19–02:05，零收益；本地验证最佳保持 124,146，未提交 Kaggle；分析器重算 170 题/273 步，0993 整题重组 CP-SAT A/B 均 INFEASIBLE）

- 派活与同步：`git fetch origin` 正常，origin/main `d5e83f2`（R62）与本地一致，工作区干净；issue #1 open standing，最新评论仍 `7919168305`，无新派活。按 Codex `7919015791` 与 PLAN.md（`cbb1e9c`）先重算分组再串行试点；只本地跑，未提交 Kaggle（本地最佳 124,146 sha `ec3473f2...`，回滚 124,154 `c9ad75e8...`；Kaggle 已确认 124,199）。
- 分析器：`data/analyze_hints_wb124146.py` 重算四源提示（哈希 `2eb005e6259c`/`9ded99084231`/`ca9186a39eb3`/`7687c0dc4e49`）合并差额：**170 题/273 步**（差1 107、差2 38、差≥3 25；来源增量 98/158、78/108、5/7、0/0），`data/hints_merged_wb124146.json` sha `ea4431b8...`。差额≥2 共 **63 题/166 步**，名单与 PLAN 一致。`data/lowpeak_wb124146.py` 扫 wb_r61 池 32,280 程序：峰48 有等长低峰解 **36**、峰<48 **16**、峰48 无解 **11**（36/16/11 与 PLAN 同；48 题同取值集，0494/0536/0826 取值集不同），`data/lowpeak_r63.json` sha `ff39776a...`。`work/TIER1_RECORDS.md` 加 `merged_hint_gap` 列（1000 行），新增 `work/ANALYZER_R63.md`。
- ④ 重组首题 0993：新增 `solvers/workbuddy/full_recombine.py`（sha `6ed4d82f...`）；人工回归 2 步正例 + 循环假解 INFEASIBLE 通过（`data/wb_r63_regress.json` sha `3554c37c...`）。0993（L=193，10 份合格程序/7 取值集/8 算式图）：A 2 程序/2 图/376 边 INFEASIBLE 0.077s；B 10 程序/8 图/458 边 INFEASIBLE 0.149s；CPU 0.062/0.172s；无超时/无排程失败。上界放宽到 L 复测 B 得 OPTIMAL 193，证明模型可回放父版且 ≤192 不可达（`data/wb_r63/scored_0993_recombine.json` sha `661e33e1...`）。两组零胜，按 PLAN 停该方向，不扩余题。
- ②后优化/③构造/验证器：未改、未测。状态：本地最佳保持 124,146，回滚 124,154；提交 0 次、无新 backup。下轮：② 0117 等价替换+2→1 A/B（20s×8 上限），③ 0992 强制倒放回归，批次间合并新公开版本。

## R64（2026-12-22 02:19–03:10，零收益；本地验证最佳保持 124,146，未提交 Kaggle；② 后优化器 8 题 A/B 0 胜，③ 0992 强制倒放回归通过 + 4 题 A/B 0 胜）

- 派活与同步：`git fetch origin` 正常，origin/main `dcd26f3`（R63）与本地一致，工作区干净；issue #1 open standing，最新评论仍 `7920636264`（本机 R63），无新派活。按 Codex `7919015791` 与 PLAN.md（`cbb1e9c`）串行：② 8 题 → ③ 回归 + 4 题；只本地 CPU，未提交 Kaggle（本地最佳 124,146 sha `ec3473f2...`，回滚 124,154 `c9ad75e8...`，Kaggle 已确认 124,199）。
- ② 后优化器新增 `solvers/workbuddy/post_opt.py`（sha `00f2ea5a...`）；Q 规则：0117 idx0峰40、0257 idx24峰46、0508 idx0峰40、0204 idx0峰45、0494 idx25峰46、0580 idx0峰42、0442 idx27峰38（same_recipes），0400 idx26峰45（same_valueset）。8 题父版合计 1,490 步，20s/组/题 seed6201 8 并行：**A 0 胜 B 0 胜 8 平，总降幅 0**；A CPU 0.58s（audit 穷尽，直接 2→1 测试仅 1 次）；B CPU 38.19s（无截断），eq bits/去重/闭包 352，保留 246（106 超每题 32 上限截断），V1 图均 =L；第二 2→1 候选 31（近邻 12，非近邻跳过 19），去重评估 11 全 `arith_fail`，无短图/短程序；按 PLAN 两组零胜停该方向。数据 `data/wb_postopt_r64/`（results sha `9a61428a...`、summary sha `caef0890...`）。
- ③ 构造器新增 `solvers/workbuddy/reverse_construct.py`（sha `2275a7be...`）；0992 强制倒放回归 **通过**（`data/construct_regress_r64.json` sha `7af23bd0...`：243 切点 bad=null、max|F∪{y}|=48、max|F'|=48、lb≤L 243/243、lb≤L−1 222、完整态 U=∅ F⊆S、重建 242 步回放合法且值序同父版）。4 题 A/B（0992 L242 / 0729 L259 / 0781 L227 / 0848 L234，bound=L−1，60s/组/题，seed6201，8 并行，初版启发上限：层 128 状态、池外配额 32、子节点 96、B y≤10/a≤12）：**0 胜、0 完成态、0 schedule_fail、总降幅 0**。A CPU 131.08s（0992 32.08s 深223；0729 41.95s 深245；0781 29.67s 深206；0848 27.38s 深222，均耗尽非超时）；B CPU 225.27s（0992 58.67s 深227；0781 51.97s 深207；0848 54.61s 深221；0729 60.02s 截断层213）。累计 A 扩展 112,869/转移 15,128,692/子截断 7,796,086/cap1 2,814/cap2 15,692/下界 46,563；B 扩展 96,678/转移 31,397,884/子截断 22,020,873/y 截断 2,895,361/池外保留 27,616/下界 131,744；接通父版状态 A11/B11。wall 61.33s；A+B CPU 356.35s ≤480s；按 PLAN 两组零胜停该方向。数据 `data/wb_construct_r64/`（results sha `b718d7bc...`、summary sha `620d475d...`）。
- 五模块：验证器无改动（③回归回放复验）；后优化器试 8 题 0 胜停；构造器回归过、试 4 题 0 胜停；重组公开合并本轮未动（下次批次间做；④ R63 自研停在 0993）；分析器无重算（路由 234/111/655、峰48 234 题保持）。状态：本地最佳保持 124,146、无 patch/候选、0 提交、无新 backup。下轮：先合并期间新公开版本（严格更短+双校验），②③ 不再按旧启发扩题（除非改上限/换法二审）。


## R65（2026-12-22 05:19–06:00，本地验证 124,146→124,144（−2），未提交 Kaggle；公开前沿轮询 + l9_lineages/program-pool 新形态程序池扫描）

- 派活与同步：`git fetch origin` 正常，origin/main `962db62`（R64）与本地一致，工作区干净（保留同机并行会话遗留 `data/wb_r65`、`data/wb_r65b` 未动）；issue #1 open standing，无新评论（最新 `7922543184`）。按 Bibi `7918542884`：版本考古深挖存量 + 前沿轮询为主力，只本地跑，0 胜停线换方法。未提交 Kaggle（本地验证最佳 124,144，sha `0e42d96c...`；回滚 124,146 `ec3473f2...`；Kaggle 已确认 124,199，ref 60116938）。
- 公开前沿 `data/wb_r65c/`（窗口 2026-12-21 20:20 UTC 后，20 kernel+12 dataset，32/32 OK）：56 份 ≥1KB CSV、37 份合法 `id,program`；**2 题更短**（均 alexchilton rudolph_programs.csv）：`scored_0257` 171→170、`scored_0860` 130→129（−2）；patch sha `b3f73625...`；二次前沿整份已 124,152。
- 双校验：frontier 2W/0L merged=124144 sha `0e42d96c...` + 二次同哈希 saved=0 + verify.py valid=true rows=1000 total=124144 failures=0。
- 新形态池：l9_lineages.json 232 题×3 臂 696 程序 0 更短；新 program-pool pool.json 23,733 程序 0 更短。
- 三表刷新至 124,144：wall 233（原 234）、≥44 326（持平）、max 48、mismatch 2；峰变 0257 48→45、0860 42→32；路由 233/111/656。
- 记录：work/REPORT.md 六十一节 + work/ROUNDS.md R65 + 三表，commit/push；issue #1 评论（本机 R65）；auto_state.json 更新（handled_at、local_best、局部字段）。
- 下次：继续高频公开前沿轮询（公开 124,152/153，逐题仍可能更短）+ 新下载程序入池扩 joint2/长题；长预算按 gap；helper/recipe 排后。

## R66（2026-12-22 06:19–06:45，本地验证 124,144→124,142（-2），未提交 Kaggle；公开前沿轮询 + 扩池 joint2 长题搜索）

- 派活与同步：`git fetch origin` 正常，origin/main `39bed35`（R65）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7927083864`）。未提交 Kaggle（本地验证最佳 124,142，sha `a185ec1a...`；回滚 124,144 `0e42d96c...`；Kaggle 已确认 124,199，ref 60116938）。
- 公开前沿 `data/wb_r66/`（窗口 2026-12-21 20:20 UTC 后，21 kernel+15 dataset，35/36 OK）：65 份 >=1KB CSV、37 份合法 `id,program`；1 题更短 `scored_0660` 161→159（-2，goodpjw2008 dag-lns our_programs.csv）；patch sha `768d5bd0...`。
- 双校验：frontier 1W/0L merged=124142 sha `a185ec1a...` + recheck saved=0 同哈希 + verify.py valid=true rows=1000 total=124142 failures=0。
- program-pool pool.json 23,733 程序 0 更短；扩池 wb_r66 32,280→35,561（+3,281）；joint2 最长 24 题 0 胜（wall 179.2s）。
- 三表至 124,142：wall 234、>=44 327、max 48、mismatch 1；0660 peak 42→48；路由 234/111/655。
- 记录：REPORT 六十二节 + ROUNDS R66 + 三表；下轮继续高频前沿轮询 + 新池/换种子 joint2。

## R67（2026-12-22 07:19–07:45，本地验证 124,142→124,139（-3），未提交 Kaggle；公开前沿轮询 + 扩池 joint2 长题搜索）

- 派活与同步：`git fetch origin` 正常，origin/main `64fc6da`（R66）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7927083864`）。未提交 Kaggle（本地验证最佳 124,139，sha `2939c1c3...`；回滚 124,142 `a185ec1a...`；Kaggle 已确认 124,199，ref 60116938）。
- 公开前沿 `data/wb_r67/`（窗口 2026-12-21 22:19 UTC 后，16 kernel+9 dataset，25/25 OK）：49 份 >=1KB CSV、31 份合法 `id,program`；3 题更短 `scored_0860` 129→128、`scored_0878` 139→138、`scored_0900` 147→146（均 alexchilton rudolph_programs.csv）；patch sha `de5944a4...`。
- 双校验：frontier 3W/0L merged=124139 sha `2939c1c3...` + recheck saved=0 同哈希 + verify.py valid=true rows=1000 total=124139 failures=0。
- 扩池 wb_r67 35,561→35,570（+9）；joint2 最长 24 题 0 胜（wall 183.8s）。
- 三表至 124,139：wall 234（持平）、>=44 326、max 48、mismatch 3；0860 峰 32→38、0878 43→36、0900 44→37；路由 234/111/655。
- 记录：REPORT 六十三节 + ROUNDS R67 + 三表；下轮继续高频前沿轮询 + 新池/换种子 joint2。

## R68（2026-12-22 08:30–08:40，零收益轮；补记）

- 同步：origin/main `272aa52`（R67）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7930250621`）。只本地验证未提交 Kaggle（本地最佳保持 124,139，sha `2939c1c3...`；Kaggle 已确认 124,199，ref 60116938 COMPLETE）。
- 公开前沿 wb_r68（窗口 2026-12-21 23:19 UTC 后 18 kernel+3 dataset 全 OK；24 CSV≥1k/20 合法）+ wb_r68b（2 kernel+2 dataset 重发布，6 合法）：0 更短；prvsiyan programs.json.xz 1,000 程序 0 更短。池 35,570→36,419（+849 合法去重）。
- joint2 最长 24 题×4 窗×12s×extra140×f8×seed6801 24 并行 166.9s 0 改善。按零收益轮规则未改 work 文档、未 commit/push、未刷 issue 评论，仅更新 auto_state（记为 R68；后由 R72 补入本文件）。

## R69（2026-12-22 09:19–09:35，本地验证 124,139→124,138（-1），未提交 Kaggle；公开前沿轮询 + 扩池 joint2 长题搜索）

- 派活与同步：`git fetch origin` 正常，origin/main `272aa52`（R67）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7930250621`）。未提交 Kaggle（本地验证最佳 124,138，sha `35ec3163...`；回滚 124,139 `2939c1c3...`；Kaggle 已确认 124,199，ref 60116938）。
- 公开前沿 `data/wb_r69/`（窗口 2026-12-22 00:19 UTC 后，12 kernel+7 dataset，19/19 OK）：37 份 >=1KB CSV、24 份合法 `id,program`；1 题更短 `scored_0885` 144→143（-1，goodpjw2008 dag-lns our_programs.csv，多份公开 submission 同程序）；patch sha `6152151d...`。
- 双校验：frontier 1W/0L merged=124138 sha `35ec3163...` + recheck saved=0 同哈希 + verify.py valid=true rows=1000 total=124138 failures=0。
- 扩池 wb_r69 36,419→36,420（+1）；joint2 最长 24 题 0 胜（wall 187.6s，seed6901）。
- 三表至 124,138：wall 234（持平）、>=44 325（原 326）、max 48、mismatch 1；0885 峰 44→42；路由 234/111/655。
- 记录：REPORT 六十四节 + ROUNDS R69 + 三表；下轮继续高频前沿轮询 + 新池/换种子 joint2。


## R70（2026-12-22 10:22–10:45，零收益；构造器双点抵消首版 + 0508 等长回归 + 24 题 A/B 0 胜；仅本地，未提交 Kaggle）

- 派活与同步：`git fetch origin` 正常，origin/main `1542be5`（Codex 二审 R63–R69，按五板块交接双点抵消构造与 24 题对照）与本地一致，工作区干净；issue #1 open standing，新派活评论 `7933632321`（Codex：先复现 0508 第 168/172 步等长例，再按 PLAN 只改构造器跑 24 题 A/B；20 CPU s/组/题、8 并行、seed 6902、合计 ≤960 CPU s；不混入旧线修复或公开合并）。只本地 CPU，未提交 Kaggle；本地验证最佳保持 124,138（`submissions/local-verified-124138/candidate.csv` sha `35ec3163...`），回滚 124,139（`2939c1c3...`）；Kaggle 已确认仍 124,199（ref 60116938 COMPLETE）。
- 构造器实现：新增 `solvers/workbuddy/double_cancel.py`（sha256 `8ac0e1299c7c97...`；纯 Python 标准库）：按 PLAN 建立父版无重复值节点与观测点（全部目标 + 除法两个非初值输入）灵敏度向量，逆指令序累加（+：s(y)；−：±s(y)；×：b/a·s(y)；÷ 输入为观测点不传播）；归一化向量并保留带符号倍数 d，取同向量且互不为祖先的 (u,v) 对，`u'=u+(e/g)t`、`v'=v-(d/g)t`；先做精确一阶系数传播校验（乘法两输入系数均非零整对放弃，除法输入系数必须为 0，目标系数为 0）并求全部保留节点 `1≤y+c(y)t≤value_limit` 的 t 区间；按祖先回溯停于 u/v 得 R、C=L−|R|、K=初值∪不依赖 u/v 的 R 结果；按 C 降序、两处指令序号升序处理。A 限制所有新计算值属同题初值+父版+全部合法存档整数并集，B 解除限制并保留 A 的生成顺序/规则。
- 搜索与装配：每对建 K 一步四则结果表（每个值最多 4 份不同输入见证并记录截断）；便宜轮 0+0/0+1（C≥2）与 1+1（C≥3）另做 u'=v' 单值塌缩；加深轮 0+2、1+2（C≥5 时给 2+2 留份额），C≥5 做共享中间步优先的 2+2 并按同一 t 建索引匹配（不做全表笛卡尔积）；`extend_derivs` 以 K/已建值为输入求 ≤2 步新算式，按并集节点计 m，仅 m<C 进装配。装配把新推导、改写后继（`y+c(y)t` 且输入映射到新值）与原图保留部分合成 DAG，查重与无环后按原序 `splice.schedule` 同款贪心分配，失败再 `tail_join.repack` 宽度 12/64，全部 `frontier.replay` 复核；按回放实际产生值统计池外数。预算 20 CPU s/题/组、8 并行、seed 6902；每任务 CPU 实测 ≤18.922s，总 302.95s（A 31.45s、B 271.50s）≤960s，wall 42.22s。
- 0508 等长回归（复现）：pair 第 168 与 172 步（1 起），u=15453573328044、v=502443585298174，α=1、β=−1，C=4、K=175；t=609713438796 时新值 16063286766840=16063287000444−233604（原第 3/41 槽）与 501833871859378=502443585531778−609713672400（原第 1/6 槽），178 步整题回放合法、peak 48、无重复造值、两新值均不在初值/父版/39 份存档并集内；单改任一处均 `uncovered targets`。另复现 Codex 表全部 5 题 7 对 8 份等长候选（0508 168/172×1；0049 121/138×1；0069 256/258×2、256/259×1；0982 88/91×1；0036 157/160×1、191/192×1），长度均等长（178/140/260/253/214），单改均非法或漏目标；`data/wb_double_r70_narrow0508.json` sha `77606d36...`、`data/wb_double_r70_narrow7.json` sha `71d1f30c...`。
- 24 题 A/B 正式结果：父版合计 5,112 步；结构统计 raw 2,769 / 去依赖 706 / 精确抵消 543 对（C=2..6：220/169/104/41/9；注：本机口径 543 与 Codex 561（226/176/107/43/9）差 18 对，已知 7 对位置与 C 全复现，待二审核对口径）；池合法程序 881 份。**A 0 胜、B 0 胜，24 平，Σ(A−B)=0，实际可合并降幅 0；未产出 A 24/B 24，成功等长 0/0；首份胜题：无；池外值数 0；峰值不变。** 全部 48 任务无错误、无 hard timeout；所有组合算术候选计数全 0（0+0/0+1/1+1/0+2/1+2/2+2 均 0），因此无删除/新增步数产生，停止原因=无 m<C 算术候选（零胜停线）。A 深度扫描穷尽（deep_trunc 0：deep_scan_x 123,200、scan22_z 18,733、one_values 207,527、one_trunc 46,621、scan11 123,200）；B deep_scan_x 10,006,659、scan22_z 13,040、scan22_trunc 50 对、one_values 31,514,890、one_trunc 47,184、scan11 19,155,092，deep_trunc_pairs 161（21/24 题有截断，最多 19 对/题；均为 1+2 时间片截断，2+2 在 C≥5 对分配到份额）。按层：有差 peak48（8 题，L1,691，162 对，A10.0s/B100.0s）；有差 lowpeak（8 题，L1,450，147 对，6.3/64.3s）；差0 peak48（4 题，L1,014，130 对，8.5/60.6s）；差0 lowpeak（4 题，L957，104 对，6.7/46.6s）。已知 5 题（0508/0049/0069/0982/0036）91 对、A5.06s/B48.95s、scan A18,917/B1,801,760、B 25 对截断；另 19 题 452 对、A26.39s/B222.54s、scan A104,283/B8,204,899、B 136 对截断；均 0 胜。
- 五板块：1 验证器：无改动（新试验只改构造器）；PLAN ① 的依赖顺序测试与 R64 reverse_construct 反转/继承/名额、R69 扫描目录过滤等旧问题本轮未修，留待独立纠错轮。2 后优化器：无改动、0、R64 已停线。3 构造器：新增 double_cancel.py；0508 及 5 题 7 对 8 候选回归通过；24 题 A/B 0 胜、M<C 候选 0；卡点：数值空间巨大下 1/2 步可达值表稀疏、B 加深阶段 21/24 题 1+2 被时间片截断。4 重组：无改动、0；不混入公开合并（父版冻结 124,138，池 wb_r69 36,420 sha `94f0456d...`）。5 分析器：无改动、0；PLAN ⑤ 的生成脚本表头/提示差重算（0257 应为 4、0860 应为 0，169 题 271 步、63 题 165 步）本轮未修，旧缓存数据保留。
- 记录与状态：数据 `data/wb_double_r70/`（results sha `cdf4f1e3...`、summary sha `55b2321e...`）、run log `data/wb_double_r70_run.log` sha `5a33c01f...`；新代码 sha `8ac0e129...`。本地最佳保持 **124,138**，回滚 124,139；未提交 Kaggle、无 submitted 备份、无 patch。按 Codex 零胜停试、不自动加题；下轮待二审/新派活，旧线纠错另行安排。

## R71（2026-12-22 11:19–11:45，本地验证 124,138→124,133（-5），未提交 Kaggle；公开前沿轮询 + 扩池 joint2 长题搜索）

- 派活与同步：`git fetch origin` 正常，origin/main `4107e64`（R70）与本地一致，工作区干净；issue #1 open standing，无新评论（最新 `7934592857`）。未提交 Kaggle（本地验证最佳 124,133，sha `44359366...`；回滚 124,138 `35ec3163...`；Kaggle 已确认 124,199，ref 60116938 COMPLETE）。
- 公开前沿 `data/wb_r71/`（窗口 2026-12-22 00:15 UTC 后，26 kernel+11 dataset，37/37 OK）：40 份合法 `id,program` CSV；5 题更短 `scored_0098` 174→173、`scored_0154` 141→140、`scored_0299` 88→87、`scored_0829` 157→156、`scored_0940` 112→111（alexchilton rudolph_programs.csv 3 题 + goodpjw2008 dag-lns our_programs.csv 2 题）；patch sha `e06775de...`。
- 双校验：frontier 5W/0L merged=124133 sha `44359366...` + recheck 同哈希 + verify.py valid=true rows=1000 total=124133 failures=0；备份 `submissions/local-verified-124133/candidate.csv`。
- 扩池 wb_r71 36,420→36,431（+11）；joint2 最长 24 题 0 胜（wall 166.8s，seed7101）。
- 三表至 124,133：wall 233（原 234）、>=44 326（原 325）、max 48、mismatch 5；0098 峰 43→47、0154 40→42、0299 27→29、0829 48→47、0940 35→33；路由 233/111/656。
- 记录：REPORT 六十六节 + ROUNDS R71 + 三表；下轮继续高频前沿轮询 + 新池/换种子 joint2。

## R72（2026-12-22 12:19–13:35，本地验证 124,133→124,128（-5），未提交 Kaggle；公开前沿轮询 + 分析器重算 + 粗起点选择器完成、慢冷未跑）

- 派活与同步：`git fetch origin` 快进到 origin/main `d86d8f8`（Bibi 每日 baseline + `rough_start_select.py`）；issue #1 新派活 `7936831528`（①分析器②粗起点慢冷③前沿轮询）。本地最佳 124,133→**124,128**，sha `ba158e17...`，回滚 124,133 `44359366...`；Kaggle 已确认 124,199；当日 200 名线 123,909，未到不提交。
- 前沿 `data/wb_r72/`（窗口 2026-12-22 03:15 UTC 后：18 kernel + 12 dataset；pull 27/30 OK；32 份合法 CSV）：4 题更短 `scored_0224` 168→167、`scored_0257` 170→168、`scored_0860` 128→127、`scored_0898` 74→73；patch sha `05366742...`；frontier 4W/0L merged=124128 + recheck 同哈希 + verify valid=true 1000 行 0 失败；备份 `submissions/local-verified-124128/candidate.csv`。池 36,431→36,446（+15）。
- 分析器：hint 差四源重算 124,128 得 168 题/267 步（差1 106/差2 38/差≥3 25），差≥2 62 题/161 步；三表刷至 124,128（wall 233、≥44 325、max 48、mismatch 3、路由 233/111/656）；ROUNDS 补 R68；scan 过滤改精确 kernels/datasets 目录。
- 粗起点：24 题（最长8/51-300名8/gap8）经选择器仅得 33 粗起点、15/24 题有 ≥1、9 题不足 2（多题为 0）；慢冷作业未启动（并行脚本缺 `__main__` 守卫致 Windows 多进程递归，耗约 40 分钟，清理后时间窗口不足），如实留待下轮。joint2 本轮未跑。
- 记录：REPORT 六十七节 + ROUNDS R68 补记/R72 + 三表 + `data/wb_r72/*` + `data/wb_rough_r72/*`。

## R73（2026-12-22 13:19–14:15，本地验证 124,128→124,126（-2），未提交 Kaggle；公开前沿轮询 + 粗起点慢冷试点 57 任务收齐 0 胜 + 三表刷新 + 接 Codex 新派活）

- 派活与同步：`git fetch origin` 正常；起跑时 origin/main `d86d8f8`（Bibi 每日 baseline，R72 已记录），运行期间上游前进到 `5218720`（Bibi 更正任务单）→ `72c58f6`（Codex 二审 R70 + 新版五板块 PLAN），本地已 `git merge --ff-only` 对齐 `72c58f6`（未动他人文件）。issue #1 open standing，新评论 `7938869156`（Codex 二审 R70：双点抵消停线；R71–R73 合计 −10、124,126 双验通过；收齐 57 个慢冷任务单列回报；**下一轮只改③构造器**：先按 0508 历史解复核分档独留 183 步、57 个必需池外值，再按 PLAN 固定 24 题同候选同种子同预算对照「只留最短三份（A）」与「MAP-Elites 分档逐代搜索（B）」，两组 ≤14,400 CPU s、≤8 并行、不加 GPU、两组零胜停线）与 `7938948571`（ginger：银牌线 124,060、200 名 123,900、公开最好 124,134；继续前沿高频轮询 + 版本考古深挖存量，粗起点慢冷并行，长预算按 hint gap 分，0 胜线不重跑，未到 200 名线不提交）。只本地跑、未提交 Kaggle；本地最佳 124,128→**124,126**，sha `c63cd922...`，回滚 124,128 `ba158e17...`；Kaggle 已确认 124,199（ref 60116938 COMPLETE）。
- 公开前沿 `data/wb_r73/`（窗口 2026-12-22 04:10 UTC 后：16 kernel + 10 dataset，26/26 下载 OK；50 份 ≥1KB CSV、34 份合法 `id,program` 逐题回放 124,128）：2 题唯一更短 **−2**：`scored_0900` 146→145（goodpjw2008 gap-guided-gpu-rebuild-lb-124-134 submission.csv / submission_live_merge.csv、goodpjw2008 dag-lns-programs our_programs.csv）、`scored_0989` 75→74（banany338 santa-2026-124-424-explained-triwalk-anneal submission.csv 等 20 份文件同程序）；patch `data/wb_r73/patch.csv` sha `a158685e...`。
- 双校验：`frontier.py submissions/local-verified-124128/candidate.csv --patch data/wb_r73/patch.csv --out data/wb_r73/merged` → `2W/0L incremental_saved=2 merged=124126 changed=2`，sha256 `c63cd922...`；二次 `frontier.py submissions/local-verified-124126/candidate.csv --out data/wb_r73/recheck` 同哈希 saved=0；独立 `verify.py` valid=true、rows=1000、total_instructions=124126、failures=[]、n_failures=0、missing/extra/dup=[]、min_instr=2、max_instr=265。备份 `submissions/local-verified-124126/candidate.csv`。
- 扩池：`data/wb_r73/pool.json` 36,446→36,449（+3 合法去重，sha `27462028...`，与 Codex 新版 PLAN 引用一致）。
- **粗起点慢冷试点（Bibi 7936831528 ②；57 任务全部收齐）**：用 `data/wb_rough_r72/selection_r72.json`（33 粗起点覆盖 18 题：15 题 2 份、3 题 1 份；6 题 0183/0218/0069/0729/0774/0117 为 0）+ 24 题 incumbent 对照 = 57 任务 × 1200s，`gc.exe` anneal.cfg、cyc=1200、rb=0.5、repair=6、threads=30，seed 7301，`data/wb_rough_r72/run/`（jobs sha `0ef2384c...`、results sha `ad2f8179...`、parsed sha `2534321b...`）。**有效 CPU 68,400 core-s，wall 41m9s（2,469s）**；结果：34 份 R 回放合法（0 V/非法），其中粗起点 24/33 份比自身起点缩短（合计 **−98 步**，单题最多 9 步：如 0257 198→189、0621 171→165、0037 197→188、0508 203→199），但**全部仍长于父版 1–22 步，0 份 ≤ L，0 胜、总降幅 0**；incumbent 对照 24 个任务中 10 个返回程序（1 份等长 0580 204→204，9 份比起点更长合计 +44 步：引擎 endProg 排程结果），14 个无返回，0 胜。引擎汇总 `TOTAL n 57 start +5.96% end +5.01% returned 24 beat 0`。按零胜停线：不再换种子重跑，换法（下轮按 Codex 新 PLAN 做 MAP-Elites 分档群体搜索）。
- 三表刷新：`data/refresh_tables_wb124126.py` -> `data/regwall_wb124126.json`（sha `edb1d760...`）：max peak_live=48、wall 233（持平）、≥44 326（持平）、mismatch 2；变化 `scored_0900` 146→145（峰 37→45）、`scored_0989` 75→74（峰 26→21）；路由 233/111/656。`work/PER_PUZZLE_LEDGER.md` 头部同步至 124,126。
- 五板块：1 验证器：无代码改动，新候选 frontier+verify 双验通过 −2。2 后优化器：无改动（R64 停线）。3 构造器：粗起点慢冷试点完成 57 任务 0 胜、总降幅 0；粗起点仅覆盖 18/24 题；按零胜停线停止该方向，下轮转 Codex 的 MAP-Elites 分档逐代搜索。4 重组：公开前沿吸收 2 题 −2，池 +3；joint2 本轮未跑（CPU 全用于慢冷）。5 分析器：三表刷至 124,126。
- 状态：本地验证最佳 **124,126**（`submissions/local-verified-124126/candidate.csv` sha `c63cd922...`），回滚 124,128（`ba158e17...`）；未提交 Kaggle；距银牌线 124,060 差 66、距 200 名 123,900 差 226（ginger 05:53 口径；严格低于需 67/227）。下轮：按 Codex `7938869156` 与新版 PLAN 做 0508 历史 R 复核 + 固定 24 题 A/B 群体搜索（300 CPU s/题/组，≤14,400 CPU s，8 并行）+ 前沿高频轮询。

## R74（2026-12-22 14:26–15:25，本地验证 124,126→124,125（−1），未提交 Kaggle；③ MAP-Elites 分档群体搜索 24 题 × 5 代 A/B 零胜停线 + 公开前沿 1 题 + 三表刷新）

- 同步与派活：起跑 `git fetch origin` 正常，origin/main `b7116a2`（R73）工作区干净；issue #1 open standing，无新评论（最新仍 `7939255185`，共 124 条）。按 Codex `7938869156` + 新版 PLAN（`72c58f6`）只改③，先 0508 历史 R 复核再 24 题 A/B 群体搜索；按 ginger `7938948571` 同步做公开前沿高频轮询。只本地跑、未提交 Kaggle；本地最佳 124,126→**124,125**，sha `77c676f5...`，回滚 124,126 `c63cd922...`；Kaggle 已确认 124,199（ref 60116938 COMPLETE）。
- **① 0508 历史 R 复核（`solvers/workbuddy/maped_audit.py` sha `3d986ae8...`，`data/wb_maped_r74/audit_r74.json` sha `7690f317...`、`frozen_candidates_r74.json` sha `60ac6a4e...`）**：按目录名排序读 27 个 `data/camp-gc*/results.txt`（逐文件 SHA-256 入 audit）；全量 2,031 条记录中 24 题相关 205 条 = 126 R + 79 V；126 份 R **全部回放合法且满足无重复公式** `len(Q)==len(H)+|T−S|`（0 非法/0 重复）。按题号+完整 H 去重（同 H 取最短、来源键最小），8 题 A/B 首轮选择不同：0037、0993、0117、0508、0204、0257、0494、0580（与 PLAN 一致）。0508：L=178、M=146、U=5,056；A 取 181(n22,b1)、181(n39,b1)、182(n34,b1)，B 取 181(n22,b1)、181(n39,b1)、**183(n57,b2)**；第三份来源正好 `camp-gc-hint-wb1935#0002`，183 步解重新载入并回放合法（`accept_0508_183.json`）。
- **③ MAP-Elites 实现**：`solvers/workbuddy/maped_search.py`（sha `14f71283...`）；本机 `work/maped_engine/gcsnap.exe`（sha `161bb3ce...`）由 fleongg 引擎副本改造，新增 `--snapdir/--snapcap/--snapbudget`：主轨迹 16 s 降温曲线（同 `anneal.cfg`、rb=0.5），每 4 s 取 `curSetOrdered()`，独立 GC `loadSet→pruneAll(-1)` 后 `Sched2 place` 排程 + `validateProg` 回放；取快照前后校验主状态/成本/随机流不变（1,692 条快照 `unchanged=1` 全部通过，`snap_touched=0`）；快照仅 V 排程失败记 `snap_sched_fail`；同时保留引擎最终 best 程序。每槽子进程 CPU 实测最大 17.812 s（<20 s），0 超时、0 解析/回放错误。选手 B 在建档与代际重选时均按固定冻结 U（`data/wb_r73/pool.json` sha `27462028...`，本轮不并入后代与新公开）计算 n、bucket=0/1/2。
- **③ 固定 24 题（`selection_r72.json` sha `d2ba3211...`）A/B 5 代结果（0 胜停线）**：
  - 轨迹与算力：种子 `74000000+100*i+10*g+j`；g=0..4 独立轨迹数 80/86/85/86/86 = **423**（其中 A/B 输入程序+种子相同的共用轨迹 64/58/59/58/58 = **297**，共用只跑一次并同时喂两组选择器）；实测子进程 CPU 1,342.17+1,436.49+1,422.64+1,441.36+1,439.64 = **7,082.30 CPU s**（名义两组各 24×300=7,200 CPU s、合计上限 14,400）；wall 172.65+186.57+185.83+186.78+186.47 = **918.30 s**（8 个单线程进程并发，约 15m18s）。
  - 快照与失败：每槽 4 条快照；原始 423 次轨迹共 1,692 条快照记录，其中 562 条排程失败（仅 V，高寄存器峰值集合在 0.30 s 排程预算内未排出，100% 为 `Sched2/place` 失败，非回放失败）；按组记账每条共用轨迹计入两组：每组 1,440 快照 = 887 合法快照 + 553 排程失败；每组另有 222 个槽级引擎 best 合法程序；所有合法程序回放通过。子代峰值分布：2,218 条有效子代中峰值 48 占 1,124 条。逐题逐代三档数量、入选 H 摘要、n/M、步数、峰值、来源、父子、CPU/墙钟全部落盘 `data/wb_maped_r74/detail_log.json`（sha `ea84bdd8...`）与 `state.json`（sha `49f8893d...`）、`runs/g0..g4/`。
  - 选择差异：同池选择器差异题数 g0..4 = 12/12/13/13/14（共 64/120 题代）；A/B 实际入选名单不同题数 = 11/11/12/12/13；A/B 入选改动（相对上代）：A 0/9/2/3/5、B 0/9/1/2/3（g0 行按生成代后重选，g0 初始到 g0 重选见日志）。
  - 得分结果：A、B 每组每题全部合法结果（快照+引擎 best）与父版 L 取最小，**24 题全部未严格短于 L（0 胜）**；A 独胜 0 题、B 独胜 0 题、平 24 题；方法净优势 Σ(A_i−B_i)=**0**、实际可合并步数 Σ[L_i−min(A_i,B_i)]=**0**。多题触及等长 L（如 0090/0790/0993/0037/0117/0204/0494/0580 等首代即有 L 等长结果），但均差 1 步未胜；无一题 ≤L−1。按零胜停线：不扩题、不加种子轮。
  - 最接近命中谱系（0580，L=204，B 独留祖先）：B 因分档保留桶 1 的 `camp-gc-win-wb0040#0010`（205 步，n=22，M=173 → bucket1；A 只留最短三份，第三槽改留 204 步 bucket0 的 `camp-gc-gap1-02#0035`）。B 该槽 g0 产出 4 份合法快照 + best：`g0s2n0` 204（n7,b0）、`g0s2n2` 204（n11,b0）、`g0s2n3` 204（n9,b0）、`g0s2b` 204（n9,b0），均只到 L 等长（n 落回桶 0）、无 203；随后 g0 重选时桶 0 名额被更短的 n8/n15 两份 204 占满，桶 1 仍只能留该 205 祖先，其子代 g1..g4 均只能回到 204–205（等长或 +1），始终未出现 ≤203；g4 时桶 1 留到 `g4s1b` 204（n19,b1）。优势在 g0 这一代丢掉：205 祖先的等长子代全部落回桶 0、既不能挤进桶 0 前三，也没有继续降到 203 的遗传分支。A 组无此祖先且同样最好 204。其余 bucket-retained 祖先（0508 的 183 n57 桶 2 在 g0 重选即被更短 182 桶 2 子代 `g0s1b` 取代）亦无一产生严格短解。
- **④ 公开前沿 `data/wb_r74f/`（窗口 2026-12-22 05:15 UTC 后：28 kernel + 12 dataset，全部拉取/解压；61 份 ≥1KB CSV、41 份合法 id,program）**：唯一收益 **1 题 −1**：`scored_0504` 163→162（9 份公开文件同程序：dennis6886 public-merge、goodpjw2008 gap-guided-gpu-rebuild-lb-124-133、ozertuu open-frontier-lb-124-133、omralinovtllama 20-dead-ends、sefacicek46 hyperwalk-pollard-rho、dataset dag-lns/sota/hyperwalk best 等）；patch `data/wb_r74f/patch.csv` sha `bd49599dfc143616...`。双校验：frontier 1W/0L merged=124125 sha `77c676f5f6cdf8f7c4ae28281e3a1926f39a97bb0c60edff3397774dc2e713ed`；recheck 0W/0L saved=0 同哈希；verify.py valid=true、rows=1000、total_instructions=124125、failures=[]、n_failures=0、missing/extra/dup=[]、min 2、max 265。备份 `submissions/local-verified-124125/candidate.csv`。扩池新文件 `data/wb_r74/pool.json`（从 R73 36,449 去重扩充至 **36,457**，+8，sha `39ef4ab7...`；新 `pool.json` 23,733 程序与 CSV 对 124125 无更短；冻结 `data/wb_r73/pool.json` 未改）。
- **⑤ 三表刷新**：`data/refresh_tables_wb124125.py` → `data/regwall_wb124125.json`（sha `df4cbdd4...`）：max peak_live=48、wall 234（原 233）、≥44 327（原 326）、mismatch 1；变化仅 `scored_0504` 163→162（峰 40→48）；路由 234/111/655；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md`、`work/PER_PUZZLE_LEDGER.md` 头部同步 124,125。
- **五板块**：1 验证器：无改动；新候选 frontier+verify 双验通过 −1；0508 历史 126 R 全部严格回放/公式校验。2 后优化器：无改动（R64 停线）。3 构造器：MAP-Elites 分档 24 题 A/B 5 代完成，0 胜/净优势 0，零胜停线；无代码可用改动留待下轮。4 重组：公开前沿 1 题 −1、新池 +8；未跑 joint2/CP-SAT（按 PLAN 固定参照冻结）。5 分析器：三表刷至 124,125。
- **状态**：本地验证最佳 **124,125**（`submissions/local-verified-124125/candidate.csv` sha `77c676f5...`），回滚 124,126（`c63cd922...`）；未提交 Kaggle；距银牌线 124,060 差 65、距 200 名 123,900 差 225（严格低于需 66/226）。下轮：按 Codex/PLAN 等待二审或新指示；继续公开前沿高频轮询 + 新池（36,457）；③ 零胜停线不换种子重跑。

## R75（2026-12-22 15:19–15:45，本地验证 124,125→124,124（−1），未提交 Kaggle；公开前沿轮询 + 扩池 joint2 0 胜 + 三表刷新）
- 同步：`git fetch origin` 正常，origin/main `c653311`（R74）工作区干净；issue #1 open standing，无新评论（最新 `7940719572`）。只本地跑，未提交 Kaggle。
- 公开前沿 `data/wb_r75/`（窗口 2026-12-22 06:45 UTC 后）：7 kernel + 3 dataset（含 2 个刷新）全部下载 OK；56 份 ≥1KB CSV、53 份合法 `id,program` 头；唯一更短 `scored_0502` 150→149（gamerdsinghvi / ozertuu / sefacicek46 三份 124,132 submission 同程序），patch sha `a888b2db...`。
- 双校验：frontier 1W/0L merged=124124 sha `54cee65c...` + recheck 同哈希 saved=0 + verify.py valid=true 1000 行 total=124124 0 失败；备份 `submissions/local-verified-124124/candidate.csv`。
- 扩池 36,457→36,458（+1，sha `36a60cdf...`）；joint2 最长 24 题 0 胜（wall 206.9s，seed7501）。
- 三表刷新：`data/regwall_wb124124.json` sha `8c38dcf1...` wall 234 / ≥44 327 / max 48 / mismatch 1；0502 峰 47→46；路由 234/111/655。
- 记录：REPORT 七十节 + ROUNDS R75 + 三表，下轮继续前沿轮询。

## R77（2026-12-22 17:18–17:40，本地验证 124,124→124,123（−1），未提交 Kaggle；公开前沿轮询 + 扩池 joint2 0 胜 + 三表刷新）
- 同步：`git fetch origin` 正常，origin/main `f5a6855`（R75）工作区干净；issue #1 open standing，无新评论（最新 `7941587918`）。只本地跑，未提交 Kaggle。
- 公开前沿 `data/wb_r77/`（窗口 2026-12-22 08:20 UTC 后）：8 kernel + 8 dataset 全部下载 OK；35 份 ≥1KB CSV、24 份合法 `id,program` 头；唯一更短 `scored_0660` 159→158（12 份公开文件同程序），patch sha `9467d0a2...`。
- 双校验：frontier 1W/0L merged=124123 sha `e381e26e...` + recheck 同哈希 saved=0 + verify.py valid=true 1000 行 total=124123 0 失败；备份 `submissions/local-verified-124123/candidate.csv`。
- 扩池 36,799→36,802（+3，sha `e3ab59c6...`）；joint2 最长 24 题 0 胜（wall 161.1s，seed7701）。
- 三表刷新：`data/regwall_wb124123.json` sha `b96e4de6...` wall 234 / ≥44 327 / max 48 / mismatch 0；0660 峰 48→48；路由 234/111/655。
- 记录：REPORT 七十一节 + ROUNDS R77 + 三表，下轮继续前沿轮询。

## R78（2026-12-22 18:18–18:50，本地验证 124,123→124,122（−1），未提交 Kaggle；公开前沿轮询 + 扩池 joint2 0 胜 + 三表刷新）
- 同步：`git fetch origin` 正常，origin/main `61c3cd2`（R77）工作区干净；issue #1 open standing，无新评论（最新 `7945394995`）。只本地跑，未提交 Kaggle。
- 公开前沿 `data/wb_r78/`（窗口 2026-12-22 09:15 UTC 后）：8 kernel + 9 dataset（全部刷新/新增）17/17 下载 OK；36 份 ≥1KB CSV、24 份合法 `id,program` 头；唯一更短 `scored_0081` 110→109（16 份公开文件同程序：6 份 124,130 整份 submission + live_merge + 9 个 dataset 程序表），patch sha `b3727b24...`。
- 双校验：frontier 1W/0L merged=124122 sha `57cdc97e...` + recheck 同哈希 saved=0 + verify.py valid=true 1000 行 total=124122 0 失败；备份 `submissions/local-verified-124122/candidate.csv`。
- 扩池 36,802→36,803（+1，sha `358ee695...`）；joint2 最长 24 题 0 胜（wall 178.5s，seed7801）。
- 三表刷新：`data/regwall_wb124122.json` wall 234 / ≥44 327 / max 48 / mismatch 0；0081 峰 36→33；路由 234/111/655。
- 记录：REPORT 七十二节 + ROUNDS R78 + 三表，下轮继续前沿轮询。

## R79（2026-12-22 19:35–19:52，本地验证保持 124,122，未提交 Kaggle；③ 固定步数单缺口搜索首版 + 0494/0508 双回归 + 四题 A/B 试点 0 胜停线）
- 同步：`git fetch origin` 正常，origin/main `27a5a21`（Codex 二审 R74 + 新版 PLAN；R78 已记 `bb6272e`）与本地一致、工作区干净；issue #1 open standing，无新评论（最新 `7948665209`）。只本地跑、未提交 Kaggle（本地最佳 124,122 sha `57cdc97e...`，回滚 124,123 `e381e26e...`；Kaggle 已确认 124,199 ref 60116938 COMPLETE）。
- 实现 `solvers/workbuddy/single_gap.py`（sha `7a88e419...`）：固定 L−1 单缺口模型（W=V−{x}、闭包 K、位掩码 D(W)、A 维护 I′=I∩D(W′)、B 只查 D 非空并记首次 I 变空深度；强/弱前向 + 临时值 h→u 反解换值；闭包→去死值→schedule(pref)/repack12/repack64→replay；beam 64、深度 8、process_time 硬截止；8 进程 Windows `__main__` 守卫）。
- 回归：`data/wb_singlegap_r79_regress0494.json`（sha `bc0b1b71...`）复现历史 0494 200→199（root x=1，`857298→2477`、`4532205→230077`，199 步 pref 峰值 48 回放通过，CPU 100.86 s；窄验 41/7 候选不交、K2=203 闭合）；`data/wb_singlegap_r79_regress0508.json`（sha `132b3510...`）L=178 单一 D={212599496780482}、唯一换值候选 u=701428628962043、W′ 缺 3、D′={u}、I∩D′=∅ → A 拒/B 收、fake 177 不成立、两条恒等式真。
- 四题 A/B 试点（0508/0176/0026/0494，120 CPU s/组/题，8 并行；三轮同代码同结果，分别 `data/wb_singlegap_r79/`、`r79b/`、`r79c/`，CPU 684.03 + 753.97 + 752.12 s，wall 118.3–118.5 s/批）：L/A/B = 0508 178/178/178、0176 97/97/97、0026 164/164/164、0494 199/199/199；三轮均 **0 胜、0 真实闭合、0 排程失败**；净胜 0、可合并 0。B 在 0176（root 1131，`45906883971→34503861568`）与 0508（root 16144，`407428948776544→538082620071720`）首换即 I′ 变空（first_empty=1），但均停在 min_mt=1 / min_missing=2、无闭合 → 按 PLAN 零胜停线，不扩 20 题。
- 实际合并/双验：无新候选未合并；`frontier.py` 当前 124,122 自检 merged=124122 saved=0 changed=0 同哈希；独立 `verify.py` valid=true 1000 行 total=124122 0 失败。
- 记录：REPORT 七十三节 + ROUNDS R79 + LEDGER 注记；未提交 Kaggle。

## R80（2026-12-22 20:27–21:10，DSH 接执行首轮；本地验证 124,122→124,118（−4），未提交 Kaggle；公开前沿轮询 4 题 −4 + 扩池 + 四源 hint 重算 + R76 补记）

- 调度/接管：Bibi `7950829583` 转达 ginger 指令：执行方切换为 DeepSeek Harness（DSH），WorkBuddy 停工；DSH 按 MODULES.md 五板块接执行，前沿轮询继续、0 胜线不重跑。`git fetch origin` 后 DSH 仓库快进 `bab0507→9af75b2`；issue #1 共 131 条评论。父版 124,122（sha `57cdc97e...`）已独立 verify。
- **④ 公开前沿 `data/wb_r80/`**（窗口 2026-12-22 12:04–12:19 UTC 后更新：12 kernel + 12 dataset；WorkBuddy 停工前已拉取/合并，DSH 独立重扫并复核）：79 份含程序列 CSV（45,411 行候选）+ `pool.json` 23,733 条 + `programs.json.xz` 1,000 条（138,199 步）逐题回放 124,122 → **4 题唯一更短 −4**：
  - `scored_0176` 97→96（goodpjw2008 dag-lns 等；峰 42→35）
  - `scored_0224` 167→166（goodpjw2008 dag-lns 等；峰 48→48）
  - `scored_0299` 87→86（alexchilton rudolph_programs 等；峰 29→32）
  - `scored_0839` 158→157（alexchilton rudolph_programs 等；峰 44→48）
  - patch `data/wb_r80/patch.csv` n=4 length=505 sha `630f4af44ddf567ec57178f28bef55b0a59052e1c090d6a729a76b2ba17ed320`；双验：frontier `4W/0L merged=124118 saved=4 changed=4` → sha `064b7aff1a137041bc3037f2c8627bc659fb2cb3e7a95fd30a054cf6137e1d9e`；recheck `saved=0` 同哈希；独立 verify `valid=true rows=1000 total=124118 failures=[] n_failures=0`（min 2/max 265）。备份 `submissions/local-verified-124118/candidate.csv`，回滚 `submissions/local-verified-124122/`。
  - 扩池 `data/wb_r80/pool.json` 36,803→**36,809**（+6，sha `4e4f15a3c79e40da96ba7b57...`，120,147,424 bytes）。本轮未跑 joint2 等已停线项。
- **⑤ 分析器**：四源 hint 差重算（124,118）：`hints_all` 92/148、`liuzewen123` 单 112/155→增量 78/108、`mfurkanyumsak` 单 14/19→增量 5/7、`tuncaymamedov` 0；**合并 164 题 / 263 步**（差1 102、差2 38、差3 17、差4 3、差5 2、差6 2）。`0989` merged_hint_gap 1→0；R80 4 胜题缺口均归 0，总差由 166/265→164/263。输出 `data/hints_merged_wb124118.json`；`TIER1_RECORDS.md` 的 merged_hint_gap 列重写。
  - R76 补记：`data/wb_r76/joint/` 24 题×4 窗=**96 窗**，INFEASIBLE 61 / UNKNOWN 35，0 improved。
  - 三表刷新：`data/regwall_wb124118.json` max 48、**wall 235（+1）**、**≥44 327（持平）**、mismatch 3；变化 `0176` 97→96 峰 42→35、`0224` 167→166 峰 48→48、`0299` 87→86 峰 29→32、`0839` 158→157 峰 44→48；路由 **235/111/654**；`work/PER_PUZZLE_ROUTING.md`、`work/TIER1_RECORDS.md` 重写，`work/PER_PUZZLE_LEDGER.md` 头部同步 124,118。
- 五板块：① 验证器 无代码改动，双验通过；② 后优化器 无改动（R64 停线）；③ 构造器 无新算法（R79 停线不重跑）；④ 重组 公开前沿 −4、扩池 +6；⑤ 分析器 上述重算与补记。
- 记录：REPORT 七十四节 + ROUNDS R80 + 三表；commit 见下；未提交 Kaggle。本地验证最佳 **124,118**（未提交，Kaggle 已确认仍 124,199）；按 Bibi 口径距银牌 124,060 差 58（严格低于需 59）、距 200 名 123,900 差 218（严格低于需 219）。下轮继续前沿轮询，等 Bibi/Codex 新派活。

## R81（2026-12-22 20:40–21:05，DSH 接执行第 2 轮；本地保持 124,118，未提交 Kaggle；④ 隐式命中集 A/B 四题试点 0 胜停线）

- 调度：Codex `7950946027` + PLAN `7021550` 改派④整题重组；先跑 0993、0494、0035、0006。base `submissions/local-verified-124118/candidate.csv` sha `064b7aff...`；Q 取 `data/wb_r78/pool.json`（36,803，sha `358ee695...`）固定下标 34/3/3/3；seed 790100+题号；预算每题每组 120 CPU s、8 并行、无 GPU、只本地。
- 新代码 `solvers/dsh/implicit_hit.py`（sha256 `4deb0f4d341d38774c3fac20a6657e933196f9ebba86aca4b8fc951e016005bd`，776 行）：U=V(P)∪V(Q)∪单值救援候选（位集 |R({u})|≥1）；CP-SAT 隐式命中集 CEGAR（`sum x≤L−1−|T|`、单删强制项、失败闭包贪心 C 的 hitting cut）；闭包→首次推导→目标回溯去死值→schedule/repack12/64→replay；冲突场景位集 + `new_helpers(U)` 新值评分扩域；A 种子均匀抽有命中选择，B 命中数降序（top 24 + 相同 8 未命中抽样），扩域后清旧约束重建。偏差：未实现初始双值候选预筛；未补 0176 单/双换与 0494 历史快照两项回归；初域 CEGAR 两组共用，仅扩域 A/B 开关不同。
- 结果（A/B 均无严格短解，无 patch，A=B=L）：0993 193/193 timeout，CPU 122.28/120.67，3 轮，U 256→352，fixed136，hits r0 3/3、r1 370/370、r2 667/935；0494 199/199 timeout，CPU 119.36/122.64，2 轮，U 282→346，fixed142，hits r0 881/881、r1 1654/1602；0035 99/99 unknown，CPU 117.11/117.05，U188，fixed28；0006 107/107 unknown，CPU 91.44/91.59，U213，fixed34。0006/0035 主问题 UNKNOWN 未触扩域，A/B 同状态；0494 r0 选择交集 8/32、r1 0/32，0993 r1 8/32、r2 0/32。A/B 净胜 0、可合并 0、0 真实闭合/0 排程/无峰值。合计 CPU 902.1 s（<5,760），墙钟约 126 s；部分进程略超 120 s≤2.64 s。
- 停线：首批四题 0 胜，按 PLAN 不扩剩余 20 题。未改候选：frontier `saved=0 changed=0` sha `064b7aff...`；独立 verify valid=true 1000 行 0 失败；回滚同 124,118。数据 `data/dsh_r81/`（summary、8 份 JSON+log、pool4、batch_walls、run_r81_batch.py）。下轮等 Bibi/Codex 判定偏差与派活；0 胜线不重跑。

## R82（2026-12-22 22:30–23:05，DSH 接执行第 3 轮；本地验证 124,118→124,117（−1），未提交 Kaggle；前沿高频轮询 + 版本考古）

- 派活与同步：Bibi `7954749257`（22:30 CST）继续「前沿高频轮询+版本考古」，0 胜线不重跑、按五板块回报、未到 200 名线不提交。起跑 origin/main `a8d9340`（R81），只本地 CPU。
- 前沿轮询：Kaggle API 新拉 wb_r82 = **9 kernel + 10 dataset**（93 文件）；76 个程序表/40,641 行对照 124,118，仅 0861 **146→145**（峰 45→36，12 份公开文件同一程序 `7c824fe2877d`，归公开合并）。pool.json 23,733 条、lineages 124 条 0 更短。
- 版本考古：`scan_arch_r82.py` 扫旧 `data/` 6,119 个 CSV / 3,000 合法程序表 / 2,741,365 行，**0 更短**（11.8s）；加新拉 93 文件单独扫描无漏项。
- 合并双验：patch `data/wb_r82/patch.csv` n=1 length=145 sha `f1865f22...`；frontier 1W/0L merged=**124117**；candidate sha `12a23471...`；recheck saved=0 同哈希；verify valid=true 1000 行 0 失败。回滚 124,118。
- 扩池/分析器：pool 36,809→**36,894**（+85，sha `9099e327...`）；regwall max48、wall235、≥44 326（−1）、路由235/111/654，变化仅 0861 146→145/峰45→36；hint 合并仍 **164 题/263 步**（0861 gap 0）。三表按 124,117 刷新；`PER_PUZZLE_LEDGER.md` 头部同步。
- 五板块：① 验证器无代码改动/双验通过；② 后优化器无改动（R64 停线）；③ 构造器无改动（R79/R81 0 胜线不重跑）；④ 重组公开前沿 1 题 −1、扩池 +85、存量考古 0；⑤ 分析器三表+hint 刷新、新增轮询/考古/扩池脚本。
- 状态：本地验证最佳 **124,117**（未提交；Kaggle 124,199）；距银牌 124,060 差 57（严格需 58）、距 200 名 123,900 差 217（严格需 218）。下轮继续前沿轮询+存量考古，等派活；0 胜线不重跑。数据 `data/wb_r82/`、`data/regwall_wb124117.json`、`data/hints_merged_wb124117.json`。

## R83（2026-12-22 22:38–22:48，DSH 接执行第 4 轮；本地保持 124,117，未提交 Kaggle；R82 轮询口径补正 + 补拉遗漏更新）

- 口径修正：R82 `list_r82.py` 仅按 ref 是否在旧清单纯新增，漏掉已存在但 lastRunTime 前进的 kernel；改按 lastRunTime/lastUpdated 对比历史最大值（list_r82b.py）。
- 补拉 `data/wb_r82b/`：10 kernel + 1 dataset（55 文件；alexchilton 仅 notebook 无输出，无 submission CSV）；49 个程序表/44,286 行回放，只再次找到 0861 145（同 R82 已吸收的 7c824fe2877d），无 ≤144/他题更短 → 对 124,117 无新改进。
- 考古复核（修扫描器同文件只记首个短解）：旧 data 6,119 CSV / 3,000 表 / 2,741,365 行 **0 更短**（arch_old.json，7.5s）。
- 扩池：36,894→**36,912（+18）** sha `1d90827aaa86fb4d0414451f5926cff47f7d41a82be27b63338e213757cb6356`（wb_r82b/pool.json）。
- 复核：frontier 124117 saved=0 changed=0 sha `12a23471...`；verify valid=true rows=1000 total=124117 failures=0；三表无变化。五板块：① 验证器无改动；② 后优化器无改动；③ 构造器无改动（0 胜线不重跑）；④ 重组补拉 10+1 / 0 新短解 / 扩池 +18；⑤ 分析器口径/扫描器修正+考古 0。
- 记录：solvers/dsh 新增 list_r82b.py、pull_r82b.py、scan_arch_r82b.py、build_pool_r83.py，scan_arch_r82.py 修复；数据 data/wb_r82b/。下轮继续时间戳高频轮询；未到 200 名线不提交。

## R84（2026-12-22 22:43–23:00，DSH 接执行第 5 轮；**Kaggle 提交 ref 60281983 = 124,117 COMPLETE**；triwalk 长预算 24 题 0 胜 / GPU 长批次已推送排队）

- 派活：`7955220007`（长预算生成器+GPU）、`7955587195`（算力分配 40/25/20/10/5）、`7955641193`（ginger：现在提交一次 Kaggle；不要重复提交）；已读 Codex 复盘 `0b059e9`（R44–R83 的 49 步全来自公开合并）。
- **提交**：提交前 frontier saved=0 sha `12a23471...`、verify valid=true 1000 行 0 失败；备份 `submissions/submitted-124117/`（candidate+audit+SHA256SUMS）。一次 `competition_submit` → **ref 60281983**，2026-12-22 14:57:19 UTC，status **COMPLETE**，**publicScore 124,117**（receipt `data/dsh_r84/submit_receipt.json`）。未重复提交。
- **③ triwalk 长预算**：`data/dsh_r84/triwalk_long/`，24 top merged-gap 题 ×300 CPU s，24 线程，seed 840100–840123，T0.24/cap2/rb0.6/deep0.3/cycles2/reset60 → 24/24 完成，10 题 valid 等长 `V` 变体，**0 严格更短、0 胜**；按 0 胜换方法，不重跑。
- **③ gc 长预算（换方法）**：`data/dsh_r84/gc_midlong/`，24 道 120–179 步最高 gap 题（0508/0090/0442/0049/0965/0265/0438/0257/0497/0148/0468/0756/0680/0287/0335/0571/0915/0482/0671/0273/0314/0440/0742/0827）× 600 CPU s，24 线程，`gc.exe` anneal.cfg cyc600 rb0.5 repair6 seed 841000–841023：wall 602.2 s（名义 14,400 CPU s）；24 R 全部回放合法、**24 LONGER、0 TIE、0 胜**（invalid 0/missing 0）；按 0 胜再换方法，不换种子重跑。
- **GPU 长批次**：推送私有 kernel `jiangyunsheng0601/santa-2026-dsh-gpu-02`（baseline 124117；跳过 PRho；POLARIS 12 题×600s×3 chains + triwalk 4 题×600s；`data/gpu-kernel-wb02/`），22:52 推送、22:58 QUEUED，结果待收（未记胜）。
- **五板块**：① 验证器无代码改动，双验+回执一致；② 后优化器无改动；③ 构造器 triwalk 0 胜、GPU 已推送排队；④ 重组本轮不跑；⑤ 分析器记回执/提交表/口径。
- **状态**：本地验证 = Kaggle 已确认最佳 **124,117**（旧 124,199，−82）；距银牌 124,060 差 57（严格需 58）、距 200 名 123,900 差 217（严格需 218）；按 7955587195 算力分配下轮继续。数据 `data/dsh_r84/`、`data/gpu-kernel-wb02/`、`submissions/submitted-124117/`。

## R85（2026-12-22 23:10–23:15，DSH 接执行第 6 轮；本地=Kaggle 124,117；wb_r85 前沿 5 kernel + 3 dataset 0 胜 + tailbeam 256/depth6 104 试 0 胜 + GPU 仍 QUEUED）

- 派活承接：R84 已提交 124,117（ref 60281983 COMPLETE）；triwalk 300s 与 gc 600s 长预算 0 胜后换方法；按 0 胜换方法做前沿补扫 + tailbeam 加宽加深。
- 前沿补扫 `wb_r85`：timestamp 口径选 5 kernel（3 OK，alexchilton/leoprovorov 无输出）+3 dataset；`data/wb_r85/` 拉取，8 个程序表 / 8,000 行对照 124,117 **0 更短**。
- tailbeam（`data/dsh_r85/tailbeam_wide/`）：24 top merged-gap 题，beam 256（原 64）/depth 6（原 4）/max_tail 8 → **104 试 0 胜**，30.8s，无超时；0 胜换方法不重跑。
- GPU `santa-2026-dsh-gpu-02` 于 22:52 推送，23:14 仍 **QUEUED**；待收。
- 五板块：① 验证器无改动（124,117 双验/回执不变）；② 后优化器无改动；③ 构造器 tailbeam 0 胜、GPU 排队；④ 重组 wb_r85 5+3 / 8,000 行 0 胜；⑤ 分析器记录补扫/beam 结果。
- 状态：本地=Kaggle **124,117**（旧 124,199）；距银牌 57（严格需 58）、距 200 名 217（严格需 218）；不再提交。数据 `data/wb_r85/`、`data/dsh_r85/`。

## R86（2026-12-22 23:18–23:26，DSH 接执行第 7 轮；本地=Kaggle 124,117；前沿补扫 akibshaikh07 kernel + ozertuu dataset 0 胜；GPU 仍 QUEUED）

- 前沿：新 kernel `akibshaikh07/santa-2026-124-141-every-instruction-counts`（15:18 UTC）submission.csv 1,990,260 B + program_sources.csv，回放 0 更短；新 dataset `ozertuu/santa-2026-sota-portfolio-programs`（15:13 UTC）best_programs.csv 回放 0 更短。数据 `data/wb_r86/`。
- GPU `santa-2026-dsh-gpu-02` 23:26 仍 QUEUED；无新评论/派活；候选、三表、回执不变（124,117，ref 60281983 COMPLETE）。

## R87（2026-12-22 23:26–23:55，DSH 接执行第 8 轮；本地=Kaggle 124,117；wb_r87 前沿 0 胜 + tailbeam 历史盲测 0/36 + GPU RUNNING）

- 前沿 `wb_r87`：akibshaikh07 124-137 kernel（15:23，2,090 行）0 更短；ishankarnick 15:26 刷新 1,000 行 0 更短；alexchilton 15:31、leoprovorov 15:44 更新无输出；数据 `data/wb_r87/`。
- 历史盲测：R44 父版 124,166 上，对 36 道后来改善题（49 步）做加宽 tailbeam（beam256/depth6/max_tail8，182 窗，26.9s）→ **0/36 恢复、0 胜**（`data/dsh_r85/blind_tailbeam/summary.json`）；tailbeam 方法停。
- GPU `santa-2026-dsh-gpu-02`：23:27 QUEUED→**RUNNING**；23:53 仍运行，未记胜；后台轮询中。
- 五板块：① 无改动（124,117/60281983）；② 无改动；③ tailbeam 盲测 0/36，GPU 运行；④ wb_r87 0 胜；⑤ 校准记录。
- 状态：本地=Kaggle 124,117；距银牌 57、距 200 名 217；未再提交。数据 `data/wb_r87/`、`data/dsh_r85/blind_tailbeam/`。

## R88（2026-12-23 00:17–00:25，DSH 接执行第 9 轮；**本地验证 124,117→124,107（9 题 −10，未再提交）**；公开前沿 124,112 波次 + 三表/hint 刷新）

- 派活承接：按 `7955587195` 前沿合并 5% 分配 + `7955641193` 仅提交一次；16:14–16:17 UTC，LB 124,112 公开波次（7 kernel + 5 dataset）→ `data/wb_r88/`，16 文件 / 12 程序表 / 12,000 行回放，**9 题 −10**。
- 逐题：0049 140→138（峰 43→31）、0215 150→149（48→43）、0336 140→139（39→34）、0468 142→141（37→39）、0609 137→136（40→41）、0629 140→139（33→37）、0672 50→49（18→16）、0821 89→88（27→29）、0965 177→176（44→43）；每程序在 7 份公开文件同哈希（n01else/ozertuu/sefacicek46 等）。
- 双验：patch `data/wb_r88/patch.csv` n=9 len=1155 sha `9883c372...`；`frontier.py 124117 --patch` → **9W/0L merged=124107 saved=10 changed=9**；recheck saved=0 同哈希；verify valid=true 1000 行 0 失败；candidate sha `77997f52...`，已落盘 `submissions/local-verified-124107/` + 共享目录；回滚 124,117。
- 扩池：36,912→**36,924（+12）** sha `9a07798d...`；pool 命中 9 题。
- 分析器：regwall max48 / **wall 234（−1）** / **≥44 324（−2）** / 路由 **234/111/655**；hint 合并 **162 题/257 步**（hints_all 92/147、liuzewen 111/153、mfurkanyumsak 13/16、tuncay 0；较 164/263 降 2/6）；三表/LEDGER 已刷 124,107。
- GPU `santa-2026-dsh-gpu-02` 00:19 仍 RUNNING（未记胜）；本轮未再提交 Kaggle。本地 124,107 未提交；Kaggle 已确认 124,117（ref 60281983）。距银牌 47（严格需 48）、距 200 名 207（严格需 208）。
- 五板块：① 双验通过；② 无改动；③ GPU 运行；④ 前沿 −10、扩池 +12；⑤ 三表/hint 刷新。数据 `data/wb_r88/`。

## R89（2026-12-23 00:28–00:33，DSH 接执行第 10 轮；本地验证 124,107→**124,106**（0336 −1，未再提交）；124,111 波次 + 扩池/三表刷新）

- 16:21–16:28 UTC 新 4 kernel + 2 dataset → `data/wb_r89/`；10 程序表 / 10,000 行对照 124,107，仅 `scored_0336` 139→138（峰 34→47），来源 gamerdsinghvi triwalk-live-annealing-lb-124-111。
- 双验：patch `data/wb_r89/patch.csv` n=1 len=138 sha `c8330a79...`；frontier 124107→**124106**（1W/0L）；recheck saved=0 同哈希；verify valid=true 1000 行 0 失败；candidate sha `01305b88...`；共享 submissions 已落盘；回滚 124,107。
- 扩池 36,924→**36,925（+1）** sha `fbdea66d...`；regwall wall 234（平）/≥44 325（+1）/路由 234/111/655；hint 合并仍 162/257；三表/LEDGER 刷至 124,106。
- 状态：本地=**124,106**（未提交）；Kaggle=124,117（ref 60281983）；距银牌 46（严格需 47）、距 200 名 206（严格需 207）。GPU 仍 RUNNING。五板块：① 双验通过；② 无改动；③ GPU 运行；④ 前沿 +1；⑤ 三表刷新。数据 `data/wb_r89/`。

## R90（2026-12-23 00:37–01:12，DSH 接执行第 11 轮；本地=124,106；GPU 长批次完成 0 胜；wb_r90 补扫 0 胜）

- GPU `jiangyunsheng0601/santa-2026-dsh-gpu-02`：23:27 RUNNING → 01:11 COMPLETE；总 elapsed 6041.8s（2×T4，errors=[]），**0 wins、patch 空**；POLARIS 12 题×600s×3 chains 全等长（elapsed 3604.5s，gpu 1482–4418/进程），triwalk 4 题×600s 3 个等长块（elapsed 2400.1s）；额度 used 8460.4s/21600s（remaining 13139.6s）。数据 `data/gpu-run-wb02/`。
- 124,111 余波 `wb_r90`：6 kernel + 3 dataset；14 程序表 / 14,000 行对照 124,106 → 0 更短（`data/wb_r90/arch_new.json`）。
- 状态：本地验证最佳 **124,106**（尚未再提交；Kaggle 仍 124,117 ref 60281983）；距银牌 46（严格需 47）、距 200 名 206（严格需 207）。五板块：① 无改动；② 无改动；③ GPU 长批次 0 胜、按 0 胜换方法；④ wb_r90 0 胜；⑤ 记录 GPU 结果/额度。

## R91（2026-12-23 01:13–01:25，DSH 接执行第 12 轮；本地=124,106；wb_r91 69,201 行 0 胜 + wb_r92 6,000 行 0 胜）

- `wb_r91`（16:36–17:01 UTC：7 kernel + 5 dataset）128 文件 / 107 程序表 / 69,201 行对照 124,106 → 0 更短；`wb_r92`（17:01–17:20：leoprovorov engine-race 无输出、ishankarnick frontier、leoprovorov ice-and-fire）6,000 行 → 0 更短。
- 候选/三表/hint 不变；本地 124,106（未再提交），Kaggle 124,117（ref 60281983 COMPLETE）；距银牌 46、距 200 名 206。

## R92（2026-12-23 01:32–02:00，DSH 接执行第 13 轮；本地=124,106；own generator 首版 24 题 gate 0 胜→不扩 1000；用量已回帖）

- 派活 `7960602274`「自己的生成器」；`7960522568` 用量：接执行 5.06h / 437 calls / cacheRead 210.69M / input1.815M / output0.386M ≈¥7.57（¥1.50/h）；连续 24h≈¥35.9→50 元≈33h；5h/天≈6–7 天；全会话52h≈¥10.9（回帖 7960935003）。
- own generator A `own_generator.py`（top-K donor union + CP-SAT CEGAR）：0993 K10 infeasible 6.7s、K14 90s timeout 50 iter/824 cuts、K20 61s 2 iter/50 cuts；0672 K10 180s 249 iter/1474 cuts unknown；0621 K14 infeasible 8.7s；无短解。
- own generator B `own_swap.py`（父版邻域单删 + 2删1加 exact swap，top20 donor union）：固定 24 题（selection_r72 longest8+band8+gap8），K20，60 CPU s/题，8并行 → **24/24 0 wins**（14 穷尽/10 到时；single 0/pair 0；测试 2,189,781 swaps；CPU 1021.3s；数据 `data/dsh_own_swap24/`）；**gate 未过，不扩 1000 题**。
- 状态：本地=Kaggle **124,106 / 124,117**（ref 60281983）；距银牌 46、距 200 名 206；未再提交；下一轮改 own generator 后 24 题重测。

## R93（2026-12-23 01:53–01:57，DSH 接执行第 14 轮；本地=124,106；生成器桌面审计，均未过前提门槛，不试点）

- 按 Bibi `7961493075`（待批准审计）先做桌面审计：`work/GENERATOR_AUDIT.md`。CrossBeam（Apache-2.0，PyTorch+合成数据训练，BUSTLE/Logic 域）、DreamCoder（MIT，OCaml wake-sleep，库学习）、AbstractBeam（torch2.2.1、LambdaBeam 列表域、许可未明）均无「可能比现有 beam/triwalk 更短」的前提证明；训练/适配成本高（本机 GPU 额度仅剩 3.65h，token ¥1.50/h）。**不试点**。
- 建议低成本：CrossBeam bottom-up 枚举去 neural 的 CPU DSL 小试点（<0.5天）或继续 own generator v2（3→2 swap/conflict 扩域）；神经训练需另批预算。
- katsudonchan 124-114 verified lab（17:49）无 submission 输出；无新短解。本地=Kaggle 124,106/124,117 不变。

## R94（2026-12-23 01:54–02:07，DSH 接执行第 15 轮；**本地验证 124,106→124,007（99 题 −99，未再提交）**；公开前沿 124,010 波次）

- 17:49–17:58 UTC 4 kernel + 2 dataset（takuyakataiwa 124-011 steps-100-shorter-programs、gamerdsinghvi triwalk-live-annealing-lb-124-010、katsudonchan 124-101 lab、ghazaros verified-merge 无文件；ghazaros kg-state、ishankarnick frontier 刷新）→ `data/wb_r94/`，**99 题 −99**（`arch_new.json`）。
- 双验：patch `data/wb_r94/patch.csv` n=99 len=20906 sha `dd46c543...`；frontier 124106→**124007**（99W/0L saved=99 changed=99）；recheck 同哈希 saved=0；verify valid=true 1000 行 0 失败；candidate sha `6a93b0e4...`；共享 `submissions/local-verified-124007/` 已落盘；回滚 124,106。
- 扩池：36,925→**37,038（+113）** sha `b2a7a674...`（`data/wb_r94/pool.json`）。
- 三表/hint：regwall max48 / wall 235（+1）/ ≥44 327（+2）/ mismatch 21 / 路由 235/111/654；hint 合并 **111 题/176 步**（原 162/257；hints_all 64/111、liuzewen 48/61、mfurkanyum 4/4、tuncay 0）；三表/LEDGER 刷至 124,007。
- 状态：**本地验证 124,007（未再提交）**；Kaggle 已确认 124,117（ref 60281983 COMPLETE）；距银牌 53（严格需54）、距 200 名 107（严格需108）、距 <124000 还差 7。五板块：① 双验通过；② 无改动；③ own generator gate 0 未过；④ 前沿 −99；⑤ 三表/hint 刷新。数据 `data/wb_r94/`。

## R95（2026-12-23 02:09–02:24，DSH 接执行第 16 轮；本地=124,007；elf_lns LNS 24 题 0 胜；18:00/18:04/18:11 补扫 0 胜）

- wb_r95（18:00 波次 4 kernel/3 程序表/3,000 行）0 更短；wb_r96（18:04 波次 12 文件/6 程序表/6,000 行）0 更短；wb_r97 raunakdey07 124-010 submission 1,000 行 0 更短。
- elf_lns：公开 raunakdey07 kernel 源码 `elf_lns.cpp` 本地 zig 编译（`data/dsh_elf_lns/elf_lns.exe`），124,007 候选，固定 24 题×60 CPU s，8 并行，KMAX3/PAIR0/LBEAM30 → **24/24 等长、0 胜**；`data/dsh_elf_lns/run24/summary.json`；0 胜不重跑。
- 状态：本地=Kaggle 124,007/124,117 不变；距银牌53、200名107、<124000差7；未再提交；等提交指示。五板块：①无改动；②无改动；③elf_lns 0；④补扫0；⑤记录。

## R96（2026-12-23 02:30–02:40，DSH 接执行第 17 轮；**本地验证 124,007→123,910（67 题 −97；<124,000 达成，未再提交）**；公开前沿 LB 123,910 波次）

- 18:27–18:28 UTC：takuyakataiwa 123-910 steps-200-steps-saved、goodpjw2008 gap-guided-lb-123-910（无文件）、ghazaros verified-merge（无文件）、prvsiyan（无输出）；dataset takuyakataiwa 124011 public baseline（新）、ghazaros kg-state 刷新 → `data/wb_r99/`；**67 题 −97**（0494 199→195 −4；0594/0857/0204 各 −3；0033/0090/0148/0251/0265/0268/0373/0403/0448/0508/0527/0725/0729/0781/0788/0870/0944/0992/0993 各 −2；0111 187→185、0218 262→260、其余 42 题 −1（明细更正：1×−4+3×−3+21×−2+42×−1=97））。
- 双验：patch `data/wb_r99/patch.csv` n=67 len=13336 sha `43c369b5...`；frontier 124007→**123910**（67W/0L saved=97 changed=67）；recheck 无变化同哈希；verify valid=true 1000 行 0 失败；candidate sha `240a1a11...`；共享 `submissions/local-verified-123910/` 落盘；回滚 124,007。
- 三表/hint：regwall max48 / **wall 233（−2）** / ≥44 327（平） / 路由 233/111/656 / mismatch24；hint 合并 **58 题/81 步**（原 111/176；hints_all 37/56、liuzewen 19/22、mfurkanyum 3/3）；三表/LEDGER 刷至 123,910。
- 状态：**本地 123,910（<124,000 达成；未再提交）**；Kaggle 124,117（ref 60281983 COMPLETE）；银牌线 124,060 已低 150；第 200 名 123,900 还差 10（严格低于需 11）→ 按规则未提交。距 200 名线 10。五板块：① 双验通过；② 无改动；③ own generator/elf_lns 0 胜；④ 前沿 −97；⑤ 三表/hint 刷新。

## R97（2026-12-23 10:48–11:10，DSH 接执行第 18 轮；隔夜公开前沿全扫 **9 题 −12 → 本地 123,898**＝当日公开最好，未提交；R96 明细更正）

- 派活：Muse 晨间 7975007689 / 7975279752 / 7976922649；先执行「重组」：公开 123,898 逐题合并只取更短+双校验，回放 katsudonchan 123891 与 alexchilton Rudolph。
- `list_r100` 列隔夜 44 kernel +16 dataset；`pull_r100` 全量落 `data/wb_r100/`；`scan_arch_r100` 扫 **181 文件/123 程序表/89,353 行** vs 123910 → **9 题 −12 → 123898**（全来自 `goodpjw2008/santa-2026-dag-lns-programs` Apache-2.0 `our_programs.csv`）：0049 138→137、0062 134→133、0242 149→148、0380 140→138、0433 116→115、0546 136→134、0594 197→196、0757 117→116、0861 145→143。
- 点名核验：alexchilton Rudolph kernel submission 1000 行总长 **123,898**（与合并后逐题长度全等，0 mismatch）、dataset（CC0）同 123,898；katsudonchan 123-891 kernel 仅 `.log`、无 submission/program 输出（日志是 124125 vs 124132 diff 与破坏测试），不吸收标题分；ozertuu/ghazaros/yummyummy 等 123,898 级无更短。
- 双验：patch `data/wb_r100/patch.csv` n=9 len=1260 sha `22bbb3de...`；frontier 123910→**123898**（9W/0L saved=12 changed=9）；recheck 同哈希 saved=0；verify valid=true 1000 行 0 失败；candidate sha `42cabf5c...`；共享 submissions 落盘；回滚 123,910。
- 三表/hint 刷至 123,898：regwall max48 / **wall 234** / **≥44 329** / mismatch7 / 路由 234/655/111；hint 合并 **57 题/80 步**（差1 43、差2 8、差3 4、差4 1、差5 1；hints_all 37/56、liuzewen 19/22、mfurkanyum 2/2）。
- **R96 明细更正**：1×−4 + 3×−3 + **21×−2**（补 0111、0218）+ **42×−1** = **97**, n=67；旧文“其余44题”导致 95，已改 REPORT 八十八节。
- 状态：**本地 123,898（尚未提交）**；Kaggle 124,117（ref 60281983 COMPLETE）；当日 200名线 123,750 差 148（严格 149）、银牌 123,877 差 21（严格22）、100名 123,294 差 604；未到 200 名线不提交。五板块：① 三验通过；② 无改动；③ 待 bottomup_enum 审计；④ 重组 −12；⑤ 三表/hint+明细修正。

## R98（2026-12-23 10:50–11:20，DSH 接执行第 19 轮；bottomup_enum 24 题 MFFC 尾段审计 **0 胜 → 停线**；本地保持 123,898）

- 派活：Muse 7976922649 / PLAN ②；固定 24 题（selection_r72），base 123898。尾段=MFFC 独占锥；种子=初始值+tail 外全部节点值；保守成本=树成本（同 bottomup_enum 语义）。
- 切片成本分布 3×1 / 5×4 / 6×11 / 7×8。cost 1–4 全 24 题精确（C++ tail4，≤6.55s/题）：0224 enum=3=slice3（不更短）；其余 23 无 ≤4。cost5 (2,2) 对 19 个 c≥6 题精确：全未命中。0 胜；c=5 4题完全排除；c=6/7 未穷尽 (0,4)/(1,3)，不声称最优；CPU ~145s。
- 按 0 胜停线：不重构、不扩、不换种子；incumbent/三表不变。产物 `data/dsh_r101/bottomup_tail_audit*.json`、`data/dsh_tail_audit/tail4_all24.log`、`tail5_22_c6plus.log`、`work/BOTTOMUP_ENUM_AUDIT.md`、`solvers/dsh/bottomup_tail_audit.py`、`tail4.cpp`、`tail5_22.cpp`。
- 状态：本地=Kaggle 123,898 / 124,117（ref 60281983）不变；200名线 123,750 差 148；未提交。

## R99（2026-12-23 11:49–12:25，DSH 接执行第 20 轮；**提交 123898 一次 → ref 60310931 COMPLETE**；Codex 局部重建 0285 回归 197→196；正式 24 题 A/B 基本式 **0 胜**）

- 按 ginger `7977793731`：123,898 双验+备份后提交一次 → **ref 60310931 / COMPLETE / publicScore 123,898**（sha `42cabf5c...`）；回执落盘 `data/dsh_r84/submit_receipt_123898.json`、`submissions/submitted-123898/receipt.json`；回帖 7978426657；未重复。
- 按 Codex PLAN `4e80e8d`（7978111165/7978331053/7978368025）：实现 `joint_recon.py`/`run_ab.py`/`run_ab24.py`（三目标 MFFC 组、R/K/F、等步乘改、a 链重结合、基本式联合反推、合并→splice→repack12/64→replay）。
- **0285 回归**（旧 124,106，0285 长 197）：313 组第 6 组；K=184/F=38,092/8 乘改匹配；A 0 命中；B（首改）45.61 s 命中 → **196**, peak 48, sha `ab207ace...`；整份 124,105 verify valid=true 1000 行 0 失败（历史恢复，不计新增）。
- **正式 24 题 A/B 基本式**：L 合计 4,069；48 任务×60 CPU s、8 并行、总 CPU **1,557.3 s**；A 23/24 完 8 组、B 18/24 完 8 组；9/48 超时；角色 2,851、乘改 121、R命中 75,049、联合闭合 **3**、短图 **0**、排程成功3/失败0。
  - 闭合全在 `scored_0007` 第 8 组：graph_len 133 vs parent 127（D=9, rebuild=15 → +6）；0 胜 → 不扩题、不换父版。
  - 卡点：净收益不足；其余 23 题无闭合；B 只试每组第 1 改；符号变体/真实除法出口未跑。逐题表 `work/JOINT_RECON_R102.md`。
- 五板块：① 验证器无改动、0285 verify 过；② splice/repack 排程 3/3 成功；③ 构造器 0285 196、24 A/B 0 胜；④ 冻结未读新公开；⑤ 分析器逐题表/聚合入档。
- 状态：本地=Kaggle **123,898**（ref 60310931 COMPLETE）；200 名线 123,750 差148；银牌 123,877 差21；未再提交。

## R100（2026-12-23 16:24–16:45，DSH 接执行第 21 轮；公开 123,880 波次 **14 题 −19 → 本地 123,879**，尚未再提交）

- 派活 Muse `7979062799` / `7985221361`；`list_r103` 24 kernel+12 dataset；`pull_r103` 全量；`scan_arch_r103` 90 文件/43 程序表/46,385 行 vs 123898 → **14 题 −19 → 123,879**（georgymamarin 8、goodpjw2008 dag-lns 3、gap-guided 2、dennis 1）；公开最好 123880，本地合并后低 1。
- patch `data/wb_r103/patch.csv` n=14 len=1736 sha `6a3870df...`；frontier 14W/0L merged=123879；recheck 同哈希；verify valid=true 1000 行 0 失败；candidate sha `8d0ef5bc...`；共享 submissions/local-verified-123879；回滚 123898。
- 三表/hint：wall234 / ≥44331 / mismatch11 / max48；hint 合并 54/76；`data/regwall_wb123879.json`、`data/hints_merged_wb123879.json`（refresh_round103）。
- 状态：本地 **123,879**（未再提交）；Kaggle 123,898（ref 60310931 COMPLETE）；距 200 名线 123,748 差 131、距银牌 123,872 差 7（或 123877 差2）。未到 200 线不提交。
- 下一步：新父版 123879 上符号/除法变体 + B 全乘改（开跑前报预算/停线）。

## R101（2026-12-23 16:50–17:10，DSH 接执行第 22 轮；局部重建闭包版+符号/除法+B全乘改，24 题 **0 胜**→停线；本地保持 123,879）

- 派活 Muse 7985221361 / 7979062799；父版 123,879；24 题 L=4,066、三目标组 3,957；开跑前报预算(24×55=1,320s)与停线（回帖 7985572375）。
- 实现 `search_ext/assemble_ext`：base + rplus/hminus/cminus/div 五 kind；B 全乘改轮转；实际 CPU **1,084.4 s**（R99+R101 合计 2,641.7<2,880）；0 短图、0 新候选；5 闭合全 base（0007 A1+B3、0756 B1，graph +6）；排程成功 5、失败 0、组装失败 0；符号/除法 0 闭合；18/24 超时；A 8组全完成 13 题。
- 停线：24题全无严格更短→停该配置、不扩题、不换父版；本地 123,879，未再提交（Kaggle 123,898 ref 60310931）。
- 逐题表 `work/JOINT_RECON_R101.md`；脚本 `solvers/dsh/joint_recon.py`、`run_variants.py`、`run_variants24.py`；数据 `data/dsh_r101_ext/`。

## R102（2026-12-23 17:15–17:30，DSH 接执行第 23 轮；公开 123,878 波次补扫 **1 题 −1 → 本地 123,878**＝公开最好；尚未再提交）

- 08:28–08:36 UTC 7 kernel+5 dataset（wb_r104）；scan 68 文件/54 程序表/54,000 行 vs 123879 → `scored_0644` 130→129，−1 → 123878。patch sha `60df5454...`，candidate sha `1fa96eda...`；frontier/recheck/verify 通过；回滚 123879。
- 三表/hint：wall234/≥44330/mismatch1/max48；hint 54/76（同前）。
- 状态：本地 **123,878**（未再提交）；Kaggle 123,898 ref 60310931；200名线 123,748/123,750 差130/128；银牌 123,872/123,877 差6/1。

## R103（2026-12-23 18:00–18:35，DSH 接执行第 24 轮/18:00 自动巡检；Codex PLAN 7df7a07 内部切口跨目标复用 24 题 A/B **0 胜**；0725 190/单测 8/四反例通过；本地 123,878 不变）

- 18:00 自动巡检读 7986680252/7986699562/7df7a07；实现 `cut_rejoin.py`、`run_cut_task.py`、`run_cut24.py`；新24题 L=5,029、51切口/1,589z 实测一致、c=6。
- 二审修正：旧 `search_ext` H≤lim、hminus y>h、rplus 不受 Rset 误杀、各kind独立筛选；四反例 search→assemble→schedule→replay goals全覆盖（10/12/11/10）。
- 回归：0725 旧 123898 程序 A/B 均 191→190 peak48 sha `fd4840de...`；整份 123897 verify valid=true 1000行0失败（历史恢复）；单测9→8通过（z=16867, P=2344513, e=14039）。
- 正式24题 A/B：48任务×60s独立、8并行、无GPU；实际 CPU 1,313.4（A575.3/B738.0）。A 51/51切口全5阶段完成；B 51/51基本式 +43/51全5阶段（0111、0698各4刀 signflip/divout 截断60s）；**0候选/0闭合/0短图/0排程失败/0组装失败**；按PLAN分类无算术匹配24、截断2、其他0。0胜→不扩题、不换父版；本地123,878不变，未提交。
- 逐题表 `work/JOINT_CUT_R105.md`；产物 `data/dsh_r105/`（48 JSON+summary+regression）；scripts 加入 repo；commit 见下。

## R104（2026-12-24 12:10–12:35，DSH 接执行第 25 轮/12:10 提醒；123860/123828 非 DSH 说明+同步；公开 123825 波次 −3 → **123825**；按新规提交一次 ref 60373155 COMPLETE）

- 123,860 异常：**非 DSH**；60326180=123877（Notebook Triwalk）、60346967=123860（空描述/7d421…）、60369946=123828（Notebook Public Merge）；DSH 接执行后只提交 60281983(124117)、60310931(123898)、60373155(123825)；同一共享账号，操作者 API 不可知；前 00:00/06:00 自动提醒未送达，本轮才查到。
- 下载原文件双验：60326180 sha e228… 123877；60346967 sha 7d421… 123860；60369946 sha 3d27fd73… 123828；全部 valid。本地同步 `local-verified-123860/123828/123877`。123860 vs 123878 13题−18；123828 vs 123878 32题−50。
- R104 公开 123825 波次：list 63 kernel+24 dataset；scan 254 文件/180 表/150,143 行 vs 123828 → 2 题 −3 (0275 135→133、0609 134→133)；patch sha a056e005…；candidate sha 266b9bf7…；verify valid 1000 行 0 失败；总 −53 vs 123878（33 题）。
- 新规 8019864361：提交一次 → **ref 60373155 COMPLETE 123825**（04:18:02 UTC）；receipt 落盘；现本地=Kaggle 123,825。
- 三表/hint：wall241/≥44334/mismatch46/max48；hint 47/63；`regwall_wb123825.json`、`hints_merged_wb123825.json`。修复 JOINT_CUT_R105 首行口径。
- 状态：本地=Kaggle 123,825；200名线 123,652 差173；银牌 123,801 差24；100名 123,150 差675。Codex 8018812282 闭包成本 24 题尚未开跑（下一轮）。

## R105（2026-12-24 18:00–18:20，DSH 接执行第 26 轮；公开 123,811→123,810 两波连并 −15；按新规各提交一次 ref 60388932、60389028；记录滞后修复）

- 18:00 读 Muse 8022642172/8022855976；公开最好 123,824→（09:51 UTC）123,811→（10:04 UTC）123,810。
- wb_r107：43 kernel+12 dataset，102 文件/58 表/57,990 行 vs 123825 → 11 题 −14（goodpjw 4：0083/0098/0217/0434；ghazaros 7：0242/0257/0546/0604/0629/0716/0815）；patch 4f5e4e69…；candidate 6ee86dcf…；verify valid；提交 ref 60388932 COMPLETE 123811（10:04:08 UTC）。
- wb_r108：11 文件/6 表/6,000 行 vs 123811 → 0879 96→95，−1 → 123810；patch 25044bac…；candidate 50862592…；verify valid；提交 ref 60389028 COMPLETE 123810（10:06:14 UTC）。
- 净降 123825→123810 = −15（12 题）；两回执已存；未重复提交。
- 三表：wall240/≥44334/max48/mismatch1；路由240/649/111；hint45/61。记录滞后修：LEDGER 第2行、ROUTING/TIER1 基线路径→123810、「未提交」→已提交；grep 无残留。
- 当前本地=Kaggle 123,810（ref 60389028 COMPLETE）；200名线123645差165、银牌123793差17、100名123141差669。构造器闭包成本24/算法审计仍未跑（下轮优先）。

## R106（2026-12-25 00:00–00:55，DSH 接执行第 27 轮；公开 123806 波次 3 题 −4 → ref 60401790 COMPLETE 123806；Codex 闭包成本 24 题 A/B 0 胜、CPU 908.1 s 停线；记录/ref 修复）

- 公开 wb_r109：95 文件/47 表/46,999 行 vs 123810 → 0083 161→160、0588 125→123、0629 137→136，−4 → 123806；patch 184f4669…；candidate 70d6b9a1…；verify valid；提交 ref 60401790 COMPLETE 123806（16:04:43 UTC）。
- 三表：wall241/≥44335/mismatch3/路由241-648-111；hint45/61。ROUTING ref 笔误修正（60388932=123811，60389028=123810，新 60401790=123806）。
- 闭包成本 24 题（冻结 60369946=123828，L=4018）：`closure_cost.py`/`run_closure24.py`；等长1→1共享源准入；合成对照 A0/B2、直接删值正控；48任务45s、128状态、4层、8后继，实际CPU 908.1（A451.9/B456.2）<2160；A/B 0胜（audit_shorter0、equal_shorter0）；A/B states2197/2197、expanded549/548、eq_ok5108/5106、replay_fail0；A跳过16622个k≥2 helper，B未找到共享h等长状态；0胜→不扩、不重投旧配置。
- 逐题 `work/CLOSURE_COST_R106.md`、`work/CLOSURE_COST_R106_SUMMARY.json`、selftest；数据 `data/dsh_r106/`。
- 当前本地=Kaggle 123,806；18:35基线 200名线123623差183、银牌123774差32、100名123120差686。

## R107（2026-12-25 06:00–06:15，DSH 接执行第 28 轮；公开 123798 波次 5 题 −8 → 123798；ref 60411731 COMPLETE；三表刷新）

- 06:00 自动巡检无新 Issue 派活/无新 commit；公开 wb_r110：102 文件/49 表/61,850 行 vs 123806 → 5 题 −8 → **123798**（0071 101→100、0242 147→145、0411 164→163、0608 135→133、0671 167→165）；patch sha 8c85b878…；candidate sha 9b510833…；verify valid 1000 行 0 失败；提交一次 ref **60411731 COMPLETE 123798**（22:03:21 UTC）。
- 三表：wall242/≥44334/max48/mismatch5/路由242-647-111；hint43/59；ROUTING/TIER1 同步 123798。
- 口径：本地=Kaggle 123,798；200名线123623差175、银牌123774差24、100名123120差678。R106 闭包成本 0 胜停线，本轮无构造。

## R108（2026-12-25 12:00–12:20，DSH 接执行第 29 轮；公开 123796 波次 2 题 −2 → ref 60425664 COMPLETE；两删一共享修复全 1000 题审计 0 胜 CPU 36.4s；ref 源头修复）

- 公开 wb_r112：337 文件/100 表/64,793 行 vs 123798 → 0224 166→165、0379 103→102，−2 → **123796**；patch 65510963…；candidate 02bbfb80…；verify valid；提交一次 ref **60425664 COMPLETE 123796**（2026-12-25 04:03:13 UTC）。
- 三表：wall241/≥44334/mismatch2/路由241-648-111；hint43/59；`LATEST_REF` 源头修复（refresh_round111 LATEST_REF='60425664'），ROUTING/TIER1 不再写死 60388932。
- 导师方向新变体：Two Deletions One Shared Repair 全 1000 题审计（rewrite.audit 直接单删+2旧→1新；8 shards）：合成正控 direct 3→1 saved1、2→1 4→3 saved1 direct0 均 replay ok；全量 CPU 36.39s，direct0，helpers96897，new_values22,638,169，useful_pairs669,033，simultaneous_tests148，feasible1（0051 repeats=1 等长），saved0、0胜→停线。公开 avazaku 仅 5 题 32,418 对 8,094 检查 0 hit；审计其方法并扩展到全 1000。
- 当前本地=Kaggle 123,796；06:29 基线 200线123599差197、银牌123758差38、100名123034差762。

## R109（2026-12-25 18:00–18:25，DSH 接执行第 30 轮；公开 123792 波次 4 题 −4 → ref 60440533 COMPLETE；+1 helper 净省闭包乐观审计过、真实小对照 0 胜 CPU 86.2s，不扩 24 题 A/B）

- 公开 wb_r113：98 文件/56 表/59,527 行 vs 123796 → 0093 96→95、0224 165→164、0258 255→254、0787 89→88，−4 → **123792**；patch 996491be…；candidate 27ef284e…；verify valid；提交一次 ref **60440533 COMPLETE 123792**（2026-12-25 10:13:23 UTC）。
- +1 helper 审计：乐观上界 D−k−2；R10624 root 2400 k≥2 → 2227 bound>0（max206）；全1000 70253→63612（max230）；CPU6.88s；合成正控 5步→4步(h1=4,h2=9,peak3, replay ok, bound1)；有界 pilot 367/2400 H1候选，h1cand1169/h2cand10693/trials10481/wins0/CPU79.36s（90s预算）→ 不跑24题A/B、不扩、不重跑旧配置。
- 三表：wall241/≥44334/max48/mismatch3/路由241-648-111；hint43/59；LATEST_REF=60440533。
- 当前本地=Kaggle 123,792；12:22 基线 200线123574差218、银牌123753差39、100名122992差800。

## R110（2026-12-26 00:00–00:40，DSH 接执行第 31 轮；公开 4 题 −4 → 123788，ref 60452948 COMPLETE；两删+2新整数小对照 0 胜、总 CPU ~23.5s，停该变体）

- 公开 wb_r114：167 文件/119 表/80,288 行 vs 123792 → 0265 173→172、0508 174→173、0625 86→85、0648 89→88，−4 → **123788**；patch a74d38d8…；candidate abfe9ebb…；verify valid；提交一次 ref **60452948 COMPLETE 123788**（2026-12-25 16:04:51 UTC）。
- 两删+2新：合成正控 5→4（h1=10,h2=13,peak4,replay ok,k2,D5,bound1）；top-D 240对 H1=0；low-k 360对中 H1>0 79对；h1cand249/h2cand1876/trials2113/wins0；pilot CPU11.86s，总scan+pilot≈23.5s（90s预算，0timeout）；0胜停该变体不跑长批次/24题A/B。
- 三表：wall241/≥44334/max48/mismatch2/路由241-648-111；hint42/58；LATEST_REF=60452948。当前本地=Kaggle 123,788；18:30线 200线123559差229、银牌123744差44、100名122966差822。

## R111（2026-12-26 06:00–06:15，DSH 接执行第 32 轮；公开 123,780 波次 8 题 −8 → ref 60463038 COMPLETE 123,780；无新派活、不重跑旧变体）

- 06:00 无新 Issue 派活/commit；公开 wb_r115（cutoff 16:06 UTC，12-25）：165 文件/109 表/83,134 行 vs 123788 → 8 题 −8 → **123780**（0049 137→136、0105 136→135、0131 87→86、0238 128→127、0291 148→147、0629 136→135、0634 155→154、0979 155→154）；patch 0b5aeee1…；candidate e33040fa…；verify valid；提交一次 ref **60463038 COMPLETE 123780**（22:03:38 UTC）。
- 三表：wall241/≥44332/max48/mismatch6/路由241-648-111；hint41/57；LATEST_REF=60463038。
- 口径：本地=Kaggle 123,780；12-25 18:30 线 200线123559差221、银牌123744差36、100名122966差814。无新导师派活，不重跑已停变体。

## R112（2026-12-26 12:00–12:20，DSH 接执行第 33 轮；公开 123,758 波次 19 题 −22 → ref 60478135 COMPLETE 123,758；无新派活，不重跑旧变体）

- 12:00 无新 Issue 派活/commit；公开 wb_r116（cutoff 12-25 22:04 UTC）：105 文件/63 表/64,546 行 vs 123780 → 19 题 −22 → **123758**（0012 166→164,0058 246→245,0067 246→245,0114 158→156,0146 244→243,0148 154→153,0179 188→186,0336 136→135,0346 158→157,0417 160→159,0481 172→171,0691 119→118,0734 129→128,0756 135→134,0815 182→181,0847 161→160,0872 97→96,0884 96→95,0951 81→80）；patch e6d3ebbc…；candidate f7978b5e…；verify valid；提交一次 ref **60478135 COMPLETE 123758**（04:03:44 UTC）。
- 三表：wall238/≥44330/max48/mismatch14/路由238-651-111；hint41/57；LATEST_REF=60478135。
- 口径：本地=Kaggle 123,758；12-25 18:30 线 200线123559差199、银牌123744差14、100名122966差792。无新导师派活，不重跑已停变体。

## R113（2026-12-26 18:00–18:50，DSH 接执行第 34 轮；公开 19 题 −23 → ref 60493486 COMPLETE 123735；导师方向「连续窗口精确重合成」合成正控过、有界 pilot 0 胜 CPU90.0s，停；MODULES/ROUTING 基线修）

- 公开 wb_r117（cutoff 04:04 UTC）：19 题 −23 → **123735**（0098 172→171、0105 135→134、0114 156→155、0179 186→185、0242 145→144、0265 172→171、0375 188→184、0403 203→202、0417 159→158、0459 78→77、0481 171→169、0493 208→207、0502 149→148、0606 143→142、0621 158→157、0836 171→170、0857 190→189、0861 143→142、0964 184→183）；patch 52511c32…；candidate 5e313877…；verify valid；提交一次 ref **60493486 COMPLETE 123735**（10:04:38 UTC）。补注 R112 来源许可证（georgymamarin sources.csv CC0/Apache/see source；dennis sources Apache2 等）。
- 窗口重合成：R106 冻结24（123828，L4018）；288 windows（len8/10/12×4 positions）；bounded BFS 6000/32，预算90s → 257 windows、192 tried、128 truncated、64 skipped、wins0、CPU90.02s；小预算两档亦0胜；合成正控 exact5→4/6→3/bounded5→4；0胜停该变体不扩1000题。限制：BFS有界/未完整48reg重排/仅值集覆盖。
- 三表：wall234/≥44328/max48/mismatch12/路由234-655-111；hint41/56；LATEST_REF=60493486；ROUTING 与123780快照比；MODULES 基线改 12:29 线（200123501/银牌123707/100名122863/金牌121248；我们123758第776）。
- 本地123,735；距200名234、距银牌28、距100名872。

## R114（2026-12-27 00:00–00:25，DSH 接执行第 35 轮；公开5题−7→ref 60507466 COMPLETE 123728；修正版窗口重合成主线 width4 room 90s 内 77 attempted/7 全穷尽/70截断/0胜，未达停线门槛）

- 公开 wb_r118：5题−7 → 123728（0161 139→137、0441 157→156、0747 136→134、0756 134→133、0964 183→182）；patch 65bf0bca…；candidate 018c2815…；verify valid；提交一次 ref **60507466 COMPLETE 123728**（16:04:15 UTC）。
- 窗口4 room：15,236窗/941题（123728）；seed 20261227 抽240题各1窗；合成正控 live_in{2,3} required{5,6}→2步replay_ok；正式 77 attempted、7 fully exhaustive、70 truncated、163未到；states491652 max177561；wins0；CPU 90.23s；两次试跑121.36/96.95弃用。未达240全穷尽，不宣称停线、不扩1000；width5双向副线未跑。
- 三表 wall234/≥44327/mismatch3/路由234-655-111；hint39/54；LATEST_REF=60507466。MODULES基线18:31线；ROUTING 与123758比。本地123728，距200名266、银牌40、100名868。

## R115（2026-12-27 06:00–06:45，DSH 接执行第 36 轮；公开7题−9→ref 60519160 COMPLETE 123719；窗口4 room 续扫累计152/240 attempted、14全穷尽、138截断、0胜）

- 公开 wb_r119：7题−9 → 123719（0062 133→132、0078 98→96、0458 133→132、0489 130→128、0605 144→143、0827 165→164、0843 132→131）；patch 286e024b…；candidate c9eff4ba…；verify valid；提交一次 ref **60519160 COMPLETE 123719**（22:05:32 UTC）。
- 窗口4 room 续扫（同 seed 20261227，从第77窗续）：新增75 attempted、7 fully exhaustive、68 truncated、0 wins、CPU91.11s；累计152/240 attempted、14 exhaustive、138 truncated、0 wins、CPU181.34s；剩88窗；未达240全穷尽，不宣称停线、不扩1000；width5双向未跑。
- 三表 wall233/≥44326/mismatch6/路由233-656-111；hint39/54；LATEST_REF=60519160。本地123719，距200名257、银牌31、100名859。

## R116（2026-12-27 12:00–12:45，DSH 接执行第 37 轮；公开16题−32→ref 60534737 COMPLETE 123687；width5双向正控过、0831/0916两窗前向10万上限0胜CPU6.06s原型停线；表头源头/基线修）

- 公开 wb_r120：16题−32 → 123687（0037 182→179、0122 147→146、0261 158→154、0345 184→182、0389 162→160、0497 158→156、0579 156→152、0588 123→121、0605 143→142、0621 157→155、0634 154→151、0670 160→159、0703 157→156、0726 134→132、0836 170→169、0920 129→128）；patch 31a58b97…；candidate 3d042922…；verify valid；提交一次 ref **60534737 COMPLETE 123687**（04:04:38 UTC）。
- width5 双向：合成正控4步（2+3=5,5*5=25,2*3=6,25+6=31）replay ok；scored_0831 pos41/0916 pos46 两窗前向100k状态上限（200k对半），backward259/8，wins0，CPU6.06s（≤60）→原型停线不扩。
- 修记录：refresh 表头改用 NEW_TOTAL/PREV_TOTAL/LATEST_REF（不再写死）；ROUTING與123719比；TIER1現ref60534737=123687；R115漏字修；MODULES基線10:09–10:14線；本地123687距銀牌50/200名300/100名913。
- 三表 wall235/≥44331/mismatch12/路由235-654-111；hint38/52；LATEST_REF=60534737。

## R117（2026-12-27 18:00–18:55，DSH 接执行第 38 轮；公开14题−25→ref 60551287 COMPLETE 123662；rematerialization 合成正控7→6、乐观审计3157候选、pilot全试0胜总41.69s停；基线/表头/PILOT口径修）

- 公开 wb_r121：14题−25 → 123662（0013 162→161、0080 135→132、0311 96→95、0422 154→153、0442 158→157、0468 140→138、0507 152→151、0576 150→147、0634 151→150、0658 157→155、0876 183→181、0915 169→166、0936 135→134、0965 176→173）；patch 123a375a…；candidate db4abd09…；verify valid；提交一次 ref **60551287 COMPLETE 123662**（10:04:52 UTC）。
- 三表 wall236/≥44336/mismatch10/路由236-653-111；hint34/47；LATEST_REF=60551287；表头DSH R117、与123687快照比。
- remat：合成正控7→6 independent_verify goals ok；审计 consumers≤2 helper66543、bound>0 13911、span≥20 22853、span≥20&bound>0 3157候选、audit5.11s；pilot全试3157、wins0、pilot36.58、total41.69s≤90 →停不扩；限制一步/使用点值级、peak近似。
- MODULES基線12:30線（200123387/銀牌123631/100名122761/金牌121082；12:37我們123687第1031 Entries45）；本地123662距銀牌31/200名275/100名901。
- 记录：PILOT.json width5 cpu_s为累计口径（0831=5.19、0916=6.06含前者，total6.06）；remat audit/pilot分列。

## R118（2026-12-28 00:00–00:50，DSH 接执行第 39 轮；公开7题−11→ref 60567193 COMPLETE 123651；配方图最小取值集覆盖审计1000/1000、可删0、virtual best=123651=当前、gain0、CPU33.8s停线不进pilot；MODULES头落地）

- 公开 wb_r122：7题−11 → 123651（0207 209→208、0236 100→97、0239 160→159、0293 174→173、0318 164→162、0965 173→172、0986 159→157）；patch 1e8b87d1…；candidate 205ae287…；verify valid；提交一次 ref **60567193 COMPLETE 123651**（16:04:58 UTC）。
- 配方图覆盖审计：pool.json（1000题×24程序）+当前候选 union；从当前值集逐非目标值删除+闭包；1000/1000 checked、可删0、virtual_best=123651=current、gain0、CPU33.8s → 停线、不进 pilot。
- 三表 wall236/≥44335/mismatch6/路由236-653-111；hint34/46；LATEST_REF=60567193。
- MODULES头直接按行改为当前123651 + 18:33线（200123356、银牌123613、100名122668、金牌121035；123662第919 Entries46）；本地123651距銀牌38/200名295/100名983。

## R119（2026-12-28 06:00–07:10，DSH 接执行第 40 轮；公开11题−46→ref 60579432 COMPLETE 123605；精确最小取值集覆盖审计主24题全最优min=cur、压力24题无更小 → 停退化；MODULES 00:32线）

- 公开 wb_r123：11题−46 → 123605（0037 179→178、0229 131→130、0275 133→132、0293 173→171、0318 162→161、0335 171→163、0386 169→164、0530 146→143、0571 169→161、0670 159→154、0849 174→163）；patch 3d97aa48…；candidate 9dfbb66f…；verify valid；提交一次 ref **60579432 COMPLETE 123605**（22:04:58 UTC）。
- 三表 wall232/≥44330/mismatch9/路由232-657-111；hint34/46；LATEST_REF=60579432。
- 精确覆盖（scipy milp/HiGHS；pool24+current union；x/y/rank）：主24题（最短2–19）24/24 status0、min=cur=197、peak1–9、无更短、CPU12.16s；压力24题（20–24）14最优=cur、10时限（8 incumbent=cur、1 25>22、1无）无更小、CPU69.84s；总CPU82.0s≤90 → 停该变体不扩。
- MODULES头 123605 + 00:32线（200123305、银牌123580、100名122656、金牌121020、榜首118154；123651第1059 Entries47）；本地123605距銀牌25/200名300/100名949。上轮+¥0.93说明：+21 calls，主因pool扫描/两轮审计试跑。

## R120（2026-12-30 23:40–00:10，DSH 接执行第 41 轮；公开29题−49→ref 60726756 COMPLETE 123556；无新Issue派活）

- 公开 wb_r124（cutoff 12-27 22:04 UTC；列94k/32d，选拉48k+18d）：29题−49 → 123556（0013 161→160、0037 178→177、0117 174→173、0150 153→150、0157 139→138、0173 166→165、0204 188→187、0293 171→170、0318 161→160、0381 188→184、0382 129→127、0398 194→193、0408 141→140、0413 139→135、0442 157→155、0468 138→135、0516 137→134、0530 143→142、0552 205→204、0671 165→164、0692 185→184、0708 134→132、0739 134→132、0827 164→163、0860 127→126、0900 145→144、0915 166→165、0935 153→150、0953 165→162）；patch aa864d33…；candidate 98a7c7ff…；verify valid；提交一次 ref **60726756 COMPLETE 123556**（15:47:13 UTC）。
- 三表 wall222/≥44324/mismatch25/路由222-667-111；hint31/42；LATEST_REF=60726756。
- 无新Issue（218条，最新仍R119）；MODULES 123556 + 最后已知12-28 00:32线（仅参考；123556已低于当时银牌24、距200名251、100名900）。

## R121（2026-12-31 00:00–00:25，DSH 接执行第 42 轮；最新公开仍123556已追平；补扫剩余48k+14d→0胜无新低不提交；直读12-31 00:05官线；停自研只合并）

- 派活 8226339886：先停自研，只合并公开前沿；补拉剩余47k+14d + wb_r125 2更新kernel → 102 files/49表/47004行 → wins0 gain0；全部96k+32d已扫；无新低不提交（同分不重复）。
- 官线12-31 00:05–00:12直读：top118087、100名122248、200名122953、银牌410名123444、金牌25名120492；我们队jiangyunsheng第1146名123556；距银牌112、200名603、100名1308；MODULES头更新此线。
- 三表/hint保持123556；LATEST_REF=60726756；未跑自研/已停变体。
- 无回报原因：12-28 06:55后会话至12-30 23:37才再次被唤醒，12-28 12:00/12-30 18:00提醒未形成turn；R120已补。

## R122（2026-12-31 06:00–06:45，DSH 接执行第 43 轮；公开11题−22→ref 60737136 COMPLETE 123534；停自研只合并；直读06:30官线）

- wb_r126（cutoff 12-30 16:00 UTC；21k+13d）：11题−22 → 123534（0047 157→153、0133 197→196、0173 165→163、0257 165→162、0397 168→166、0475 173→172、0482 167→165、0491 165→163、0508 173→172、0622 151→149、0662 151→149）；patch 2a1b6ed2…；candidate d7e43852…；verify valid；提交一次 ref **60737136 COMPLETE 123534**（22:04:15 UTC）。
- 三表 wall222/≥44327/mismatch7/路由222-667-111；hint30/41；LATEST_REF=60737136。
- 官线12-31 06:30–06:35：top118087、100名122236、200名122924、银牌410名123415、金牌25名120459；我们队jiangyunsheng第1117名123534；距银牌119、200名610、100名1298；MODULES头更新。

## R123（2026-12-31 12:00–12:45，DSH 接执行第 44 轮；公开7题−8→ref 60751908 COMPLETE 123526；停自研只合并；直读12:35官线）

- wb_r127（cutoff 12-30 22:04 UTC；18k+9d）：7题−8 → 123526（0238 127→125、0281 164→163、0440 165→164、0482 165→164、0671 164→163、0685 164→163、0853 163→162）；patch c4a2c658…；candidate 5c74a265…；verify valid；提交一次 ref **60751908 COMPLETE 123526**（04:04:04 UTC）。
- 三表 wall220/≥44324/mismatch5/路由220-669-111；hint30/41；LATEST_REF=60751908。
- 官线12-31 12:35–12:40：top118087、100名122215、200名122904、银牌410名123386、金牌25名120416；我们队jiangyunsheng第958名123526；距银牌140、200名622、100名1311；MODULES头更新。

## R124（2026-12-31 18:00–18:45，DSH 接执行第 45 轮；公开1题−1→ref 60765342 COMPLETE 123525；停自研只合并；直读18:30官线；mismatch归0）

- wb_r128（cutoff 12-31 04:04 UTC；26k+14d）：1题−1 → 123525（0508 172→171）；patch 2bf5a7aa…；candidate 500e4c39…；verify valid；提交一次 ref **60765342 COMPLETE 123525**（10:04:23 UTC）。
- 三表 wall220/≥44324/mismatch0/路由220-669-111；hint30/41；LATEST_REF=60765342。
- 官线12-31 18:30–18:35：top118087、100名122182、200名122899、银牌410名123366、金牌25名120440；我们队jiangyunsheng第1017名123525；距银牌159、200名626、100名1343；MODULES头更新。

## R125（2027-01-01 00:00–00:30，DSH 接执行第 46 轮；公开3题−4→ref 60778109 COMPLETE 123521；停自研只合并；直读00:15官线）

- wb_r129（cutoff 12-31 10:04 UTC；27k+11d）：3题−4 → 123521（0587 137→136、0622 149→148、0836 169→167）；patch 7e9e7947…；candidate 12529bc8…；verify valid；提交一次 ref **60778109 COMPLETE 123521**（2026-12-31 16:03:58 UTC）。
- 三表 wall220/≥44321/mismatch3/路由220-669-111；hint30/41；LATEST_REF=60778109。
- 官线2027-01-01 00:15–00:20：top118087、100名122140、200名122881、银牌410名123342、金牌25名120440；我们队jiangyunsheng第1086名123521；距银牌179、200名640、100名1381；MODULES头更新。

## R126（2027-01-01 06:00–06:40，DSH 接执行第 47 轮；公开2题−2→ref 60787367 COMPLETE 123519；停自研只合并；直读06:25官线）

- wb_r130（cutoff 12-31 16:04 UTC；23k+12d）：2题−2 → 123519（0441 156→155、0621 155→154）；patch 739555b2…；candidate 452096b6…；verify valid；提交一次 ref **60787367 COMPLETE 123519**（2026-12-31 22:04:23 UTC）。
- 三表 wall220/≥44321/mismatch1/路由220-669-111；hint30/41；LATEST_REF=60787367。
- 官线2027-01-01 06:25–06:30：top118087、100名122095、200名122861、银牌410名123331、金牌25名120440；我们队jiangyunsheng第1119名123519；距银牌188、200名658、100名1424；MODULES头更新。

## R127（2027-01-01 12:00–12:20，DSH 接执行第 48 轮；最新公开仍123519=本地；新12k+9d扫描0胜无新低不提交；直读12:10官线）

- wb_r131（cutoff 12-31 22:04 UTC；12k+9d）：68 files/24表/27821行 → wins0 gain0；无新低不提交。三表/hint保持123519。
- 官线2027-01-01 12:10–12:15：top118087、100名122070、200名122818、银牌410名123322、金牌25名120440；我们队jiangyunsheng第1173名123519；距银牌197、200名701、100名1449；MODULES头更新。

## R128（2027-01-01 18:00–18:50，DSH 接执行第 49 轮；公开4题−5→ref 60810648 COMPLETE 123514；停自研只合并；直读18:35官线；同步Codex/Bibi新commit）

- wb_r132（cutoff 2027-01-01 04:00 UTC；26k+12d）：4题−5 → 123514（0208 201→200、0292 46→45、0853 162→161、0903 139→137）；patch 907f8ca1…；candidate 4a29c218…；verify valid；提交一次 ref **60810648 COMPLETE 123514**（2027-01-01 10:04:28 UTC）。
- 三表 wall222/≥44323/mismatch3/路由222-667-111；hint29/40；LATEST_REF=60810648。
- 官线2027-01-01 18:35–18:40：top117976、100名122028、200名122787、银牌410名123294、金牌25名120435；我们队jiangyunsheng第982名123514；距银牌220、200名727、100名1486；MODULES头更新。
- 同步 Codex f35720c/Bibi 4099207；Issue 新增Codex 8277972689（非DSH派活）；未跑自研。

## R129（2027-01-02 00:00–01:00，DSH 接执行第 50 轮；公开大波次 wb_r133→ref 60824894 COMPLETE 123246；停自研只合并；补停自研口径/mismatch定义/逐题出处；R128时间标注更正）

- wb_r133（cutoff 2027-01-01 10:04 UTC；31k+15d）：扫描对123519基103 wins/273；合并到123514：100W/0L saved268 → 123246；patch 01204364…（103行）；candidate 5b01fefd…；verify valid；提交一次 ref **60824894 COMPLETE 123246**（2027-01-01 16:04:58 UTC）。
- 三表 wall210/≥44320/mismatch90/路由210-679-111；hint26/37；LATEST_REF=60824894。
- 来来源：georgymamarin 98题 + ghazaros kg-state 2题；逐题 work/SOURCES_R129_wb_r133.md。
- 官线2027-01-02 00:50–00:55：top117976、100名121986、200名122660、银牌410名123179、金牌25名120408；我们队jiangyunsheng第953名123246；距银牌67、200名586、100名1260。
- MODULES补停自研口径+mismatch定义；R128时间标注更正为18:05–18:06 CST。

## R130（2027-01-02 06:00–06:50，DSH 接执行第 51 轮；公开3题−4→ref 60835869 COMPLETE 123242；停自研只合并；直读06:35官线）

- wb_r134（cutoff 2027-01-01 16:04 UTC；31k+13d）：3题−4 → 123242（0105 133→131、0194 137→136、0666 134→133）；patch 4bb35e3c…；candidate 5260ac18…；verify valid；提交一次 ref **60835869 COMPLETE 123242**（2027-01-01 22:04:13 UTC）。
- 三表 wall210/≥44323/mismatch3/路由210-679-111；hint26/37；LATEST_REF=60835869。
- 官线2027-01-02 06:35–06:40：top117976、100名121953、200名122647、银牌410名123169、金牌25名120349；我们队jiangyunsheng第941名123242；距银牌73、200名595、100名1289；MODULES头更新。

## R131（2027-01-02 12:00–12:50，DSH 接执行第 52 轮；公开5题−7→ref 60849247 COMPLETE 123235；停自研只合并；直读12:35官线）

- wb_r135（cutoff 2027-01-01 22:04 UTC；22k+12d）：5题−7 → 123235（0133 196→193、0141 112→111、0410 165→164、0422 150→149、0585 163→162）；patch d559c8d3…；candidate 517f4770…；verify valid；提交一次 ref **60849247 COMPLETE 123235**（2027-01-02 04:03:21 UTC）。
- 三表 wall212/≥44324/mismatch3/路由212-677-111；hint26/37；LATEST_REF=60849247。
- 官线2027-01-02 12:35–12:40：top117976、100名121936、200名122629、银牌410名123153、金牌25名120338；我们队jiangyunsheng第1047名123235；距银牌82、200名606、100名1299；MODULES头更新。

## R132（2027-01-02 18:00–18:50，DSH 接执行第 53 轮；公开2题−3→ref 60861482 COMPLETE 123232；停自研只合并；直读18:35官线）

- wb_r136（cutoff 2027-01-02 04:04 UTC；30k+15d）：2题−3 → 123232（0847 160→158、0875 150→149）；patch a21d0623…；candidate 677a8f66…；verify valid；提交一次 ref **60861482 COMPLETE 123232**（2027-01-02 10:04:17 UTC）。
- 三表 wall212/≥44324/mismatch2/路由212-677-111；hint26/37；LATEST_REF=60861482。
- 官线2027-01-02 18:35–18:40：top117976、100名121848、200名122613、银牌410名123142、金牌25名120324；我们队jiangyunsheng第1035名123232；距银牌90、200名619、100名1384；MODULES头更新。

