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
