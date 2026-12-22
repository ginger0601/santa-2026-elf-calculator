# 现成算术/程序合成生成器桌面审计（DSH，2026-12-23 01:55）

> 状态：**仅桌面调研，未启动任何训练/试点、未花 CPU/GPU/token 算力测试**。Bibi `7961493075` 说明该派活待 ginger 批准。本文件供批准前参考；按该派活的 5 条标准先做审计。

## 候选逐项

| 项目 | 许可/来源 | 输入/输出与训练要求 | 适配到 Santa 2026 要改什么 | 预估成本/风险 | 前提证明（能否比现有 beam/triwalk 更短） | 结论 |
|---|---|---|---|---|---|---|
| **CrossBeam**（ICLR'22） | Apache-2.0（原 `google-research/crossbeam`） | Python/PyTorch 1.10+CUDA、torch-scatter；需先在 BUSTLE/Logic 合成训练数据并训练神经搜索策略；输入为 spec/DSL 的 bottom-up 枚举状态，输出程序；仓库带预训练模型 | 新 DSL（整数、48 寄存器、+−×÷/整除/正减/上限）；重写执行器、bottom-up 候选生成、状态特征、动作空间；合成新的 (task, program) 训练数据；寄存器调度不在原方法里 | 训练数据生成 + 模型训练（GPU 小时级到十小时级；本机只有 6h 总 GPU 配额且已用 2.35h）+ 工程 1–3 天；需要为 1000 题重新验证 | 原论文只在字符串/逻辑域有效；在 1e18 整数、无循环无条件的寄存器 DAG 上**没有证据**。我们已有 beam/triwalk 长预算穷举也 0 胜；神经引导只省枚举，不会弥补 DSL 与调度缺失 | **不过门槛，不试点** |
| **DreamCoder**（PLDI'21） | MIT（`ellisk42/ec`） | OCaml 栈；wake-sleep 库学习 + 神经识别器；需任务分布与训练/迭代；输入是任务 spec，输出程序及学习到的库 | 新 DSL/类型系统/任务生成器；库学习要反复搜索；还要 48 寄存器调度和整数上限约束；训练/迭代重 | 最重（OCaml 环境、库搜索与神经训练；GPU/CPU 数小时以上；若把 1000 题作为任务分布要保证测试不泄漏）；>1 天 | 其收益来自重复子程序抽象；但本竞赛程序是单题一次性 DAG（跨题不共享常量/子式），在题内有 30 个互异目标；**没有可复用库的先验**，前提不成立 | **不建议** |
| **AbstractBeam**（NeurIPS'24） | 代码公开（`jzenkner/AbstractBeam`，仓库未见明确许可文件；需引用/确认） | PyTorch 2.2.1+torch-scatter、Python3.8；需合成训练数据并训练 neural search policy；为 LambdaBeam 的 DSL Enhancement/library learning | 同 CrossBeam 的新 DSL+训练数据；LambdaBeam 是列表操作 DSL，离整数寄存器 DAG 更远；库学习得看整数算术重复；仍需调度器 | 训练/适配成本同量级或更高；许可未明是硬阻塞 | LambdaBeam 列表域上的收益无法外推到 1e18 算术；没有先验/初步证据 | **不过门槛，不试点** |
| **STOKE / Souper / egg / egglog 等超级优化器** | 各异（STOKE Apache?；Souper Apache-2.0；egg MIT） | 面向 x86/LLVM 位向量/等式饱和；STOKE 随机超级优化；Souper 基于 SMT；egg 需等式规则库 | 可写整数 DAG 的等式饱和/重写规则，但需自己定义规则；不是整题构造器；更像是已有 `rewrite/peephole` 的加强版 | 规则工程 1–2 天；CPU 可控，但不能保证覆盖 48 寄存器调度 | 只能重写已有结构，**不能从题面独立构造**；我们的 R42 九个审计（死码、重复值、窗口、拼接…）均 0 | **不满足「独立构造」**；不优先 |
| **本地已有构造器**（Bos-Coster、GCF、LLL、DBMS、difference chain、rough start） | 本仓库 `solvers/bibi/*` | 不训练；从初值/目标构造 | 已适配过；R42/R58/R73 实测 0 胜（rough start 24/33 缩短但均不及父版） | 低；已证 0 | 仍无法超过当前最佳 | 旧线 0 胜，不重跑 |

## 结论（前置门槛）

1. **三个神经/库学习候选（CrossBeam、DreamCoder、AbstractBeam）都不满足「为什么可能比现有 beam/triwalk 整题重造更短」的前提**：它们分别在字符串/逻辑/列表域、需要任务分布和大量训练；本域是无循环 48 寄存器整数 DAG、30 个巨大互异目标，且已有本地 24 题 beam/triwalk/gc 长预算 0 胜。没有免费午餐。
2. 成本护栏：CrossBeam/AbstractBeam 先要合成训练数据、重写 DSL、训练 neural policy；DreamCoder 还要库学习迭代；GPU 训练会消耗本机仅剩的 3.65h 配额并产生数小时至数天工程；DeepSeek token 约 ¥1.50/h、50 元额度不宽裕。**不建议在没通过前提证明前开训练**。
3. **建议批准后的低成本下一步**（任选其一，仍不抢现有算力）：
   - 先把 CrossBeam 的 **bottom-up 枚举/beam 框架**（不计 neural）拿来做 CPU 小试点：只需把 DSL 换成 48 寄存器整数运算，比较与本地 triwalk/own_swap 的碰撞率；不训练，成本 <0.5 天。
   - 或继续改我们的 own generator（v1 24 题 0 胜；下一步可做 3→2 swap / conflict 扩域 / 更强 scheduling），成本仅 CPU。
4. 若仍需神经训练试点：请先批准「小规模训练数据 + 1 卡 ×1–2h 上限」的预算，并接受它是探索性而不是前提已证；否则不启动。

## 参考

- [CrossBeam README（原仓库 `google-research/crossbeam`）](https://raw.githubusercontent.com/google-research/crossbeam/main/README.md)（PyTorch/torch-scatter、BUSTLE/Logic 合成数据、需训练）
- [CrossBeam 论文 (ICLR'22)](https://arxiv.org/html/2203.10452v1)（字符串/逻辑域）
- [AbstractBeam README](https://raw.githubusercontent.com/jzenkner/AbstractBeam/master/README.md)（torch 2.2.1、需合成数据+训练）
- [AbstractBeam 论文 (arXiv:2405.17514)](https://arxiv.org/html/2405.17514v3)（LambdaBeam/整数列表操作域）
- [DreamCoder 代码 `ellisk42/ec`](https://github.com/ellisk42/ec)（wake-sleep 库学习、MIT）
