# WINDOW_RESYNTH_R111｜连续窗口精确重合成小对照（2026-12-26 18:00）

- 父版 R106 冻结24题（submission 60369946 = local-verified-123828，L=4,018）。
- 窗口：连续长度 {8,10,12} × 位置 {0,25%,50%,75%} → **288 windows**；`live_in`=窗口前产生且窗口/之后仍被读的值集；`required`=窗口产出且之后仍被读或目标的值集（多目标）。
- 替换：用 `live_in` 产 `required`，长度 ≤w−1；`|live_in|+repl≤48` 的寄存器上界检查（非完整重排，见限制）。
- **合成正控**（`WINDOW_RESYNTH_R111_SELFTEST.json`）：exact BFS 5→4、6→3、已最优窗不误压；bounded BFS 5→4 且 values ok。
- **有界 pilot**：`window_resynth.py` bounded BFS `state_cap=6000, branch=32`，总预算≤90 CPU s：
  - **windows 257**（样本288，90s 截止）、**tried 192**、**truncated 128**、**skipped(|live_in|+w−1>48) 64**、**wins=0**、**CPU 90.02 s**。
  - 另两档小预算同样0胜：state_cap400/branch16 → 288窗/220 tried/11.52s；1500/24 → 288/220/30.66s。
- **0 胜→停该变体、不扩1000题**。覆盖限制：BFS 有界（128/192截断），288窗中31个未轮到、64跳过高寄存器上界；仅值集+寄存器上界，未做完整48寄存器调度/回放；未试>12窗或长链级联。
