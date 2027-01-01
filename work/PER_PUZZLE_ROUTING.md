# Santa 2026 逐题算法路由表（Portfolio，基于本地验证 123,246）

> 来源：`data/regwall_wb123246.json`（以 123,246 程序逐题重算 `frontier.peak_live`，1000 题；基线 `submissions/local-verified-123246/candidate.csv`，SHA-256 `5b01fefde81869ba46dfc0fa79081bf14b73b2c1c439a0cf44cfbca89516ab63`）+ `data/smooth_pollard_wb1128.json`（目标光滑度/Pollard-Rho 可分解审计）。
> 说明：路由是「建议主攻算法」，暂不含每题实际胜出算法归属（逐题 provenance 见 `work/TIER1_RECORDS.md` 三档全扫首档表）；本表仅作路由建议；R104/R105 已按 ginger 新规提交（最新 ref 60824894=123,246）。

刷新统计（基于 123,246；DSH R129）：max peak_live=48；**210 题顶满 48（register-bound）**、**320 题 ≥44**；与 123,514 快照相比变化题：scored_0004 199→195（peak 45→48）、scored_0012 164→159（peak 45→43）、scored_0037 177→172（peak 47→48）、scored_0042 154→152（peak 38→45）、scored_0045 144→143（peak 48→36）、scored_0047 153→152（peak 44→46）、scored_0054 168→164（peak 48→45）、scored_0062 132→128（peak 36→33）、scored_0080 132→131（peak 30→35）、scored_0088 189→187（peak 46→48）、scored_0090 161→159（peak 44→44）、scored_0098 171→166（peak 48→48）、scored_0105 134→133（peak 45→36）、scored_0106 202→201（peak 48→48）、scored_0108 171→168（peak 48→47）、scored_0117 173→164（peak 43→47）、scored_0140 146→142（peak 40→38）、scored_0141 113→112（peak 39→32）、scored_0142 105→104（peak 32→30）、scored_0157 138→136（peak 35→36）、scored_0179 185→181（peak 48→48）、scored_0193 111→110（peak 36→33）、scored_0194 140→137（peak 38→41）、scored_0203 187→186（peak 48→47）、scored_0229 130→129（peak 39→40）、scored_0257 162→160（peak 48→40）、scored_0275 132→131（peak 37→35）、scored_0287 171→169（peak 42→41）、scored_0290 130→129（peak 33→37）、scored_0291 147→145（peak 42→35）、scored_0293 170→169（peak 47→45）、scored_0313 159→156（peak 39→40）、scored_0317 165→164（peak 45→46）、scored_0336 135→134（peak 40→39）、scored_0345 182→175（peak 46→47）、scored_0353 134→133（peak 44→37）、scored_0367 105→104（peak 35→28）、scored_0375 184→179（peak 44→48）、scored_0384 131→130（peak 35→42）、scored_0397 166→165（peak 45→47）、scored_0410 168→165（peak 45→42）、scored_0411 163→159（peak 48→42）、scored_0412 162→160（peak 48→42）、scored_0415 140→138（peak 40→41）、scored_0417 158→156（peak 42→45）、scored_0422 153→150（peak 48→41）、scored_0442 155→152（peak 40→39）、scored_0466 168→165（peak 48→44）、scored_0468 135→134（peak 33→36）、scored_0481 169→164（peak 47→48）、scored_0518 173→169（peak 48→46）、scored_0531 172→163（peak 48→42）、scored_0543 89→88（peak 32→25）、scored_0546 133→132（peak 36→35）、scored_0573 168→159（peak 40→46）、scored_0574 92→91（peak 24→27）、scored_0585 166→163（peak 44→45）、scored_0587 136→133（peak 42→40）、scored_0601 106→105（peak 31→27）、scored_0608 133→131（peak 39→40）、scored_0615 100→98（peak 37→28）、scored_0621 154→151（peak 44→44）、scored_0632 169→168（peak 48→44）、scored_0644 128→126（peak 37→36）、scored_0662 149→146（peak 45→47）、scored_0663 162→161（peak 48→39）、scored_0666 136→134（peak 35→36）、scored_0671 163→162（peak 43→39）、scored_0673 150→145（peak 39→46）、scored_0681 177→176（peak 48→48）、scored_0689 168→164（peak 48→46）、scored_0692 184→177（peak 44→48）、scored_0703 156→155（peak 48→46）、scored_0706 162→160（peak 42→43）、scored_0739 132→131（peak 37→36）、scored_0764 179→171（peak 48→45）、scored_0782 137→135（peak 39→38）、scored_0795 167→162（peak 48→47）、scored_0797 69→66（peak 22→20）、scored_0820 193→191（peak 48→48）、scored_0838 128→125（peak 35→35）、scored_0843 131→129（peak 43→40）、scored_0850 163→162（peak 48→48）、scored_0854 149→144（peak 40→38）、scored_0861 142→140（peak 42→41）、scored_0871 99→97（peak 35→28）、scored_0876 181→173（peak 48→46）、scored_0879 95→94（peak 32→26）、scored_0889 97→96（peak 31→29）、scored_0895 106→105（peak 36→31）、scored_0900 144→143（peak 35→38）、scored_0903 137→135（peak 38→45）、scored_0915 165→161（peak 42→46）、scored_0934 130→129（peak 43→35）、scored_0935 150→146（peak 36→39）、scored_0944 189→188（peak 48→48）、scored_0964 182→175（peak 48→47）、scored_0965 172→169（peak 39→48）、scored_0980 115→114（peak 38→33）、scored_0989 74→72（peak 19→24），逐题明细见 `data/regwall_wb123246.json`。

| id | len | peak_live | register_wall | smooth1000/goals | route |
|---|---:|---:|---|---:|---|
| scored_0001 | 213 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0002 | 227 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0003 | 180 | 46 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0004 | 195 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0005 | 46 | 20 |  | 2/16 | gc/triwalk 长预算 + 窗口改写 |
| scored_0006 | 107 | 38 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0007 | 127 | 43 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0008 | 102 | 40 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0009 | 28 | 8 |  | 6/9 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0010 | 167 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0011 | 104 | 36 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0012 | 159 | 43 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0013 | 160 | 42 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0014 | 24 | 10 |  | 2/6 | gc/triwalk 长预算 + 窗口改写 |
| scored_0015 | 205 | 45 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0016 | 120 | 47 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0017 | 105 | 35 |  | 3/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0018 | 108 | 38 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0019 | 22 | 11 |  | 2/6 | gc/triwalk 长预算 + 窗口改写 |
| scored_0020 | 228 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0021 | 36 | 14 |  | 1/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0022 | 100 | 34 |  | 8/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0023 | 146 | 41 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0024 | 28 | 13 |  | 9/13 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0025 | 114 | 42 |  | 8/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0026 | 164 | 43 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0027 | 99 | 33 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0028 | 116 | 35 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0029 | 34 | 14 |  | 6/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0030 | 173 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0031 | 232 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0032 | 97 | 28 |  | 4/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0033 | 197 | 46 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0034 | 156 | 47 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0035 | 98 | 27 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0036 | 214 | 47 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0037 | 172 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0038 | 131 | 41 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0039 | 101 | 32 |  | 8/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0040 | 158 | 43 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0041 | 113 | 38 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0042 | 152 | 45 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0043 | 200 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0044 | 71 | 25 |  | 21/30 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0045 | 143 | 36 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0046 | 27 | 12 |  | 2/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0047 | 152 | 46 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0048 | 127 | 41 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0049 | 136 | 34 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0050 | 26 | 9 |  | 9/12 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0051 | 259 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0052 | 97 | 32 |  | 11/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0053 | 107 | 44 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0054 | 164 | 45 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0055 | 69 | 19 |  | 2/16 | gc/triwalk 长预算 + 窗口改写 |
| scored_0056 | 24 | 10 |  | 3/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0057 | 200 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0058 | 245 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0059 | 122 | 36 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0060 | 238 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0061 | 4 | 3 |  | 4/4 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0062 | 128 | 33 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0063 | 100 | 32 |  | 6/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0064 | 107 | 35 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0065 | 34 | 14 |  | 5/12 | gc/triwalk 长预算 + 窗口改写 |
| scored_0066 | 36 | 15 |  | 10/12 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0067 | 245 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0068 | 114 | 36 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0069 | 259 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0070 | 113 | 43 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0071 | 100 | 25 |  | 12/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0072 | 99 | 40 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0073 | 107 | 28 |  | 4/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0074 | 194 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0075 | 240 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0076 | 128 | 35 |  | 6/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0077 | 95 | 30 |  | 12/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0078 | 96 | 28 |  | 8/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0079 | 127 | 44 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0080 | 131 | 35 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0081 | 109 | 33 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0082 | 92 | 37 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0083 | 160 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0084 | 37 | 14 |  | 4/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0085 | 84 | 24 |  | 16/31 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0086 | 95 | 30 |  | 8/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0087 | 229 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0088 | 187 | 48 | Y | 2/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0089 | 103 | 28 |  | 6/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0090 | 159 | 44 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0091 | 23 | 9 |  | 6/8 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0092 | 33 | 18 |  | 3/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0093 | 95 | 27 |  | 10/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0094 | 233 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0095 | 31 | 13 |  | 5/8 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0096 | 160 | 43 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0097 | 86 | 28 |  | 7/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0098 | 166 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0099 | 118 | 39 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0100 | 116 | 35 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0101 | 108 | 30 |  | 6/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0102 | 112 | 36 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0103 | 38 | 18 |  | 4/12 | gc/triwalk 长预算 + 窗口改写 |
| scored_0104 | 215 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0105 | 133 | 36 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0106 | 201 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0107 | 229 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0108 | 168 | 47 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0109 | 108 | 37 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0110 | 151 | 48 | Y | 1/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0111 | 185 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0112 | 200 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0113 | 26 | 9 |  | 7/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0114 | 155 | 43 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0115 | 195 | 45 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0116 | 79 | 21 |  | 19/28 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0117 | 164 | 47 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0118 | 95 | 26 |  | 6/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0119 | 192 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0120 | 173 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0121 | 42 | 14 |  | 3/15 | gc/triwalk 长预算 + 窗口改写 |
| scored_0122 | 146 | 46 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0123 | 202 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0124 | 24 | 10 |  | 3/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0125 | 95 | 35 |  | 8/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0126 | 4 | 2 |  | 4/4 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0127 | 95 | 41 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0128 | 98 | 41 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0129 | 252 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0130 | 22 | 11 |  | 2/6 | gc/triwalk 长预算 + 窗口改写 |
| scored_0131 | 86 | 26 |  | 11/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0132 | 91 | 28 |  | 5/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0133 | 196 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0134 | 26 | 9 |  | 5/8 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0135 | 84 | 26 |  | 9/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0136 | 95 | 33 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0137 | 48 | 15 |  | 5/16 | gc/triwalk 长预算 + 窗口改写 |
| scored_0138 | 86 | 30 |  | 12/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0139 | 163 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0140 | 142 | 38 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0141 | 112 | 32 |  | 5/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0142 | 104 | 30 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0143 | 112 | 38 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0144 | 103 | 32 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0145 | 207 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0146 | 243 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0147 | 87 | 30 |  | 16/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0148 | 153 | 43 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0149 | 16 | 7 |  | 6/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0150 | 150 | 37 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0151 | 26 | 11 |  | 9/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0152 | 103 | 33 |  | 6/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0153 | 91 | 30 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0154 | 140 | 42 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0155 | 209 | 46 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0156 | 108 | 35 |  | 3/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0157 | 136 | 36 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0158 | 136 | 44 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0159 | 200 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0160 | 166 | 43 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0161 | 137 | 44 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0162 | 131 | 45 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0163 | 233 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0164 | 106 | 35 |  | 5/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0165 | 226 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0166 | 194 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0167 | 229 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0168 | 253 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0169 | 92 | 30 |  | 8/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0170 | 199 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0171 | 107 | 36 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0172 | 145 | 47 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0173 | 163 | 48 | Y | 2/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0174 | 115 | 35 |  | 6/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0175 | 89 | 32 |  | 6/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0176 | 96 | 35 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0177 | 103 | 36 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0178 | 96 | 28 |  | 12/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0179 | 181 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0180 | 77 | 27 |  | 16/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0181 | 29 | 13 |  | 4/9 | gc/triwalk 长预算 + 窗口改写 |
| scored_0182 | 118 | 40 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0183 | 264 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0184 | 110 | 33 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0185 | 124 | 30 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0186 | 107 | 34 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0187 | 85 | 27 |  | 19/31 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0188 | 87 | 27 |  | 9/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0189 | 111 | 42 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0190 | 106 | 41 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0191 | 100 | 36 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0192 | 111 | 38 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0193 | 110 | 33 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0194 | 137 | 41 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0195 | 105 | 34 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0196 | 24 | 11 |  | 3/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0197 | 104 | 33 |  | 6/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0198 | 190 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0199 | 88 | 27 |  | 8/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0200 | 98 | 31 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0201 | 132 | 34 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0202 | 107 | 34 |  | 5/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0203 | 186 | 47 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0204 | 187 | 44 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0205 | 117 | 41 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0206 | 138 | 43 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0207 | 208 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0208 | 200 | 48 | Y | 1/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0209 | 209 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0210 | 82 | 25 |  | 16/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0211 | 37 | 15 |  | 3/12 | gc/triwalk 长预算 + 窗口改写 |
| scored_0212 | 19 | 7 |  | 6/7 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0213 | 94 | 33 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0214 | 123 | 42 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0215 | 149 | 43 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0216 | 109 | 44 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0217 | 203 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0218 | 260 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0219 | 106 | 34 |  | 5/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0220 | 99 | 33 |  | 9/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0221 | 34 | 13 |  | 5/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0222 | 32 | 14 |  | 5/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0223 | 183 | 45 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0224 | 164 | 46 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0225 | 97 | 32 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0226 | 107 | 35 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0227 | 109 | 35 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0228 | 100 | 31 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0229 | 129 | 40 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0230 | 197 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0231 | 163 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0232 | 149 | 43 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0233 | 32 | 12 |  | 9/12 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0234 | 168 | 42 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0235 | 183 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0236 | 97 | 29 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0237 | 29 | 12 |  | 10/13 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0238 | 125 | 41 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0239 | 159 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0240 | 100 | 28 |  | 10/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0241 | 25 | 12 |  | 5/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0242 | 144 | 45 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0243 | 102 | 40 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0244 | 168 | 45 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0245 | 101 | 31 |  | 5/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0246 | 108 | 47 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0247 | 104 | 35 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0248 | 160 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0249 | 238 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0250 | 20 | 7 |  | 1/6 | gc/triwalk 长预算 + 窗口改写 |
| scored_0251 | 188 | 47 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0252 | 61 | 20 |  | 2/14 | gc/triwalk 长预算 + 窗口改写 |
| scored_0253 | 70 | 22 |  | 1/17 | gc/triwalk 长预算 + 窗口改写 |
| scored_0254 | 194 | 43 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0255 | 255 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0256 | 77 | 23 |  | 7/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0257 | 160 | 40 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0258 | 254 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0259 | 98 | 34 |  | 8/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0260 | 81 | 24 |  | 15/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0261 | 154 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0262 | 190 | 47 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0263 | 203 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0264 | 190 | 48 | Y | 1/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0265 | 171 | 43 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0266 | 99 | 31 |  | 5/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0267 | 103 | 31 |  | 7/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0268 | 178 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0269 | 256 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0270 | 105 | 34 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0271 | 37 | 14 |  | 11/13 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0272 | 21 | 9 |  | 5/7 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0273 | 165 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0274 | 128 | 32 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0275 | 131 | 35 |  | 4/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0276 | 65 | 20 |  | 0/14 | gc/triwalk 长预算 + 窗口改写 |
| scored_0277 | 107 | 35 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0278 | 74 | 27 |  | 13/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0279 | 241 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0280 | 109 | 45 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0281 | 163 | 43 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0282 | 41 | 15 |  | 6/13 | gc/triwalk 长预算 + 窗口改写 |
| scored_0283 | 200 | 42 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0284 | 115 | 40 |  | 5/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0285 | 196 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0286 | 108 | 39 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0287 | 169 | 41 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0288 | 116 | 29 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0289 | 18 | 7 |  | 6/7 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0290 | 129 | 37 |  | 5/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0291 | 145 | 35 |  | 4/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0292 | 45 | 15 |  | 0/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0293 | 169 | 45 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0294 | 135 | 36 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0295 | 105 | 36 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0296 | 37 | 14 |  | 5/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0297 | 109 | 35 |  | 8/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0298 | 88 | 30 |  | 11/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0299 | 86 | 32 |  | 0/14 | gc/triwalk 长预算 + 窗口改写 |
| scored_0300 | 37 | 16 |  | 4/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0301 | 4 | 2 |  | 3/3 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0302 | 115 | 41 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0303 | 189 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0304 | 119 | 39 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0305 | 117 | 36 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0306 | 243 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0307 | 94 | 35 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0308 | 29 | 13 |  | 2/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0309 | 108 | 33 |  | 5/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0310 | 103 | 37 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0311 | 95 | 32 |  | 9/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0312 | 232 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0313 | 156 | 40 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0314 | 165 | 43 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0315 | 208 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0316 | 99 | 34 |  | 6/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0317 | 164 | 46 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0318 | 160 | 37 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0319 | 195 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0320 | 27 | 11 |  | 7/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0321 | 256 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0322 | 161 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0323 | 115 | 39 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0324 | 152 | 39 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0325 | 100 | 40 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0326 | 120 | 42 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0327 | 109 | 39 |  | 4/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0328 | 195 | 46 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0329 | 109 | 36 |  | 5/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0330 | 117 | 43 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0331 | 230 | 47 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0332 | 125 | 43 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0333 | 200 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0334 | 199 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0335 | 163 | 42 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0336 | 134 | 39 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0337 | 106 | 33 |  | 12/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0338 | 164 | 47 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0339 | 82 | 29 |  | 17/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0340 | 95 | 36 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0341 | 111 | 26 |  | 6/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0342 | 190 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0343 | 98 | 26 |  | 6/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0344 | 148 | 42 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0345 | 175 | 47 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0346 | 157 | 43 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0347 | 94 | 38 |  | 5/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0348 | 3 | 2 |  | 2/2 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0349 | 157 | 47 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0350 | 48 | 20 |  | 1/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0351 | 140 | 44 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0352 | 208 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0353 | 133 | 37 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0354 | 114 | 46 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0355 | 103 | 40 |  | 5/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0356 | 76 | 27 |  | 17/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0357 | 211 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0358 | 114 | 35 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0359 | 101 | 33 |  | 10/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0360 | 113 | 29 |  | 7/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0361 | 125 | 44 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0362 | 95 | 36 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0363 | 136 | 44 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0364 | 115 | 36 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0365 | 4 | 2 |  | 2/2 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0366 | 104 | 33 |  | 7/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0367 | 104 | 28 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0368 | 28 | 12 |  | 6/12 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0369 | 196 | 45 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0370 | 248 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0371 | 108 | 39 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0372 | 100 | 32 |  | 4/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0373 | 190 | 47 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0374 | 191 | 45 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0375 | 179 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0376 | 23 | 9 |  | 1/6 | gc/triwalk 长预算 + 窗口改写 |
| scored_0377 | 80 | 28 |  | 16/30 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0378 | 76 | 21 |  | 0/18 | gc/triwalk 长预算 + 窗口改写 |
| scored_0379 | 102 | 29 |  | 9/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0380 | 138 | 45 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0381 | 184 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0382 | 127 | 35 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0383 | 121 | 39 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0384 | 130 | 42 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0385 | 109 | 32 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0386 | 164 | 41 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0387 | 23 | 11 |  | 2/8 | gc/triwalk 长预算 + 窗口改写 |
| scored_0388 | 18 | 9 |  | 6/7 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0389 | 160 | 48 | Y | 1/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0390 | 89 | 37 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0391 | 179 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0392 | 93 | 33 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0393 | 23 | 10 |  | 2/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0394 | 113 | 48 | Y | 6/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0395 | 79 | 28 |  | 12/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0396 | 33 | 14 |  | 2/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0397 | 165 | 47 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0398 | 193 | 46 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0399 | 21 | 9 |  | 10/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0400 | 207 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0401 | 24 | 11 |  | 3/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0402 | 82 | 27 |  | 11/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0403 | 202 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0404 | 94 | 29 |  | 12/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0405 | 256 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0406 | 111 | 47 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0407 | 143 | 42 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0408 | 140 | 39 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0409 | 21 | 8 |  | 9/9 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0410 | 165 | 42 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0411 | 159 | 42 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0412 | 160 | 42 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0413 | 135 | 38 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0414 | 103 | 41 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0415 | 138 | 41 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0416 | 122 | 38 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0417 | 156 | 45 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0418 | 107 | 37 |  | 5/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0419 | 22 | 11 |  | 3/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0420 | 118 | 31 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0421 | 109 | 41 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0422 | 150 | 41 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0423 | 82 | 27 |  | 8/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0424 | 192 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0425 | 22 | 9 |  | 3/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0426 | 127 | 40 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0427 | 113 | 35 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0428 | 186 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0429 | 101 | 31 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0430 | 80 | 28 |  | 15/29 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0431 | 75 | 22 |  | 16/28 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0432 | 106 | 39 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0433 | 115 | 33 |  | 5/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0434 | 95 | 29 |  | 9/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0435 | 115 | 38 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0436 | 105 | 38 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0437 | 121 | 43 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0438 | 170 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0439 | 113 | 39 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0440 | 164 | 43 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0441 | 155 | 41 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0442 | 152 | 39 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0443 | 27 | 17 |  | 7/8 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0444 | 226 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0445 | 214 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0446 | 229 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0447 | 206 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0448 | 191 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0449 | 84 | 25 |  | 11/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0450 | 256 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0451 | 103 | 30 |  | 6/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0452 | 190 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0453 | 106 | 38 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0454 | 194 | 46 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0455 | 25 | 11 |  | 3/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0456 | 102 | 30 |  | 6/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0457 | 109 | 36 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0458 | 132 | 38 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0459 | 77 | 19 |  | 13/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0460 | 151 | 38 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0461 | 28 | 15 |  | 9/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0462 | 104 | 35 |  | 3/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0463 | 94 | 22 |  | 8/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0464 | 71 | 22 |  | 18/29 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0465 | 107 | 31 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0466 | 165 | 44 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0467 | 85 | 28 |  | 13/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0468 | 134 | 36 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0469 | 78 | 23 |  | 8/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0470 | 237 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0471 | 89 | 33 |  | 10/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0472 | 21 | 6 |  | 9/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0473 | 24 | 10 |  | 7/9 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0474 | 79 | 25 |  | 14/28 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0475 | 172 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0476 | 187 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0477 | 125 | 39 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0478 | 74 | 29 |  | 0/12 | gc/triwalk 长预算 + 窗口改写 |
| scored_0479 | 104 | 31 |  | 9/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0480 | 129 | 33 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0481 | 164 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0482 | 164 | 48 | Y | 1/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0483 | 156 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0484 | 114 | 34 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0485 | 2 | 1 |  | 1/1 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0486 | 95 | 29 |  | 7/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0487 | 25 | 12 |  | 3/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0488 | 121 | 37 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0489 | 128 | 39 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0490 | 4 | 3 |  | 3/3 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0491 | 163 | 47 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0492 | 31 | 14 |  | 4/9 | gc/triwalk 长预算 + 窗口改写 |
| scored_0493 | 207 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0494 | 195 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0495 | 94 | 36 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0496 | 104 | 47 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0497 | 156 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0498 | 113 | 36 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0499 | 109 | 40 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0500 | 75 | 30 |  | 12/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0501 | 107 | 44 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0502 | 148 | 40 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0503 | 76 | 26 |  | 9/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0504 | 162 | 48 | Y | 1/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0505 | 102 | 31 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0506 | 103 | 38 |  | 7/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0507 | 151 | 46 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0508 | 171 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0509 | 114 | 37 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0510 | 81 | 25 |  | 8/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0511 | 227 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0512 | 117 | 36 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0513 | 130 | 38 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0514 | 199 | 46 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0515 | 26 | 13 |  | 4/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0516 | 134 | 34 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0517 | 128 | 44 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0518 | 169 | 46 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0519 | 81 | 28 |  | 17/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0520 | 160 | 45 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0521 | 110 | 43 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0522 | 80 | 28 |  | 10/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0523 | 101 | 33 |  | 5/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0524 | 106 | 34 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0525 | 98 | 29 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0526 | 196 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0527 | 192 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0528 | 120 | 44 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0529 | 113 | 36 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0530 | 142 | 36 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0531 | 163 | 42 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0532 | 72 | 29 |  | 22/31 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0533 | 102 | 34 |  | 5/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0534 | 104 | 43 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0535 | 106 | 36 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0536 | 228 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0537 | 2 | 2 |  | 2/2 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0538 | 159 | 46 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0539 | 83 | 27 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0540 | 154 | 48 | Y | 2/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0541 | 48 | 15 |  | 0/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0542 | 96 | 29 |  | 7/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0543 | 88 | 25 |  | 8/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0544 | 160 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0545 | 99 | 30 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0546 | 132 | 35 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0547 | 97 | 27 |  | 8/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0548 | 33 | 13 |  | 5/9 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0549 | 99 | 33 |  | 7/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0550 | 87 | 38 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0551 | 161 | 39 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0552 | 204 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0553 | 123 | 42 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0554 | 95 | 34 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0555 | 103 | 36 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0556 | 25 | 12 |  | 5/8 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0557 | 101 | 38 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0558 | 104 | 32 |  | 10/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0559 | 31 | 13 |  | 3/8 | gc/triwalk 长预算 + 窗口改写 |
| scored_0560 | 31 | 14 |  | 11/13 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0561 | 88 | 28 |  | 14/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0562 | 82 | 28 |  | 12/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0563 | 95 | 32 |  | 9/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0564 | 24 | 10 |  | 2/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0565 | 199 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0566 | 21 | 9 |  | 7/7 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0567 | 95 | 39 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0568 | 101 | 35 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0569 | 110 | 40 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0570 | 77 | 26 |  | 18/30 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0571 | 161 | 38 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0572 | 209 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0573 | 159 | 46 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0574 | 91 | 27 |  | 10/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0575 | 100 | 32 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0576 | 147 | 44 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0577 | 115 | 42 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0578 | 96 | 36 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0579 | 152 | 47 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0580 | 203 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0581 | 236 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0582 | 152 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0583 | 30 | 10 |  | 8/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0584 | 41 | 15 |  | 5/14 | gc/triwalk 长预算 + 窗口改写 |
| scored_0585 | 163 | 45 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0586 | 77 | 23 |  | 16/30 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0587 | 133 | 40 |  | 5/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0588 | 121 | 33 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0589 | 77 | 25 |  | 13/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0590 | 106 | 37 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0591 | 110 | 30 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0592 | 182 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0593 | 216 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0594 | 196 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0595 | 93 | 29 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0596 | 92 | 39 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0597 | 3 | 2 |  | 3/3 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0598 | 74 | 26 |  | 14/28 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0599 | 115 | 37 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0600 | 3 | 3 |  | 2/2 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0601 | 105 | 27 |  | 7/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0602 | 91 | 34 |  | 10/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0603 | 115 | 34 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0604 | 103 | 25 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0605 | 142 | 45 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0606 | 142 | 39 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0607 | 102 | 37 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0608 | 131 | 40 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0609 | 133 | 39 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0610 | 249 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0611 | 26 | 10 |  | 3/8 | gc/triwalk 长预算 + 窗口改写 |
| scored_0612 | 242 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0613 | 89 | 31 |  | 9/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0614 | 19 | 8 |  | 5/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0615 | 98 | 28 |  | 6/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0616 | 111 | 35 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0617 | 90 | 36 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0618 | 95 | 26 |  | 6/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0619 | 113 | 44 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0620 | 31 | 12 |  | 3/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0621 | 151 | 44 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0622 | 148 | 34 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0623 | 71 | 26 |  | 16/29 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0624 | 98 | 28 |  | 3/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0625 | 85 | 26 |  | 10/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0626 | 147 | 47 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0627 | 107 | 41 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0628 | 194 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0629 | 135 | 43 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0630 | 25 | 11 |  | 7/9 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0631 | 102 | 33 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0632 | 168 | 44 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0633 | 152 | 48 | Y | 1/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0634 | 150 | 44 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0635 | 32 | 13 |  | 5/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0636 | 234 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0637 | 28 | 10 |  | 5/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0638 | 247 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0639 | 98 | 37 |  | 5/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0640 | 184 | 47 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0641 | 102 | 36 |  | 7/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0642 | 107 | 29 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0643 | 120 | 42 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0644 | 126 | 36 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0645 | 165 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0646 | 121 | 42 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0647 | 194 | 46 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0648 | 88 | 25 |  | 5/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0649 | 105 | 36 |  | 6/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0650 | 26 | 12 |  | 3/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0651 | 119 | 42 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0652 | 87 | 31 |  | 13/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0653 | 128 | 39 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0654 | 30 | 10 |  | 11/12 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0655 | 239 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0656 | 30 | 13 |  | 7/12 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0657 | 87 | 32 |  | 6/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0658 | 155 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0659 | 78 | 30 |  | 19/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0660 | 158 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0661 | 209 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0662 | 146 | 47 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0663 | 161 | 39 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0664 | 197 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0665 | 84 | 26 |  | 6/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0666 | 134 | 36 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0667 | 116 | 35 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0668 | 98 | 25 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0669 | 107 | 39 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0670 | 154 | 38 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0671 | 162 | 39 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0672 | 48 | 14 |  | 0/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0673 | 145 | 46 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0674 | 101 | 36 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0675 | 112 | 35 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0676 | 6 | 3 |  | 4/4 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0677 | 209 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0678 | 150 | 42 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0679 | 101 | 29 |  | 8/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0680 | 175 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0681 | 176 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0682 | 245 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0683 | 116 | 38 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0684 | 93 | 29 |  | 6/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0685 | 163 | 43 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0686 | 85 | 29 |  | 9/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0687 | 211 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0688 | 147 | 36 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0689 | 164 | 46 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0690 | 245 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0691 | 118 | 35 |  | 10/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0692 | 177 | 48 | Y | 2/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0693 | 117 | 38 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0694 | 138 | 45 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0695 | 100 | 36 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0696 | 71 | 23 |  | 13/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0697 | 93 | 39 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0698 | 200 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0699 | 112 | 32 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0700 | 155 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0701 | 26 | 12 |  | 3/8 | gc/triwalk 长预算 + 窗口改写 |
| scored_0702 | 197 | 45 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0703 | 155 | 46 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0704 | 107 | 31 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0705 | 106 | 34 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0706 | 160 | 43 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0707 | 79 | 25 |  | 15/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0708 | 132 | 36 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0709 | 99 | 27 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0710 | 99 | 26 |  | 6/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0711 | 20 | 8 |  | 5/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0712 | 164 | 45 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0713 | 90 | 32 |  | 10/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0714 | 135 | 46 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0715 | 116 | 38 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0716 | 104 | 31 |  | 8/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0717 | 105 | 30 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0718 | 108 | 37 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0719 | 235 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0720 | 29 | 10 |  | 8/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0721 | 4 | 2 |  | 3/3 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0722 | 114 | 34 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0723 | 86 | 27 |  | 16/31 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0724 | 151 | 43 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0725 | 190 | 46 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0726 | 132 | 38 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0727 | 72 | 26 |  | 14/28 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0728 | 237 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0729 | 256 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0730 | 104 | 36 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0731 | 119 | 40 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0732 | 106 | 35 |  | 4/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0733 | 85 | 31 |  | 0/14 | gc/triwalk 长预算 + 窗口改写 |
| scored_0734 | 128 | 34 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0735 | 97 | 31 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0736 | 108 | 33 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0737 | 99 | 35 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0738 | 96 | 29 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0739 | 131 | 36 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0740 | 112 | 33 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0741 | 113 | 42 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0742 | 165 | 45 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0743 | 93 | 32 |  | 11/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0744 | 257 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0745 | 163 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0746 | 112 | 41 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0747 | 134 | 38 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0748 | 212 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0749 | 81 | 24 |  | 9/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0750 | 99 | 32 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0751 | 186 | 45 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0752 | 87 | 33 |  | 15/29 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0753 | 83 | 31 |  | 16/29 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0754 | 156 | 41 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0755 | 91 | 35 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0756 | 133 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0757 | 116 | 32 |  | 5/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0758 | 95 | 32 |  | 6/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0759 | 165 | 48 | Y | 3/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0760 | 96 | 30 |  | 5/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0761 | 87 | 29 |  | 14/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0762 | 248 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0763 | 83 | 27 |  | 1/14 | gc/triwalk 长预算 + 窗口改写 |
| scored_0764 | 171 | 45 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0765 | 169 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0766 | 195 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0767 | 99 | 34 |  | 6/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0768 | 92 | 37 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0769 | 94 | 27 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0770 | 109 | 39 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0771 | 241 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0772 | 104 | 25 |  | 5/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0773 | 38 | 16 |  | 0/8 | gc/triwalk 长预算 + 窗口改写 |
| scored_0774 | 256 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0775 | 111 | 40 |  | 2/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0776 | 205 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0777 | 34 | 15 |  | 7/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0778 | 109 | 37 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0779 | 111 | 40 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0780 | 243 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0781 | 224 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0782 | 135 | 38 |  | 1/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0783 | 100 | 32 |  | 8/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0784 | 208 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0785 | 94 | 27 |  | 8/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0786 | 225 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0787 | 88 | 23 |  | 8/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0788 | 200 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0789 | 117 | 43 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0790 | 192 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0791 | 117 | 39 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0792 | 107 | 37 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0793 | 185 | 48 | Y | 1/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0794 | 114 | 38 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0795 | 162 | 47 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0796 | 204 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0797 | 66 | 20 |  | 0/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0798 | 2 | 2 |  | 2/2 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0799 | 215 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0800 | 70 | 23 |  | 14/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0801 | 90 | 29 |  | 4/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0802 | 156 | 46 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0803 | 111 | 34 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0804 | 100 | 35 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0805 | 108 | 34 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0806 | 81 | 28 |  | 15/28 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0807 | 112 | 38 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0808 | 230 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0809 | 107 | 36 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0810 | 29 | 12 |  | 10/13 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0811 | 78 | 25 |  | 9/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0812 | 92 | 31 |  | 7/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0813 | 203 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0814 | 116 | 39 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0815 | 181 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0816 | 94 | 30 |  | 14/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0817 | 148 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0818 | 21 | 9 |  | 5/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0819 | 195 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0820 | 191 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0821 | 88 | 29 |  | 12/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0822 | 30 | 12 |  | 6/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0823 | 121 | 33 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0824 | 114 | 33 |  | 5/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0825 | 107 | 31 |  | 5/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0826 | 184 | 45 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0827 | 163 | 39 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0828 | 31 | 12 |  | 3/9 | gc/triwalk 长预算 + 窗口改写 |
| scored_0829 | 156 | 47 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0830 | 91 | 29 |  | 6/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0831 | 83 | 25 |  | 9/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0832 | 167 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0833 | 105 | 33 |  | 7/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0834 | 200 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0835 | 98 | 29 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0836 | 167 | 43 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0837 | 209 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0838 | 125 | 35 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0839 | 157 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0840 | 213 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0841 | 114 | 33 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0842 | 25 | 10 |  | 10/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0843 | 129 | 40 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0844 | 240 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0845 | 201 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0846 | 87 | 28 |  | 6/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0847 | 160 | 38 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0848 | 232 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0849 | 163 | 43 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0850 | 162 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0851 | 26 | 12 |  | 5/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0852 | 115 | 42 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0853 | 161 | 48 | Y | 1/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0854 | 144 | 38 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0855 | 61 | 19 |  | 17/28 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0856 | 202 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0857 | 189 | 45 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0858 | 32 | 13 |  | 2/10 | gc/triwalk 长预算 + 窗口改写 |
| scored_0859 | 205 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0860 | 126 | 33 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0861 | 140 | 41 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0862 | 104 | 34 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0863 | 30 | 11 |  | 3/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0864 | 166 | 42 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0865 | 217 | 47 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0866 | 25 | 10 |  | 0/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0867 | 82 | 29 |  | 0/13 | gc/triwalk 长预算 + 窗口改写 |
| scored_0868 | 28 | 13 |  | 11/13 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0869 | 100 | 30 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0870 | 184 | 47 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0871 | 97 | 28 |  | 7/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0872 | 96 | 27 |  | 8/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0873 | 34 | 15 |  | 5/10 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0874 | 27 | 15 |  | 9/13 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0875 | 150 | 44 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0876 | 173 | 46 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0877 | 49 | 15 |  | 7/17 | gc/triwalk 长预算 + 窗口改写 |
| scored_0878 | 137 | 37 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0879 | 94 | 26 |  | 7/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0880 | 32 | 11 |  | 4/9 | gc/triwalk 长预算 + 窗口改写 |
| scored_0881 | 78 | 28 |  | 14/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0882 | 23 | 10 |  | 11/12 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0883 | 7 | 3 |  | 4/4 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0884 | 95 | 27 |  | 12/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0885 | 143 | 33 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0886 | 116 | 39 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0887 | 3 | 2 |  | 1/1 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0888 | 111 | 34 |  | 4/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0889 | 96 | 29 |  | 7/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0890 | 80 | 26 |  | 9/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0891 | 99 | 27 |  | 6/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0892 | 16 | 7 |  | 8/8 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0893 | 110 | 38 |  | 7/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0894 | 105 | 44 |  | 5/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0895 | 105 | 31 |  | 5/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0896 | 127 | 41 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0897 | 33 | 15 |  | 5/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0898 | 73 | 21 |  | 0/17 | gc/triwalk 长预算 + 窗口改写 |
| scored_0899 | 193 | 45 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0900 | 143 | 38 |  | 2/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0901 | 17 | 7 |  | 6/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0902 | 199 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0903 | 135 | 45 |  | 3/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0904 | 106 | 41 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0905 | 215 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0906 | 193 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0907 | 103 | 34 |  | 11/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0908 | 28 | 12 |  | 6/9 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0909 | 111 | 37 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0910 | 30 | 12 |  | 3/8 | gc/triwalk 长预算 + 窗口改写 |
| scored_0911 | 74 | 25 |  | 0/18 | gc/triwalk 长预算 + 窗口改写 |
| scored_0912 | 196 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0913 | 25 | 11 |  | 10/11 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0914 | 35 | 12 |  | 4/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0915 | 161 | 46 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0916 | 208 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0917 | 192 | 46 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0918 | 198 | 47 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0919 | 117 | 37 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0920 | 128 | 34 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0921 | 153 | 47 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0922 | 21 | 11 |  | 5/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0923 | 135 | 42 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0924 | 101 | 32 |  | 5/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0925 | 113 | 39 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0926 | 20 | 8 |  | 6/7 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0927 | 115 | 36 |  | 3/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0928 | 28 | 13 |  | 3/8 | gc/triwalk 长预算 + 窗口改写 |
| scored_0929 | 107 | 34 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0930 | 76 | 28 |  | 16/31 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0931 | 2 | 2 |  | 1/1 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0932 | 199 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0933 | 110 | 36 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0934 | 129 | 35 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0935 | 146 | 39 |  | 1/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0936 | 134 | 42 |  | 2/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0937 | 24 | 10 |  | 1/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0938 | 99 | 41 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0939 | 205 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0940 | 111 | 33 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0941 | 214 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0942 | 108 | 31 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0943 | 81 | 33 |  | 11/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0944 | 188 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0945 | 28 | 15 |  | 11/13 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0946 | 200 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0947 | 83 | 28 |  | 12/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0948 | 113 | 38 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0949 | 78 | 25 |  | 18/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0950 | 107 | 42 |  | 4/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0951 | 80 | 26 |  | 13/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0952 | 200 | 45 |  | 0/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0953 | 162 | 44 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0954 | 70 | 23 |  | 15/30 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0955 | 77 | 26 |  | 21/32 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0956 | 209 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0957 | 26 | 12 |  | 3/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0958 | 24 | 10 |  | 2/6 | gc/triwalk 长预算 + 窗口改写 |
| scored_0959 | 215 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0960 | 107 | 34 |  | 7/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0961 | 101 | 32 |  | 2/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0962 | 30 | 13 |  | 5/11 | gc/triwalk 长预算 + 窗口改写 |
| scored_0963 | 108 | 37 |  | 2/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0964 | 175 | 47 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0965 | 169 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0966 | 78 | 27 |  | 15/30 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0967 | 95 | 31 |  | 11/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0968 | 148 | 47 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0969 | 136 | 48 | Y | 0/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0970 | 215 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0971 | 17 | 7 |  | 6/6 | 光滑数/Pollard-Rho（乘法侧） |
| scored_0972 | 107 | 35 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0973 | 95 | 32 |  | 3/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_0974 | 213 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0975 | 102 | 34 |  | 6/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0976 | 95 | 40 |  | 4/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0977 | 152 | 47 |  | 0/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0978 | 93 | 32 |  | 4/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0979 | 154 | 48 | Y | 0/28 | 窗口合成/精确打包（寄存器墙） |
| scored_0980 | 114 | 33 |  | 5/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0981 | 25 | 12 |  | 2/7 | gc/triwalk 长预算 + 窗口改写 |
| scored_0982 | 252 | 48 | Y | 0/31 | 窗口合成/精确打包（寄存器墙） |
| scored_0983 | 114 | 37 |  | 3/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0984 | 113 | 37 |  | 1/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0985 | 106 | 35 |  | 3/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0986 | 157 | 45 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0987 | 104 | 44 |  | 1/28 | gc/triwalk 长预算 + 窗口改写 |
| scored_0988 | 110 | 31 |  | 0/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0989 | 72 | 24 |  | 0/12 | gc/triwalk 长预算 + 窗口改写 |
| scored_0990 | 161 | 43 |  | 0/31 | gc/triwalk 长预算 + 窗口改写 |
| scored_0991 | 154 | 48 | Y | 2/29 | 窗口合成/精确打包（寄存器墙） |
| scored_0992 | 239 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0993 | 191 | 48 | Y | 0/30 | 窗口合成/精确打包（寄存器墙） |
| scored_0994 | 117 | 40 |  | 4/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0995 | 115 | 40 |  | 1/32 | gc/triwalk 长预算 + 窗口改写 |
| scored_0996 | 104 | 41 |  | 5/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0997 | 102 | 35 |  | 0/30 | gc/triwalk 长预算 + 窗口改写 |
| scored_0998 | 174 | 48 | Y | 1/32 | 窗口合成/精确打包（寄存器墙） |
| scored_0999 | 95 | 35 |  | 4/29 | gc/triwalk 长预算 + 窗口改写 |
| scored_1000 | 218 | 48 | Y | 0/32 | 窗口合成/精确打包（寄存器墙） |

路由统计：共 1000 题；窗口合成/精确打包（寄存器墙，peak=48） 210 题；光滑数/Pollard-Rho（乘法侧，1000-光滑占比≥50%） 111 题；其余 679 题为 gc/triwalk 长预算 + 窗口改写。
