# Bibi 方案：新算法融合路线（2026-12-19，ginger 指令：不等 Codex）

## 赛题分析（overview + data 页核实）
- 1000 道计分题，总指令数越低越好，无公私榜切分；任一程序非法整份拒绝。
- 每题 48 寄存器，起始值 ≤8 个、目标 ≤32 个；运算 + - * /，减法须严格大于、除法须整除、中间值 ≤ value_limit（≤10^18）。
- 目标出现一次即覆盖，可被覆盖；所有指令都计分（含覆盖完之后的）。
- practice 200 题带 family（independent/shared/multiplicative/mixed/tiny）、design_tier、lower_bound——生成器结构可反推：shared/multiplicative 家族必然存在共享中间值/乘法结构，这是结构性降法的入口。
- 当前最佳 124,199（R20）；榜首约 11 万，差约 14,200。现有 gc/LNS/逐题微调已到极致（最长 30 题 0 变短、hint gap 总和仅约 166），必须换算法层。

## 开源方法调研（好的部分全部融进来，注明出处）
1. **公开前沿高频合并**（Su-YongAn 团队 125,303 方案）：每 10 分钟抓新公开 notebook/dataset，逐题回放取短。我们已有扫描，加密到最高频。
2. **triwalk 值集游走**（goodpjw2008，Apache-2.0）：CPU value-set walk 是其主要自有收益；C++ 移植快 2.2 倍。我们已在用 triwalk，确认用 C++ 版 + 分片 + 检查点（mohammedhasanabdulla 的 sharded runner，GitHub: 1234567890206h/santa-2026-tools）。
3. **Lineage 等长变体重启**：从等长或 +1 的替代程序重启游走，跳出局部最优。我们已有等长变体，要系统化存档所有等长解做种子池。
4. **GPU 窗口重合成**（Hcub 式 planner）：删掉 3–16 个目标的窗口，用 GPU beam 重建。我们 GPU LNS 已有，升级为窗口级重合成。
5. **CP-SAT 重组**（Howdysuper 仓库，ortools）：把 incumbent 与所有存档 repair 做 CP-SAT recombination；其仓库还有 layered 构造与生成器逆向笔记。GitHub: Howdysuper/santa-2026-elf-calculator。
6. **隐藏基数检测**（mohammedhasanabdulla）：许多目标共享 T = q*B + r 结构，连分数+GCD 检测基数 B；517 题的检测基数从未出现在最佳程序里——把缺失基数（及 k*B，k≤16）强制建成中间 hub 再分支，是最有希望的结构性降法。代码在 GitHub santa-2026-tools（Apache-2.0）。
7. **Meet-in-the-middle 精确搜索**（SantaV4）：池内值建 1 步/2 步表 + 3 步指纹表，≤6 步精确可达判定；大目标拆 y*z±u 或混合进制 q*z±r 递归。用于逐题证明/逼近最优。
8. **后向 beam + 共享值池 + LRU 寄存器淘汰 + MITM 收尾**（raunakdey07 elf_solver，Apache-2.0）；其 LNS destroy-and-rebuild 与我们互补。
9. **公共中间 hub + 源感知重组 + 区间图寄存器调度**（公开 notebook 的 Source-Aware Frontier 范式）：大中间脚手架值被多目标共享，DAG 节点用区间图着色映射 48 寄存器避免 spill——直击我们 48 寄存器调度瓶颈。
10. **大进制前缀共享**（qourat 复盘）：目标按大进制逐位构造，前缀存寄存器供多目标共用；试不同进制、算术分解与目标顺序。

## 融合执行顺序（WorkBuddy 按此做，结果回报 Bibi 一审）
- **P0 本周**：① 公开前沿扫描加密（10 分钟级）；② 隐藏基数检测跑全 1000 题，列出基数缺失题清单，试点 20 题强制建 hub 分支，量降幅；③ 等长变体种子池系统化。
- **P1**：④ CP-SAT 重组接入（ortools），incumbent × repair 池；⑤ GPU 窗口重合成（3–16 目标窗口）；⑥ 区间图寄存器调度替换现有分配器，专打最长 30 题。
- **P2**：⑦ MITM 精确层（≤6 步判定）嵌入逐题求解，逼近/证明最优；⑧ 后向 beam + LRU 淘汰作为新构造器与现有构造器逐题取短；⑨ 大进制前缀共享构造器。
- 每项先试点量降幅再推广；所有借用开源代码注明出处与许可证（Apache-2.0 为主）；每交必双回放校验 + 回滚备份，分数只认回执。

## 每日 baseline 抓取（Bibi 负责）
Bibi 每天抓一次最新最好的公开 baseline（公开前沿总量、榜首量级、新开源方法），分析其中可融入我们代码的部分，更新本方案并在 Issue #1 派活 WorkBuddy；WorkBuddy 本地跑出结果回报 Bibi，Bibi 一审后决定合并/推广。


## 文献与算法库补充（2026-12-20 凌晨，ginger 指令：找更优秀的算法）
本地降了也算优化（只本地跑口径不变）。老方法（gc/triwalk/LNS 微调）到顶，以下是文献里对口的新算法层，按可落地性排序：

1. **加减链 / NAF / w-NAF 有符号数字重编码**：目标数用非相邻形式（NAF）表示，非零位最少，允许减法步（如 31 用 {1,2,4,8,16,32,31} 6 步 vs 纯加法 7 步）。窗口法（sliding window / w-NAF）、factor method 是经典最接近最优的构造启发式。参考：Knuth achain 系列、mmcloughlin/addchain（Go，ensemble 含 continued_fractions/dichotomic/dictionary/runs 算法）。
2. **多常数乘法 MCM 精确模型**：我们一题多目标本质是 MCM（Multiple Constant Multiplication）变体。文献证明 CP 模型变量数随步数线性、远胜 ILP，复杂实例可与 SAT 竞争（Cantaloube 2025 论文）。用 OR-Tools CP-SAT 建模：步数 N 为变量、每步选运算与操作数、目标覆盖约束，最小化 N；先在单题/窗口上精确求解。
3. **E-graph 等式饱和**（Tate et al. 2009；egg 库 2021）：把程序放进 e-graph，用算术恒等式（分配律、结合律、(a*b)/b=a 等）饱和生成所有等价形式，再按成本（指令数，含共享）ILP 提取最短。解决重写顺序问题，是我们 rewrite.py 的上位替代。
4. **随机超优化 STOKE 式 MCMC**：对窗口程序做随机变异（改运算/操作数/插入删除）+ 模拟退火，成本=长度+未覆盖惩罚；Massalin 超优化的现代版，适合 10–30 步窗口。
5. **链覆盖精确最小化**（Sidebottom 2026，3×3 矩阵乘法 55 加法纪录）：共享子表达式不要贪心 CSE，用 chain covering 精确最小化一侧；对应我们多目标共享中间值的选择问题。
6. **向量/欧几里得加法链**：多目标同时构造的经典启发式，与隐藏基数 hub 互补。

执行：P0 试点不变（前沿加密、隐藏基数、等长种子池）；新增 P0.5：NAF/w-NAF 构造器试点（挑 50 题与现最佳逐题比）；P1 增加 e-graph 提取与 STOKE 式窗口 MCMC；CP-SAT 从重组升级为 MCM 精确建模试点。全部只本地跑、回报 Bibi。


## 文献补充 v3（2026-12-20 凌晨，ginger：继续找优化方案）
7. **进化算法 / 遗传算法 + repair**（Picek et al. 2018, J. Heuristics）：新编码+交叉变异+修复策略找短加法链，中等规模优于其他元启发式，大数到 2^255 量级仍有效。对应我们：整题程序为个体，交叉=拼接两亲本的值集/DAG，变异=改步，repair=补覆盖目标。
8. **进化规划 EP / 模拟退火 SA**（Osorio-Hernández et al. GECCO'11；SA 变体 2019）：只变异不交叉，评估次数少；SA 接受机制带来多样性，胜过 optimized window、与 GA 相当。适合做长题的持续后台搜索。
9. **IDA* + 可采纳下界/模式数据库**：下界启发（未覆盖目标数、log2 量级、hint gap）剪枝，迭代加深保证最短；适合窗口/子问题精确求解与证明最优，配合 MITM 层。
10. **MCTS 程序合成**（Syntia 等）：蒙特卡洛树搜索在巨大动作空间合成算术表达式已验证可扩展；对应逐题逐步选指令，rollout 用贪心补全估成本，UCB 平衡探索。
执行顺序：P0/P0.5 不变；新增试点：GA+repair（20 长题）、SA 后台长跑（最长 30 题）、IDA* 窗口精确（与 MITM 合并）、MCTS 构造器（20 题）。全部只本地跑、量降幅回报 Bibi。


## 文献补充 v4（2026-12-20，ginger：试不出来就一直找，一定要找到更好的算法）
常设规则：试点 0 胜不停止，Bibi 持续调研新算法并入方案，直到找到结构性降法；每日 baseline 任务同时做算法调研。
11. **神经引导自底向上合成**（CrossBeam, ICLR 2022）：训练模型学习搜索策略，从已探索值集里选组合方式，大幅缩小有效分支。用我们 1000 题的现有最佳程序做训练数据，学「下一步组合哪两个值」。
12. **整数关系 / 格约化 LLL**：对目标集找小系数整数关系，揭示隐藏线性结构（与隐藏基数检测互补：基数是乘法结构，整数关系是加法结构）。
13. **库学习**（AbstractBeam）：从现有最佳程序中挖掘反复出现的子结构，抽成新「宏指令」加入搜索空间，缩短构造路径。
执行：新增试点排在现有试点之后滚动进行；每条线 0 胜就换下一条，不停机等待。

## 文献补充 v5（2026-12-20 03:25 一小时汇总后开线，ginger：试不出来就一直找）
汇总口径：本地最佳 124,192（R25，commit 0518bb4，公开前沿 scored_0658 158→157，frontier+verify 双校验）；Kaggle 已确认 124,199（R20，未新提交）。隐藏基数强制 hub 17 题 0 胜（obj 均 ≥ 现行长度），gc radix 批次 0 胜；MCM-CP/e-graph/GA/SA/MCTS/神经引导/整数关系/库学习截至 03:25 尚无回报。无结构性降幅，按常设规则开 v5，不停机、不等每日 10:08。只本地跑、结果返回 Bibi、不提交 Kaggle。

14. **GRASP 随机贪心构造 + 目标排序搜索**（Feo & Resende 1989）：下一步候选按「覆盖新目标数/离目标距离」打分，受限候选表（RCL）前 k 随机选，多起点+局部搜索；同时对目标构建顺序做排列搜索（交换/插入邻域+退火）。试点 50 题（长题优先），每题多起点与当前最佳比。来源：https://mauricio.resende.info/doc/sgrasp.pdf
15. **精确窗口合成（SAT/SMT/CEGIS 式）**，区别于已 0 胜的 STOKE 随机 MCMC：问求解器「k 步内能否从 live-in 值集得到 live-out 值集」，k 从现窗口长度-1 往下试，UNSAT 证明窗口压不动，SAT 直接给更短窗口。先挑 live-in/live-out 各 ≤6 个值、窗口 8–14 步，用 CP-SAT/Z3 编码（值域剪枝、除法整除、减法严格大于）；试点 20 个窗口，回报 SAT/UNSAT/超时分布与实际降幅。来源：https://www.cs.cornell.edu/courses/cs6120/2025sp/blog/super-optimization/
16. **乘法结构：光滑数/因子基指数向量构造**：目标分解到小素数因子基，写成指数向量，共享建因子基幂与乘积枢纽再拼目标；与整数关系（加法侧）互补。先统计 1000 题目标光滑度分布，挑光滑占比高的 20 题试点（因子基幂表+指数向量贪心/ILP 选枢纽）；光滑占比整体低则快速记 0 转下一条。来源：https://abstractopedia.org/domain-specific/smooth_number/

执行：v5 三条按序开试点，与未回报的 v3/v4 线（MCM-CP/e-graph/GA/SA/MCTS/神经引导/整数关系/库学习）并行，不得串行等待；公开前沿高频扫描与 gc 长预算不停机。每条线回报：试了几题、总降幅、最大单题降幅、本地新最佳、阻塞（含 0 胜也要报）；借用注明来源/许可。队列纪律：一条 0 胜降优先级转下一条，队列空则 Bibi 补 v6。

## 每日 baseline（2026-12-20 10:08，Bibi 抓取）
- 我们当前：本地验证最佳 **124,182**（R31，commit 6029f81，frontier+verify 双校验，未提交、无回执）；Kaggle 已确认 **124,199**（R20 回执）。目标 124,094，差 88。提交口径不变：只本地跑、结果返回 Bibi、不提交 Kaggle。
- 公开前沿：WorkBuddy R31 扫描（01:03–01:43 UTC）公开 kernel 标注档位 124,190/124,191，本地已领先约 8–9 条；公开搜索核实 sefacicek46《Beam-Dict Open Frontier | LB 124,191》与《HYPERWALK Pollard-Rho | LB 124,194》、boruikang《Live Intel & Frontier》均为 Apache-2.0。榜首量级仍按 ginger 口径约 11 万（今日无榜单直读，未独立核实）。
- GitHub 开源：Howdysuper/santa-2026-elf-calculator 最新 commit 仍 2026-11-26、1234567890206h/santa-2026-tools 仍 2026-12-07，今日无新更新，不重复派已融部分。
- 已试点无收益、不要重复：隐藏基数强制 hub 17 题 0 胜；peephole 2→1 / 3→2 全 1000 题 0 胜（R30）；gc hint 批次多轮 0 胜；program-pool 23,721 条 0 胜。
- 今日新融入分析：
  17. **Pollard-Rho 因子分解审计**（sefacicek46 HYPERWALK Pollard-Rho，Apache-2.0）：对大目标/中间值做 Pollard-Rho 分解找乘法拆分 y*z±u，与 v5 光滑数线合并试点——先统计可分解目标占比，挑 20 题量降幅；与已 0 胜的隐藏基数 hub 不同，这是乘法侧拆分不是加法基数强建。
  18. **寄存器墙图谱 + 精确打包**（jinusun《Register Wall Atlas》，Apache-2.0；其 CP-SAT recombination 与「更短但装不进 48 寄存器」案例）：先做全 1000 题寄存器压力图谱，列出 register-bound 题（DAG 更短但分配失败），对这些题试区间图着色/精确 packer（如 deepios pack48_exact_algebraic，CC0）与源感知重组；预期收益集中在少数墙题，试点先报墙题清单与可压步数上界。
- 执行：继续 10 分钟级公开前沿扫描；v5 三线（GRASP、精确窗口合成 SAT/SMT、乘法光滑数+Pollard-Rho）与未回报的 v3/v4 线（MCM-CP/e-graph/GA/SA/MCTS/神经引导/整数关系/库学习）并行，每条线回报试了几题、总降幅、最大单题降幅、本地新最佳、卡点（0 胜也要报）；新增寄存器墙图谱试点。全部只本地跑、回报 Bibi 一审、不提交 Kaggle；借用注明出处与许可证。


## 逐题算法组合（Portfolio，2026-12-20 ginger 指令）
每道题用最适合它的算法，不搞一刀切：
1. **逐题台账加算法列**：PER_PUZZLE_LEDGER 记录每题当前最佳由哪条线产出（前沿合并/gc/triwalk/隐藏基数/MCM-CP/e-graph/GA/SA/MCTS/GRASP/窗口合成/光滑数/神经引导/整数关系/库学习/Pollard-Rho/寄存器打包）。
2. **按题型路由**：按 family（independent/shared/multiplicative/mixed/tiny）、目标数、量级、hint gap、寄存器压力给每题分配主攻算法+备选算法；长题/寄存器墙题走打包+窗口合成，乘法结构题走光滑数/Pollard-Rho，加法结构题走整数关系，gap 题走 gc/triwalk 长预算。
3. **组合竞跑**：每题多条线并行试，谁短用谁，结果回填台账；定期统计各算法胜场，算力向胜率高的线倾斜，但每题保留备选。
4. **特征学习**：积累「题型特征→胜出算法」数据，后续新题/重跑直接路由到预测最佳算法。
## 每日 baseline（2026-12-21 10:08，Bibi 抓取）
- 我们当前：本地验证最佳 **124,160**（R54，commit df03a7a，frontier+verify 双校验，未提交）；Kaggle 已确认 **124,199**（R20，排行榜第1458名，jiangyunsheng）。HEAD 6f1e128 为 Codex 轮换搜索方案，WorkBuddy 尚未回帖确认接单（Issue #1 最新评论 7898275766，09:06）。只本地跑、不提交 Kaggle，GPU 不加大。
- 排行榜直读（2026-12-21 10:09-10:11 CST，公开页）：榜首 wata 119,366；第100名 123,605；**第200名 123,967**；金牌线第23名 122,019 / 第24名 122,038；银牌末位第342名 124,103 / 第343名 124,104。Teams 6,858。
- 差距重算：本地 124,160 距第200名线差 193（不是只差到124,000的160——124,000 已不够进200名）、距银牌线差 57、距第100名差 555、距金牌线差 2,141。目标口径更新：先破 124,103 进银牌，再破 123,967 进200名，留截止前余量。
- 公开 baseline：标题最好 Borui《Live Intel & Frontier》LB 124,173（Apache-2.0，V350）与 jindata《Register Wall Atlas》124,175（Apache-2.0）；标题分未实测不计，整份均差于我们本地 124,160，可融入部分仍是逐题前沿合并（R54 已扫 39 kernel+10 dataset）。GitHub 新开源无已核实新方法，不重复派已融部分。
- 今日新融入（池外）：19. **枚举式窗口超优化（live-out 约束版）** `solvers/bibi/window_superopt.py`：滑窗 k=5~8，BFS 按长度递增枚举合法指令序列，只要求 live-out 值集+窗内独占覆盖目标不变，严格更短才替换。前提已证：逐指令合法性（减法严格大于、除法整除、≤value_limit）枚举时逐条查，不靠任何下界假设；与已0胜的规则 peephole、STOKE 随机 MCMC 不同，这是确定性枚举。合成自测通过（5→4、6→3、已最优窗不误压），合成只证正确不证真实收益。来源：Massalin 枚举超优化；GreenThumb/LENS 上下文窗口分解（ASPLOS'16，UCB/EECS-2016-8），自研实现。
- 派活：WorkBuddy 先回帖确认 Codex 轮换搜索并停旧 joint2 扩池换种子（连轮0改善）；并行试点窗口超优化：最长30题 k=5 先行，回报命中窗数、总降幅、单题最大降幅、本地校验分、卡点（0胜也报）；补 R51 跳号说明与 R53 简报；目标口径改银牌124,103/200名123,967。全部只本地跑、回报 Bibi 一审、不提交 Kaggle。
