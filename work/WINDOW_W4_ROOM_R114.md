# WINDOW_W4_ROOM_R114｜修正版窗口重合成：宽度4 room 穷尽扫描（2026-12-27 00:00–00:20）

- 父版：**123,728**（R114，candidate sha 018c2815…）。
- 规则（Muse 8092074562/8092129707）：true_livein、need≤width−2、width=4 room；总体 15,236 窗口/941 题（上一版 123,758 为 15,201/941；因父版 5 题变短，窗口数差 35）。不跑全入口值臂、不跑 borderline、不跑 width8–12 单向 BFS。
- 采样：seed **20261227**，240 个不同题各随机 1 窗（共 240 窗）。
- **合成正控**（`WINDOW_W4_ROOM_R114_SELFTEST.json`）：live_in {2,3}, required {5,6}, need=2 → 2 步替换（2+3=5,2*3=6，<4），independent_verify replay_ok true。
- **正式有界扫描**（exhaustive BFS 深度3；单窗 state cap 200,000；总 CPU cap 90s）：
  - **attempted/completed 77**；**truncated 70**；**fully exhaustive 7**；**未轮到 163**；
  - states_total 491,652；max_states 177,561；
  - **wins=0**；CPU：scan 5.27 s + search 84.97 s = **90.23 s**。
  - 覆盖限制：90s 硬上限内只覆盖 77/240（其中 70 个触 200k 状态上限）；**未达「240个全穷尽 0 胜」的停线门槛**，不宣称该线正式停线、不扩到 1000 题。另：开发期两次未限/校准试跑（121.36 s、96.95 s）已弃用，未计入正式结果（如实披露）。
- 副线 width5 双向搜索：本轮未跑（主线上限用满，按顺序执行不并行烧）；下一轮可先做合成正控再跑 scored_0831/0916 两窗。
