# Santa 2026 逐题优化台账（C1 批次）

> 基线：124,213（本地 `submissions/local-124213/candidate.csv`，SHA-256 `5c8eee6f5344345141803c52685cb03e154350505072c57fbc9d5c73b04c03ee`，Kaggle ref 60098185 COMPLETE）。
> 说明：当前最佳 124,213 已在 2026-12-19 14:34 UTC 左右由并发任务提交确认；本批逐题尝试未出现严格更短程序，**未新增提交**。

## 本批方法（全部真实运行）

| 方法 | 覆盖 | 预算/参数 | 结果 |
|---|---|---|---|
| slow-cooling `gc.exe` | 全量 1000 题 | 10s/题 × 30 线程（seed 600001，base 起点） | 0 胜；261 等长、678 更长、61 未调度值集；0 非法 |
| triwalk `tw.exe` | 118 提示题（已知可更短） | 6 配置 × 6 种子 × 15s，共 708 次，32 并行 | 0 胜；等长异构变体 483 条存档 `data/camp-tri-hint01/variants.jsonl` |
| GPU exact-repair LNS（rosswade, CC0；本机 RTX 5060 CuPy 13） | 118 提示题队列中实际处理 86 题 | 8s/题，共 6371 次 LNS 迭代，1105 次接受（全部等长） | 0 胜；`data/camp-gpu-hint01/wins.jsonl` 为空 |
| 全历史公开输出复扫 | 362 份有效 id,program CSV（664 个候选文件） | 逐题回放、取短、等长异构入库 | 0 个遗漏短程序；等长异构起点 2527 条 / 997 题（`data/campaign_variants.jsonl`） |
| 公开前沿新增扫描 | 05:21–06:25 UTC 等更新 | 逐题回放 | 基线由 124,215 → 124,213（0049、0206 已并入；这就是 R13 已确认的 124,213） |

**结论**：公开前沿程序在通用局部搜索（短预算慢冷 / triwalk / GPU LNS）下已高度饱和，本批 0 严格变短；提示表 118 题仍存在已知更短长度（合计差 166 步，32 题差≥2），下一批应集中长预算（300s+）多起点与更强构造/精确搜索，而不是重复短扫。

## 逐题台账（1000 题）

列含义：`cur` 当前最短长度；`hint_gap` 公开长度提示比当前短的步数（0=无提示或已追平）；`gc10` slow-cooling 10s 结果（TIE/LONGER/V/—）；`tri15` triwalk 708 次中该题是否有尝试（Y/N；有尝试均 0 胜）；`gpu8` GPU LNS 8s 结果（`0`=跑过 0 胜，`—`=未处理）；`best` 本批后该题最短长度（未变=cur）。

| id | cur | hint_gap | gc10 | tri15 | gpu8 | best |
|---|---:|---:|---|---|---|---:|
| scored_0001 | 214 | 1 | LONGER | Y | 0 | 214 |
| scored_0002 | 228 | 1 | V | Y | — | 228 |
| scored_0003 | 181 | 1 | LONGER | Y | 0 | 181 |
| scored_0004 | 199 | 0 | TIE | N | — | 199 |
| scored_0005 | 46 | 0 | LONGER | N | — | 46 |
| scored_0006 | 107 | 0 | LONGER | N | — | 107 |
| scored_0007 | 127 | 0 | LONGER | N | — | 127 |
| scored_0008 | 102 | 0 | LONGER | N | — | 102 |
| scored_0009 | 28 | 0 | LONGER | N | — | 28 |
| scored_0010 | 167 | 0 | TIE | N | — | 167 |
| scored_0011 | 104 | 0 | LONGER | N | — | 104 |
| scored_0012 | 168 | 1 | TIE | Y | 0 | 168 |
| scored_0013 | 162 | 0 | LONGER | N | — | 162 |
| scored_0014 | 24 | 0 | LONGER | N | — | 24 |
| scored_0015 | 205 | 0 | LONGER | N | — | 205 |
| scored_0016 | 120 | 0 | LONGER | N | — | 120 |
| scored_0017 | 105 | 0 | LONGER | N | — | 105 |
| scored_0018 | 108 | 0 | TIE | N | — | 108 |
| scored_0019 | 22 | 0 | TIE | N | — | 22 |
| scored_0020 | 228 | 0 | TIE | N | — | 228 |
| scored_0021 | 36 | 0 | LONGER | N | — | 36 |
| scored_0022 | 100 | 0 | LONGER | N | — | 100 |
| scored_0023 | 146 | 0 | LONGER | N | — | 146 |
| scored_0024 | 28 | 0 | LONGER | N | — | 28 |
| scored_0025 | 114 | 0 | TIE | N | — | 114 |
| scored_0026 | 164 | 0 | LONGER | N | — | 164 |
| scored_0027 | 99 | 0 | LONGER | N | — | 99 |
| scored_0028 | 116 | 0 | LONGER | N | — | 116 |
| scored_0029 | 34 | 0 | LONGER | N | — | 34 |
| scored_0030 | 173 | 0 | TIE | N | — | 173 |
| scored_0031 | 233 | 1 | TIE | Y | 0 | 233 |
| scored_0032 | 97 | 0 | LONGER | N | — | 97 |
| scored_0033 | 199 | 2 | TIE | Y | 0 | 199 |
| scored_0034 | 157 | 0 | LONGER | N | — | 157 |
| scored_0035 | 99 | 1 | LONGER | Y | 0 | 99 |
| scored_0036 | 214 | 0 | TIE | N | — | 214 |
| scored_0037 | 183 | 1 | LONGER | Y | 0 | 183 |
| scored_0038 | 136 | 3 | TIE | Y | 0 | 136 |
| scored_0039 | 101 | 0 | LONGER | N | — | 101 |
| scored_0040 | 161 | 0 | TIE | N | — | 161 |
| scored_0041 | 113 | 0 | TIE | N | — | 113 |
| scored_0042 | 154 | 0 | LONGER | N | — | 154 |
| scored_0043 | 200 | 0 | TIE | N | — | 200 |
| scored_0044 | 71 | 0 | LONGER | N | — | 71 |
| scored_0045 | 144 | 0 | LONGER | N | — | 144 |
| scored_0046 | 27 | 0 | LONGER | N | — | 27 |
| scored_0047 | 158 | 1 | LONGER | Y | — | 158 |
| scored_0048 | 127 | 0 | LONGER | N | — | 127 |
| scored_0049 | 140 | 0 | LONGER | N | — | 140 |
| scored_0050 | 26 | 0 | TIE | N | — | 26 |
| scored_0051 | 260 | 1 | V | Y | 0 | 260 |
| scored_0052 | 97 | 0 | LONGER | N | — | 97 |
| scored_0053 | 107 | 0 | LONGER | N | — | 107 |
| scored_0054 | 169 | 0 | TIE | N | — | 169 |
| scored_0055 | 69 | 0 | LONGER | N | — | 69 |
| scored_0056 | 24 | 0 | LONGER | N | — | 24 |
| scored_0057 | 200 | 0 | TIE | N | — | 200 |
| scored_0058 | 247 | 1 | TIE | Y | 0 | 247 |
| scored_0059 | 123 | 0 | TIE | N | — | 123 |
| scored_0060 | 239 | 1 | V | Y | 0 | 239 |
| scored_0061 | 4 | 0 | TIE | N | — | 4 |
| scored_0062 | 134 | 0 | LONGER | N | — | 134 |
| scored_0063 | 100 | 0 | LONGER | N | — | 100 |
| scored_0064 | 107 | 0 | LONGER | N | — | 107 |
| scored_0065 | 34 | 0 | TIE | N | — | 34 |
| scored_0066 | 36 | 0 | LONGER | N | — | 36 |
| scored_0067 | 247 | 1 | V | Y | — | 247 |
| scored_0068 | 114 | 0 | LONGER | N | — | 114 |
| scored_0069 | 260 | 0 | V | N | — | 260 |
| scored_0070 | 113 | 0 | LONGER | N | — | 113 |
| scored_0071 | 101 | 0 | TIE | N | — | 101 |
| scored_0072 | 99 | 0 | LONGER | N | — | 99 |
| scored_0073 | 108 | 0 | LONGER | N | — | 108 |
| scored_0074 | 196 | 2 | LONGER | Y | 0 | 196 |
| scored_0075 | 240 | 0 | TIE | N | — | 240 |
| scored_0076 | 128 | 0 | LONGER | N | — | 128 |
| scored_0077 | 95 | 0 | LONGER | N | — | 95 |
| scored_0078 | 98 | 0 | LONGER | N | — | 98 |
| scored_0079 | 128 | 0 | LONGER | N | — | 128 |
| scored_0080 | 135 | 0 | LONGER | N | — | 135 |
| scored_0081 | 110 | 0 | LONGER | N | — | 110 |
| scored_0082 | 92 | 0 | LONGER | N | — | 92 |
| scored_0083 | 163 | 0 | LONGER | N | — | 163 |
| scored_0084 | 37 | 0 | LONGER | N | — | 37 |
| scored_0085 | 85 | 0 | LONGER | N | — | 85 |
| scored_0086 | 95 | 0 | LONGER | N | — | 95 |
| scored_0087 | 230 | 1 | TIE | Y | 0 | 230 |
| scored_0088 | 189 | 0 | TIE | N | — | 189 |
| scored_0089 | 104 | 0 | LONGER | N | — | 104 |
| scored_0090 | 163 | 0 | LONGER | N | — | 163 |
| scored_0091 | 23 | 0 | LONGER | N | — | 23 |
| scored_0092 | 33 | 0 | TIE | N | — | 33 |
| scored_0093 | 96 | 0 | LONGER | N | — | 96 |
| scored_0094 | 234 | 1 | TIE | Y | 0 | 234 |
| scored_0095 | 31 | 0 | LONGER | N | — | 31 |
| scored_0096 | 160 | 0 | LONGER | N | — | 160 |
| scored_0097 | 86 | 0 | LONGER | N | — | 86 |
| scored_0098 | 174 | 0 | TIE | N | — | 174 |
| scored_0099 | 118 | 0 | LONGER | N | — | 118 |
| scored_0100 | 116 | 0 | LONGER | N | — | 116 |
| scored_0101 | 108 | 0 | LONGER | N | — | 108 |
| scored_0102 | 112 | 0 | LONGER | N | — | 112 |
| scored_0103 | 38 | 0 | LONGER | N | — | 38 |
| scored_0104 | 216 | 1 | TIE | Y | 0 | 216 |
| scored_0105 | 136 | 0 | LONGER | N | — | 136 |
| scored_0106 | 202 | 1 | TIE | Y | 0 | 202 |
| scored_0107 | 230 | 1 | V | Y | 0 | 230 |
| scored_0108 | 171 | 0 | LONGER | N | — | 171 |
| scored_0109 | 108 | 0 | LONGER | N | — | 108 |
| scored_0110 | 151 | 1 | TIE | Y | — | 151 |
| scored_0111 | 187 | 0 | TIE | N | — | 187 |
| scored_0112 | 200 | 0 | LONGER | N | — | 200 |
| scored_0113 | 26 | 0 | LONGER | N | — | 26 |
| scored_0114 | 158 | 0 | LONGER | N | — | 158 |
| scored_0115 | 195 | 0 | TIE | N | — | 195 |
| scored_0116 | 79 | 0 | LONGER | N | — | 79 |
| scored_0117 | 181 | 0 | LONGER | N | — | 181 |
| scored_0118 | 95 | 0 | LONGER | N | — | 95 |
| scored_0119 | 193 | 1 | TIE | Y | 0 | 193 |
| scored_0120 | 173 | 0 | TIE | N | — | 173 |
| scored_0121 | 42 | 0 | LONGER | N | — | 42 |
| scored_0122 | 147 | 0 | LONGER | N | — | 147 |
| scored_0123 | 202 | 0 | TIE | N | — | 202 |
| scored_0124 | 24 | 0 | LONGER | N | — | 24 |
| scored_0125 | 95 | 0 | TIE | N | — | 95 |
| scored_0126 | 4 | 0 | TIE | N | — | 4 |
| scored_0127 | 95 | 0 | LONGER | N | — | 95 |
| scored_0128 | 98 | 0 | LONGER | N | — | 98 |
| scored_0129 | 253 | 0 | V | N | — | 253 |
| scored_0130 | 22 | 0 | TIE | N | — | 22 |
| scored_0131 | 87 | 0 | LONGER | N | — | 87 |
| scored_0132 | 91 | 0 | LONGER | N | — | 91 |
| scored_0133 | 197 | 0 | LONGER | N | — | 197 |
| scored_0134 | 26 | 0 | LONGER | N | — | 26 |
| scored_0135 | 84 | 0 | TIE | N | — | 84 |
| scored_0136 | 95 | 0 | LONGER | N | — | 95 |
| scored_0137 | 48 | 0 | LONGER | N | — | 48 |
| scored_0138 | 86 | 0 | LONGER | N | — | 86 |
| scored_0139 | 163 | 0 | LONGER | N | — | 163 |
| scored_0140 | 146 | 0 | LONGER | N | — | 146 |
| scored_0141 | 113 | 0 | LONGER | N | — | 113 |
| scored_0142 | 105 | 0 | LONGER | N | — | 105 |
| scored_0143 | 112 | 0 | LONGER | N | — | 112 |
| scored_0144 | 103 | 0 | LONGER | N | — | 103 |
| scored_0145 | 207 | 0 | TIE | N | — | 207 |
| scored_0146 | 246 | 2 | V | Y | — | 246 |
| scored_0147 | 87 | 0 | LONGER | N | — | 87 |
| scored_0148 | 156 | 1 | TIE | Y | 0 | 156 |
| scored_0149 | 16 | 0 | LONGER | N | — | 16 |
| scored_0150 | 154 | 0 | LONGER | N | — | 154 |
| scored_0151 | 26 | 0 | TIE | N | — | 26 |
| scored_0152 | 103 | 0 | LONGER | N | — | 103 |
| scored_0153 | 91 | 0 | LONGER | N | — | 91 |
| scored_0154 | 143 | 0 | LONGER | N | — | 143 |
| scored_0155 | 209 | 0 | LONGER | N | — | 209 |
| scored_0156 | 108 | 0 | LONGER | N | — | 108 |
| scored_0157 | 140 | 0 | LONGER | N | — | 140 |
| scored_0158 | 136 | 0 | LONGER | N | — | 136 |
| scored_0159 | 201 | 1 | TIE | Y | 0 | 201 |
| scored_0160 | 166 | 0 | LONGER | N | — | 166 |
| scored_0161 | 139 | 0 | LONGER | N | — | 139 |
| scored_0162 | 131 | 0 | LONGER | N | — | 131 |
| scored_0163 | 235 | 2 | TIE | Y | — | 235 |
| scored_0164 | 106 | 0 | LONGER | N | — | 106 |
| scored_0165 | 227 | 2 | V | Y | 0 | 227 |
| scored_0166 | 194 | 0 | TIE | N | — | 194 |
| scored_0167 | 230 | 2 | V | Y | — | 230 |
| scored_0168 | 254 | 1 | V | Y | 0 | 254 |
| scored_0169 | 92 | 0 | TIE | N | — | 92 |
| scored_0170 | 199 | 1 | LONGER | Y | 0 | 199 |
| scored_0171 | 107 | 0 | LONGER | N | — | 107 |
| scored_0172 | 146 | 1 | LONGER | Y | — | 146 |
| scored_0173 | 166 | 0 | LONGER | N | — | 166 |
| scored_0174 | 115 | 0 | LONGER | N | — | 115 |
| scored_0175 | 89 | 0 | LONGER | N | — | 89 |
| scored_0176 | 97 | 0 | TIE | N | — | 97 |
| scored_0177 | 103 | 0 | LONGER | N | — | 103 |
| scored_0178 | 96 | 0 | LONGER | N | — | 96 |
| scored_0179 | 189 | 0 | LONGER | N | — | 189 |
| scored_0180 | 77 | 0 | TIE | N | — | 77 |
| scored_0181 | 29 | 0 | LONGER | N | — | 29 |
| scored_0182 | 118 | 0 | TIE | N | — | 118 |
| scored_0183 | 265 | 1 | V | Y | 0 | 265 |
| scored_0184 | 110 | 0 | LONGER | N | — | 110 |
| scored_0185 | 124 | 0 | LONGER | N | — | 124 |
| scored_0186 | 107 | 0 | LONGER | N | — | 107 |
| scored_0187 | 85 | 0 | LONGER | N | — | 85 |
| scored_0188 | 87 | 0 | TIE | N | — | 87 |
| scored_0189 | 111 | 0 | LONGER | N | — | 111 |
| scored_0190 | 106 | 0 | LONGER | N | — | 106 |
| scored_0191 | 100 | 0 | TIE | N | — | 100 |
| scored_0192 | 111 | 0 | LONGER | N | — | 111 |
| scored_0193 | 112 | 0 | LONGER | N | — | 112 |
| scored_0194 | 140 | 0 | TIE | N | — | 140 |
| scored_0195 | 105 | 0 | LONGER | N | — | 105 |
| scored_0196 | 24 | 0 | TIE | N | — | 24 |
| scored_0197 | 104 | 0 | LONGER | N | — | 104 |
| scored_0198 | 190 | 0 | LONGER | N | — | 190 |
| scored_0199 | 88 | 0 | TIE | N | — | 88 |
| scored_0200 | 98 | 0 | LONGER | N | — | 98 |
| scored_0201 | 132 | 0 | LONGER | N | — | 132 |
| scored_0202 | 108 | 0 | LONGER | N | — | 108 |
| scored_0203 | 188 | 1 | LONGER | Y | 0 | 188 |
| scored_0204 | 191 | 0 | LONGER | N | — | 191 |
| scored_0205 | 117 | 0 | LONGER | N | — | 117 |
| scored_0206 | 141 | 0 | LONGER | N | — | 141 |
| scored_0207 | 209 | 1 | LONGER | Y | — | 209 |
| scored_0208 | 201 | 0 | LONGER | N | — | 201 |
| scored_0209 | 209 | 0 | TIE | N | — | 209 |
| scored_0210 | 82 | 0 | LONGER | N | — | 82 |
| scored_0211 | 37 | 0 | LONGER | N | — | 37 |
| scored_0212 | 19 | 0 | TIE | N | — | 19 |
| scored_0213 | 94 | 0 | LONGER | N | — | 94 |
| scored_0214 | 123 | 0 | LONGER | N | — | 123 |
| scored_0215 | 150 | 0 | LONGER | N | — | 150 |
| scored_0216 | 109 | 0 | LONGER | N | — | 109 |
| scored_0217 | 206 | 1 | V | Y | 0 | 206 |
| scored_0218 | 262 | 1 | V | Y | — | 262 |
| scored_0219 | 106 | 0 | LONGER | N | — | 106 |
| scored_0220 | 99 | 0 | LONGER | N | — | 99 |
| scored_0221 | 34 | 0 | LONGER | N | — | 34 |
| scored_0222 | 32 | 0 | TIE | N | — | 32 |
| scored_0223 | 183 | 0 | TIE | N | — | 183 |
| scored_0224 | 168 | 0 | LONGER | N | — | 168 |
| scored_0225 | 97 | 0 | LONGER | N | — | 97 |
| scored_0226 | 107 | 0 | LONGER | N | — | 107 |
| scored_0227 | 109 | 0 | LONGER | N | — | 109 |
| scored_0228 | 100 | 0 | LONGER | N | — | 100 |
| scored_0229 | 132 | 0 | LONGER | N | — | 132 |
| scored_0230 | 198 | 0 | TIE | N | — | 198 |
| scored_0231 | 163 | 0 | LONGER | N | — | 163 |
| scored_0232 | 149 | 0 | LONGER | N | — | 149 |
| scored_0233 | 32 | 0 | LONGER | N | — | 32 |
| scored_0234 | 168 | 0 | LONGER | N | — | 168 |
| scored_0235 | 183 | 0 | TIE | N | — | 183 |
| scored_0236 | 100 | 0 | TIE | N | — | 100 |
| scored_0237 | 29 | 0 | LONGER | N | — | 29 |
| scored_0238 | 129 | 0 | LONGER | N | — | 129 |
| scored_0239 | 160 | 0 | LONGER | N | — | 160 |
| scored_0240 | 100 | 0 | LONGER | N | — | 100 |
| scored_0241 | 25 | 0 | TIE | N | — | 25 |
| scored_0242 | 149 | 0 | LONGER | N | — | 149 |
| scored_0243 | 102 | 0 | LONGER | N | — | 102 |
| scored_0244 | 168 | 0 | LONGER | N | — | 168 |
| scored_0245 | 101 | 0 | LONGER | N | — | 101 |
| scored_0246 | 108 | 0 | LONGER | N | — | 108 |
| scored_0247 | 104 | 0 | LONGER | N | — | 104 |
| scored_0248 | 160 | 0 | LONGER | N | — | 160 |
| scored_0249 | 239 | 1 | V | Y | 0 | 239 |
| scored_0250 | 20 | 0 | LONGER | N | — | 20 |
| scored_0251 | 191 | 3 | LONGER | Y | 0 | 191 |
| scored_0252 | 61 | 0 | LONGER | N | — | 61 |
| scored_0253 | 70 | 0 | LONGER | N | — | 70 |
| scored_0254 | 194 | 0 | TIE | N | — | 194 |
| scored_0255 | 256 | 2 | V | Y | — | 256 |
| scored_0256 | 77 | 0 | LONGER | N | — | 77 |
| scored_0257 | 171 | 0 | LONGER | N | — | 171 |
| scored_0258 | 256 | 1 | V | Y | — | 256 |
| scored_0259 | 98 | 0 | LONGER | N | — | 98 |
| scored_0260 | 81 | 0 | TIE | N | — | 81 |
| scored_0261 | 158 | 0 | LONGER | N | — | 158 |
| scored_0262 | 190 | 0 | TIE | N | — | 190 |
| scored_0263 | 203 | 0 | LONGER | N | — | 203 |
| scored_0264 | 190 | 0 | LONGER | N | — | 190 |
| scored_0265 | 175 | 0 | LONGER | N | — | 175 |
| scored_0266 | 99 | 0 | LONGER | N | — | 99 |
| scored_0267 | 103 | 0 | LONGER | N | — | 103 |
| scored_0268 | 181 | 2 | TIE | Y | — | 181 |
| scored_0269 | 256 | 1 | V | Y | 0 | 256 |
| scored_0270 | 105 | 0 | LONGER | N | — | 105 |
| scored_0271 | 37 | 0 | LONGER | N | — | 37 |
| scored_0272 | 21 | 0 | LONGER | N | — | 21 |
| scored_0273 | 166 | 0 | LONGER | N | — | 166 |
| scored_0274 | 129 | 0 | LONGER | N | — | 129 |
| scored_0275 | 135 | 0 | LONGER | N | — | 135 |
| scored_0276 | 65 | 0 | LONGER | N | — | 65 |
| scored_0277 | 107 | 0 | LONGER | N | — | 107 |
| scored_0278 | 74 | 0 | LONGER | N | — | 74 |
| scored_0279 | 243 | 2 | V | Y | — | 243 |
| scored_0280 | 109 | 0 | LONGER | N | — | 109 |
| scored_0281 | 164 | 0 | LONGER | N | — | 164 |
| scored_0282 | 41 | 0 | LONGER | N | — | 41 |
| scored_0283 | 200 | 0 | TIE | N | — | 200 |
| scored_0284 | 115 | 0 | LONGER | N | — | 115 |
| scored_0285 | 197 | 1 | TIE | Y | 0 | 197 |
| scored_0286 | 108 | 0 | LONGER | N | — | 108 |
| scored_0287 | 173 | 1 | LONGER | Y | 0 | 173 |
| scored_0288 | 116 | 0 | LONGER | N | — | 116 |
| scored_0289 | 18 | 0 | LONGER | N | — | 18 |
| scored_0290 | 131 | 0 | LONGER | N | — | 131 |
| scored_0291 | 150 | 0 | LONGER | N | — | 150 |
| scored_0292 | 46 | 1 | LONGER | Y | 0 | 46 |
| scored_0293 | 175 | 1 | LONGER | Y | 0 | 175 |
| scored_0294 | 135 | 0 | LONGER | N | — | 135 |
| scored_0295 | 105 | 0 | LONGER | N | — | 105 |
| scored_0296 | 37 | 0 | LONGER | N | — | 37 |
| scored_0297 | 109 | 0 | LONGER | N | — | 109 |
| scored_0298 | 88 | 0 | LONGER | N | — | 88 |
| scored_0299 | 88 | 0 | TIE | N | — | 88 |
| scored_0300 | 37 | 0 | LONGER | N | — | 37 |
| scored_0301 | 4 | 0 | TIE | N | — | 4 |
| scored_0302 | 115 | 0 | LONGER | N | — | 115 |
| scored_0303 | 189 | 0 | LONGER | N | — | 189 |
| scored_0304 | 119 | 0 | LONGER | N | — | 119 |
| scored_0305 | 117 | 0 | LONGER | N | — | 117 |
| scored_0306 | 244 | 0 | V | N | — | 244 |
| scored_0307 | 94 | 0 | LONGER | N | — | 94 |
| scored_0308 | 29 | 0 | LONGER | N | — | 29 |
| scored_0309 | 108 | 0 | LONGER | N | — | 108 |
| scored_0310 | 103 | 0 | TIE | N | — | 103 |
| scored_0311 | 96 | 0 | LONGER | N | — | 96 |
| scored_0312 | 232 | 0 | V | N | — | 232 |
| scored_0313 | 159 | 0 | LONGER | N | — | 159 |
| scored_0314 | 166 | 1 | TIE | Y | 0 | 166 |
| scored_0315 | 208 | 0 | LONGER | N | — | 208 |
| scored_0316 | 99 | 0 | LONGER | N | — | 99 |
| scored_0317 | 165 | 0 | TIE | N | — | 165 |
| scored_0318 | 164 | 0 | TIE | N | — | 164 |
| scored_0319 | 196 | 1 | TIE | Y | — | 196 |
| scored_0320 | 27 | 0 | TIE | N | — | 27 |
| scored_0321 | 258 | 2 | V | Y | 0 | 258 |
| scored_0322 | 161 | 0 | TIE | N | — | 161 |
| scored_0323 | 115 | 0 | LONGER | N | — | 115 |
| scored_0324 | 153 | 0 | LONGER | N | — | 153 |
| scored_0325 | 100 | 0 | LONGER | N | — | 100 |
| scored_0326 | 120 | 0 | LONGER | N | — | 120 |
| scored_0327 | 109 | 0 | LONGER | N | — | 109 |
| scored_0328 | 196 | 0 | LONGER | N | — | 196 |
| scored_0329 | 109 | 0 | LONGER | N | — | 109 |
| scored_0330 | 117 | 0 | LONGER | N | — | 117 |
| scored_0331 | 230 | 0 | V | N | — | 230 |
| scored_0332 | 128 | 0 | LONGER | N | — | 128 |
| scored_0333 | 200 | 0 | TIE | N | — | 200 |
| scored_0334 | 200 | 1 | LONGER | Y | 0 | 200 |
| scored_0335 | 172 | 0 | TIE | N | — | 172 |
| scored_0336 | 140 | 0 | LONGER | N | — | 140 |
| scored_0337 | 106 | 0 | LONGER | N | — | 106 |
| scored_0338 | 164 | 0 | LONGER | N | — | 164 |
| scored_0339 | 82 | 0 | LONGER | N | — | 82 |
| scored_0340 | 95 | 0 | LONGER | N | — | 95 |
| scored_0341 | 112 | 0 | LONGER | N | — | 112 |
| scored_0342 | 190 | 0 | LONGER | N | — | 190 |
| scored_0343 | 98 | 0 | LONGER | N | — | 98 |
| scored_0344 | 148 | 0 | LONGER | N | — | 148 |
| scored_0345 | 184 | 0 | LONGER | N | — | 184 |
| scored_0346 | 158 | 0 | LONGER | N | — | 158 |
| scored_0347 | 94 | 0 | LONGER | N | — | 94 |
| scored_0348 | 3 | 0 | TIE | N | — | 3 |
| scored_0349 | 159 | 0 | LONGER | N | — | 159 |
| scored_0350 | 50 | 0 | LONGER | N | — | 50 |
| scored_0351 | 140 | 0 | LONGER | N | — | 140 |
| scored_0352 | 208 | 0 | V | N | — | 208 |
| scored_0353 | 135 | 0 | LONGER | N | — | 135 |
| scored_0354 | 114 | 0 | LONGER | N | — | 114 |
| scored_0355 | 103 | 0 | LONGER | N | — | 103 |
| scored_0356 | 76 | 0 | LONGER | N | — | 76 |
| scored_0357 | 212 | 1 | TIE | Y | 0 | 212 |
| scored_0358 | 114 | 0 | LONGER | N | — | 114 |
| scored_0359 | 101 | 0 | LONGER | N | — | 101 |
| scored_0360 | 114 | 0 | TIE | N | — | 114 |
| scored_0361 | 125 | 0 | TIE | N | — | 125 |
| scored_0362 | 95 | 0 | LONGER | N | — | 95 |
| scored_0363 | 141 | 0 | TIE | N | — | 141 |
| scored_0364 | 115 | 0 | LONGER | N | — | 115 |
| scored_0365 | 4 | 0 | TIE | N | — | 4 |
| scored_0366 | 104 | 0 | LONGER | N | — | 104 |
| scored_0367 | 105 | 0 | LONGER | N | — | 105 |
| scored_0368 | 28 | 0 | TIE | N | — | 28 |
| scored_0369 | 196 | 0 | LONGER | N | — | 196 |
| scored_0370 | 248 | 0 | V | N | — | 248 |
| scored_0371 | 108 | 0 | LONGER | N | — | 108 |
| scored_0372 | 100 | 0 | TIE | N | — | 100 |
| scored_0373 | 193 | 3 | V | Y | 0 | 193 |
| scored_0374 | 192 | 1 | LONGER | Y | 0 | 192 |
| scored_0375 | 188 | 0 | LONGER | N | — | 188 |
| scored_0376 | 23 | 0 | TIE | N | — | 23 |
| scored_0377 | 80 | 0 | TIE | N | — | 80 |
| scored_0378 | 76 | 0 | TIE | N | — | 76 |
| scored_0379 | 103 | 0 | TIE | N | — | 103 |
| scored_0380 | 140 | 0 | LONGER | N | — | 140 |
| scored_0381 | 188 | 0 | LONGER | N | — | 188 |
| scored_0382 | 129 | 0 | LONGER | N | — | 129 |
| scored_0383 | 121 | 0 | LONGER | N | — | 121 |
| scored_0384 | 132 | 0 | LONGER | N | — | 132 |
| scored_0385 | 109 | 0 | LONGER | N | — | 109 |
| scored_0386 | 169 | 0 | LONGER | N | — | 169 |
| scored_0387 | 23 | 0 | LONGER | N | — | 23 |
| scored_0388 | 18 | 0 | TIE | N | — | 18 |
| scored_0389 | 162 | 0 | LONGER | N | — | 162 |
| scored_0390 | 89 | 0 | LONGER | N | — | 89 |
| scored_0391 | 180 | 0 | LONGER | N | — | 180 |
| scored_0392 | 93 | 0 | LONGER | N | — | 93 |
| scored_0393 | 23 | 0 | LONGER | N | — | 23 |
| scored_0394 | 113 | 0 | LONGER | N | — | 113 |
| scored_0395 | 79 | 0 | LONGER | N | — | 79 |
| scored_0396 | 33 | 0 | LONGER | N | — | 33 |
| scored_0397 | 168 | 0 | LONGER | N | — | 168 |
| scored_0398 | 194 | 0 | TIE | N | — | 194 |
| scored_0399 | 21 | 0 | TIE | N | — | 21 |
| scored_0400 | 210 | 1 | V | Y | 0 | 210 |
| scored_0401 | 24 | 0 | TIE | N | — | 24 |
| scored_0402 | 82 | 0 | LONGER | N | — | 82 |
| scored_0403 | 205 | 1 | V | Y | 0 | 205 |
| scored_0404 | 94 | 0 | LONGER | N | — | 94 |
| scored_0405 | 256 | 0 | V | N | — | 256 |
| scored_0406 | 111 | 0 | TIE | N | — | 111 |
| scored_0407 | 144 | 0 | LONGER | N | — | 144 |
| scored_0408 | 143 | 0 | LONGER | N | — | 143 |
| scored_0409 | 21 | 0 | LONGER | N | — | 21 |
| scored_0410 | 168 | 0 | LONGER | N | — | 168 |
| scored_0411 | 164 | 0 | TIE | N | — | 164 |
| scored_0412 | 162 | 0 | LONGER | N | — | 162 |
| scored_0413 | 139 | 0 | LONGER | N | — | 139 |
| scored_0414 | 103 | 0 | LONGER | N | — | 103 |
| scored_0415 | 141 | 0 | LONGER | N | — | 141 |
| scored_0416 | 122 | 0 | LONGER | N | — | 122 |
| scored_0417 | 160 | 0 | LONGER | N | — | 160 |
| scored_0418 | 107 | 0 | TIE | N | — | 107 |
| scored_0419 | 22 | 0 | LONGER | N | — | 22 |
| scored_0420 | 118 | 0 | LONGER | N | — | 118 |
| scored_0421 | 109 | 0 | LONGER | N | — | 109 |
| scored_0422 | 154 | 0 | TIE | N | — | 154 |
| scored_0423 | 82 | 0 | TIE | N | — | 82 |
| scored_0424 | 193 | 1 | TIE | Y | — | 193 |
| scored_0425 | 22 | 0 | LONGER | N | — | 22 |
| scored_0426 | 131 | 0 | TIE | N | — | 131 |
| scored_0427 | 113 | 0 | LONGER | N | — | 113 |
| scored_0428 | 186 | 0 | LONGER | N | — | 186 |
| scored_0429 | 101 | 0 | LONGER | N | — | 101 |
| scored_0430 | 80 | 0 | LONGER | N | — | 80 |
| scored_0431 | 75 | 0 | LONGER | N | — | 75 |
| scored_0432 | 106 | 0 | LONGER | N | — | 106 |
| scored_0433 | 116 | 0 | TIE | N | — | 116 |
| scored_0434 | 96 | 0 | TIE | N | — | 96 |
| scored_0435 | 115 | 0 | LONGER | N | — | 115 |
| scored_0436 | 105 | 0 | LONGER | N | — | 105 |
| scored_0437 | 121 | 0 | TIE | N | — | 121 |
| scored_0438 | 172 | 2 | TIE | Y | — | 172 |
| scored_0439 | 113 | 0 | LONGER | N | — | 113 |
| scored_0440 | 166 | 1 | LONGER | Y | — | 166 |
| scored_0441 | 157 | 1 | TIE | Y | 0 | 157 |
| scored_0442 | 158 | 0 | LONGER | N | — | 158 |
| scored_0443 | 27 | 0 | LONGER | N | — | 27 |
| scored_0444 | 228 | 2 | V | Y | — | 228 |
| scored_0445 | 215 | 0 | TIE | N | — | 215 |
| scored_0446 | 231 | 2 | V | Y | — | 231 |
| scored_0447 | 207 | 1 | LONGER | Y | 0 | 207 |
| scored_0448 | 193 | 0 | LONGER | N | — | 193 |
| scored_0449 | 84 | 0 | TIE | N | — | 84 |
| scored_0450 | 256 | 0 | V | N | — | 256 |
| scored_0451 | 104 | 0 | LONGER | N | — | 104 |
| scored_0452 | 190 | 0 | TIE | N | — | 190 |
| scored_0453 | 106 | 0 | TIE | N | — | 106 |
| scored_0454 | 194 | 0 | LONGER | N | — | 194 |
| scored_0455 | 25 | 0 | LONGER | N | — | 25 |
| scored_0456 | 102 | 0 | LONGER | N | — | 102 |
| scored_0457 | 109 | 0 | LONGER | N | — | 109 |
| scored_0458 | 136 | 0 | LONGER | N | — | 136 |
| scored_0459 | 78 | 0 | LONGER | N | — | 78 |
| scored_0460 | 151 | 0 | LONGER | N | — | 151 |
| scored_0461 | 28 | 0 | TIE | N | — | 28 |
| scored_0462 | 104 | 0 | LONGER | N | — | 104 |
| scored_0463 | 94 | 0 | LONGER | N | — | 94 |
| scored_0464 | 71 | 0 | LONGER | N | — | 71 |
| scored_0465 | 107 | 0 | LONGER | N | — | 107 |
| scored_0466 | 168 | 0 | LONGER | N | — | 168 |
| scored_0467 | 85 | 0 | TIE | N | — | 85 |
| scored_0468 | 143 | 3 | LONGER | Y | 0 | 143 |
| scored_0469 | 78 | 0 | LONGER | N | — | 78 |
| scored_0470 | 239 | 1 | V | Y | 0 | 239 |
| scored_0471 | 89 | 0 | LONGER | N | — | 89 |
| scored_0472 | 21 | 0 | LONGER | N | — | 21 |
| scored_0473 | 24 | 0 | LONGER | N | — | 24 |
| scored_0474 | 79 | 0 | LONGER | N | — | 79 |
| scored_0475 | 173 | 0 | TIE | N | — | 173 |
| scored_0476 | 187 | 0 | TIE | N | — | 187 |
| scored_0477 | 125 | 0 | LONGER | N | — | 125 |
| scored_0478 | 74 | 0 | TIE | N | — | 74 |
| scored_0479 | 104 | 0 | LONGER | N | — | 104 |
| scored_0480 | 129 | 0 | LONGER | N | — | 129 |
| scored_0481 | 172 | 0 | TIE | N | — | 172 |
| scored_0482 | 167 | 0 | LONGER | N | — | 167 |
| scored_0483 | 157 | 0 | LONGER | N | — | 157 |
| scored_0484 | 114 | 0 | TIE | N | — | 114 |
| scored_0485 | 2 | 0 | TIE | N | — | 2 |
| scored_0486 | 95 | 0 | LONGER | N | — | 95 |
| scored_0487 | 25 | 0 | LONGER | N | — | 25 |
| scored_0488 | 121 | 0 | TIE | N | — | 121 |
| scored_0489 | 130 | 0 | LONGER | N | — | 130 |
| scored_0490 | 4 | 0 | TIE | N | — | 4 |
| scored_0491 | 165 | 0 | LONGER | N | — | 165 |
| scored_0492 | 31 | 0 | LONGER | N | — | 31 |
| scored_0493 | 209 | 1 | LONGER | Y | 0 | 209 |
| scored_0494 | 199 | 2 | LONGER | Y | 0 | 199 |
| scored_0495 | 94 | 0 | LONGER | N | — | 94 |
| scored_0496 | 104 | 0 | LONGER | N | — | 104 |
| scored_0497 | 158 | 0 | LONGER | N | — | 158 |
| scored_0498 | 113 | 0 | LONGER | N | — | 113 |
| scored_0499 | 109 | 0 | LONGER | N | — | 109 |
| scored_0500 | 75 | 0 | TIE | N | — | 75 |
| scored_0501 | 107 | 0 | LONGER | N | — | 107 |
| scored_0502 | 150 | 0 | LONGER | N | — | 150 |
| scored_0503 | 76 | 0 | LONGER | N | — | 76 |
| scored_0504 | 163 | 1 | TIE | Y | 0 | 163 |
| scored_0505 | 102 | 0 | LONGER | N | — | 102 |
| scored_0506 | 103 | 0 | LONGER | N | — | 103 |
| scored_0507 | 152 | 0 | LONGER | N | — | 152 |
| scored_0508 | 178 | 0 | LONGER | N | — | 178 |
| scored_0509 | 114 | 0 | LONGER | N | — | 114 |
| scored_0510 | 81 | 0 | LONGER | N | — | 81 |
| scored_0511 | 228 | 0 | V | N | — | 228 |
| scored_0512 | 117 | 0 | LONGER | N | — | 117 |
| scored_0513 | 130 | 0 | LONGER | N | — | 130 |
| scored_0514 | 199 | 0 | TIE | N | — | 199 |
| scored_0515 | 26 | 0 | LONGER | N | — | 26 |
| scored_0516 | 137 | 0 | TIE | N | — | 137 |
| scored_0517 | 128 | 0 | LONGER | N | — | 128 |
| scored_0518 | 173 | 0 | LONGER | N | — | 173 |
| scored_0519 | 81 | 0 | LONGER | N | — | 81 |
| scored_0520 | 162 | 0 | LONGER | N | — | 162 |
| scored_0521 | 110 | 0 | LONGER | N | — | 110 |
| scored_0522 | 80 | 0 | LONGER | N | — | 80 |
| scored_0523 | 101 | 0 | LONGER | N | — | 101 |
| scored_0524 | 106 | 0 | TIE | N | — | 106 |
| scored_0525 | 98 | 0 | TIE | N | — | 98 |
| scored_0526 | 197 | 1 | TIE | Y | 0 | 197 |
| scored_0527 | 195 | 3 | LONGER | Y | 0 | 195 |
| scored_0528 | 122 | 0 | LONGER | N | — | 122 |
| scored_0529 | 113 | 0 | TIE | N | — | 113 |
| scored_0530 | 146 | 0 | LONGER | N | — | 146 |
| scored_0531 | 172 | 0 | LONGER | N | — | 172 |
| scored_0532 | 72 | 0 | LONGER | N | — | 72 |
| scored_0533 | 102 | 0 | LONGER | N | — | 102 |
| scored_0534 | 104 | 0 | LONGER | N | — | 104 |
| scored_0535 | 106 | 0 | TIE | N | — | 106 |
| scored_0536 | 230 | 2 | V | Y | — | 230 |
| scored_0537 | 2 | 0 | TIE | N | — | 2 |
| scored_0538 | 159 | 0 | LONGER | N | — | 159 |
| scored_0539 | 83 | 0 | LONGER | N | — | 83 |
| scored_0540 | 154 | 0 | TIE | N | — | 154 |
| scored_0541 | 49 | 0 | LONGER | N | — | 49 |
| scored_0542 | 96 | 0 | LONGER | N | — | 96 |
| scored_0543 | 89 | 0 | LONGER | N | — | 89 |
| scored_0544 | 161 | 0 | TIE | N | — | 161 |
| scored_0545 | 99 | 0 | LONGER | N | — | 99 |
| scored_0546 | 136 | 0 | LONGER | N | — | 136 |
| scored_0547 | 97 | 0 | TIE | N | — | 97 |
| scored_0548 | 33 | 0 | LONGER | N | — | 33 |
| scored_0549 | 100 | 0 | LONGER | N | — | 100 |
| scored_0550 | 87 | 0 | LONGER | N | — | 87 |
| scored_0551 | 161 | 0 | LONGER | N | — | 161 |
| scored_0552 | 206 | 1 | V | Y | 0 | 206 |
| scored_0553 | 123 | 0 | LONGER | N | — | 123 |
| scored_0554 | 95 | 0 | LONGER | N | — | 95 |
| scored_0555 | 103 | 0 | LONGER | N | — | 103 |
| scored_0556 | 25 | 0 | LONGER | N | — | 25 |
| scored_0557 | 101 | 0 | LONGER | N | — | 101 |
| scored_0558 | 104 | 0 | LONGER | N | — | 104 |
| scored_0559 | 31 | 0 | LONGER | N | — | 31 |
| scored_0560 | 31 | 0 | LONGER | N | — | 31 |
| scored_0561 | 88 | 0 | TIE | N | — | 88 |
| scored_0562 | 82 | 0 | TIE | N | — | 82 |
| scored_0563 | 95 | 0 | LONGER | N | — | 95 |
| scored_0564 | 24 | 0 | LONGER | N | — | 24 |
| scored_0565 | 199 | 0 | V | N | — | 199 |
| scored_0566 | 21 | 0 | TIE | N | — | 21 |
| scored_0567 | 95 | 0 | LONGER | N | — | 95 |
| scored_0568 | 101 | 0 | LONGER | N | — | 101 |
| scored_0569 | 110 | 0 | LONGER | N | — | 110 |
| scored_0570 | 77 | 0 | LONGER | N | — | 77 |
| scored_0571 | 170 | 1 | LONGER | Y | — | 170 |
| scored_0572 | 209 | 0 | TIE | N | — | 209 |
| scored_0573 | 168 | 0 | TIE | N | — | 168 |
| scored_0574 | 92 | 0 | TIE | N | — | 92 |
| scored_0575 | 100 | 0 | LONGER | N | — | 100 |
| scored_0576 | 151 | 0 | LONGER | N | — | 151 |
| scored_0577 | 115 | 0 | LONGER | N | — | 115 |
| scored_0578 | 96 | 0 | LONGER | N | — | 96 |
| scored_0579 | 156 | 0 | LONGER | N | — | 156 |
| scored_0580 | 204 | 1 | TIE | Y | 0 | 204 |
| scored_0581 | 237 | 3 | V | Y | 0 | 237 |
| scored_0582 | 153 | 1 | LONGER | Y | 0 | 153 |
| scored_0583 | 30 | 0 | TIE | N | — | 30 |
| scored_0584 | 41 | 0 | LONGER | N | — | 41 |
| scored_0585 | 166 | 0 | TIE | N | — | 166 |
| scored_0586 | 77 | 0 | LONGER | N | — | 77 |
| scored_0587 | 137 | 0 | LONGER | N | — | 137 |
| scored_0588 | 125 | 0 | LONGER | N | — | 125 |
| scored_0589 | 77 | 0 | LONGER | N | — | 77 |
| scored_0590 | 106 | 0 | TIE | N | — | 106 |
| scored_0591 | 110 | 0 | TIE | N | — | 110 |
| scored_0592 | 182 | 0 | LONGER | N | — | 182 |
| scored_0593 | 216 | 0 | LONGER | N | — | 216 |
| scored_0594 | 200 | 0 | V | N | — | 200 |
| scored_0595 | 93 | 0 | LONGER | N | — | 93 |
| scored_0596 | 92 | 0 | LONGER | N | — | 92 |
| scored_0597 | 3 | 0 | TIE | N | — | 3 |
| scored_0598 | 74 | 0 | LONGER | N | — | 74 |
| scored_0599 | 115 | 0 | LONGER | N | — | 115 |
| scored_0600 | 3 | 0 | TIE | N | — | 3 |
| scored_0601 | 106 | 0 | LONGER | N | — | 106 |
| scored_0602 | 91 | 0 | LONGER | N | — | 91 |
| scored_0603 | 115 | 0 | LONGER | N | — | 115 |
| scored_0604 | 104 | 0 | LONGER | N | — | 104 |
| scored_0605 | 144 | 0 | LONGER | N | — | 144 |
| scored_0606 | 144 | 0 | TIE | N | — | 144 |
| scored_0607 | 102 | 0 | LONGER | N | — | 102 |
| scored_0608 | 136 | 0 | TIE | N | — | 136 |
| scored_0609 | 137 | 0 | LONGER | N | — | 137 |
| scored_0610 | 249 | 0 | V | N | — | 249 |
| scored_0611 | 26 | 0 | LONGER | N | — | 26 |
| scored_0612 | 243 | 1 | V | Y | — | 243 |
| scored_0613 | 89 | 0 | LONGER | N | — | 89 |
| scored_0614 | 19 | 0 | LONGER | N | — | 19 |
| scored_0615 | 100 | 0 | LONGER | N | — | 100 |
| scored_0616 | 111 | 0 | LONGER | N | — | 111 |
| scored_0617 | 90 | 0 | LONGER | N | — | 90 |
| scored_0618 | 97 | 0 | LONGER | N | — | 97 |
| scored_0619 | 113 | 0 | LONGER | N | — | 113 |
| scored_0620 | 31 | 0 | TIE | N | — | 31 |
| scored_0621 | 158 | 0 | LONGER | N | — | 158 |
| scored_0622 | 152 | 1 | LONGER | Y | 0 | 152 |
| scored_0623 | 71 | 0 | LONGER | N | — | 71 |
| scored_0624 | 98 | 0 | LONGER | N | — | 98 |
| scored_0625 | 86 | 0 | TIE | N | — | 86 |
| scored_0626 | 147 | 0 | TIE | N | — | 147 |
| scored_0627 | 107 | 0 | LONGER | N | — | 107 |
| scored_0628 | 196 | 0 | LONGER | N | — | 196 |
| scored_0629 | 140 | 0 | LONGER | N | — | 140 |
| scored_0630 | 25 | 0 | TIE | N | — | 25 |
| scored_0631 | 102 | 0 | LONGER | N | — | 102 |
| scored_0632 | 169 | 0 | LONGER | N | — | 169 |
| scored_0633 | 152 | 0 | TIE | N | — | 152 |
| scored_0634 | 155 | 0 | LONGER | N | — | 155 |
| scored_0635 | 32 | 0 | TIE | N | — | 32 |
| scored_0636 | 234 | 0 | V | N | — | 234 |
| scored_0637 | 28 | 0 | LONGER | N | — | 28 |
| scored_0638 | 248 | 1 | V | Y | 0 | 248 |
| scored_0639 | 98 | 0 | LONGER | N | — | 98 |
| scored_0640 | 184 | 0 | TIE | N | — | 184 |
| scored_0641 | 102 | 0 | LONGER | N | — | 102 |
| scored_0642 | 108 | 0 | LONGER | N | — | 108 |
| scored_0643 | 120 | 0 | LONGER | N | — | 120 |
| scored_0644 | 131 | 0 | LONGER | N | — | 131 |
| scored_0645 | 165 | 0 | TIE | N | — | 165 |
| scored_0646 | 121 | 0 | LONGER | N | — | 121 |
| scored_0647 | 195 | 1 | TIE | Y | 0 | 195 |
| scored_0648 | 89 | 0 | TIE | N | — | 89 |
| scored_0649 | 105 | 0 | LONGER | N | — | 105 |
| scored_0650 | 26 | 0 | LONGER | N | — | 26 |
| scored_0651 | 119 | 0 | LONGER | N | — | 119 |
| scored_0652 | 87 | 0 | LONGER | N | — | 87 |
| scored_0653 | 128 | 0 | LONGER | N | — | 128 |
| scored_0654 | 30 | 0 | LONGER | N | — | 30 |
| scored_0655 | 240 | 1 | TIE | Y | 0 | 240 |
| scored_0656 | 30 | 0 | LONGER | N | — | 30 |
| scored_0657 | 87 | 0 | LONGER | N | — | 87 |
| scored_0658 | 158 | 0 | LONGER | N | — | 158 |
| scored_0659 | 78 | 0 | LONGER | N | — | 78 |
| scored_0660 | 161 | 0 | LONGER | N | — | 161 |
| scored_0661 | 209 | 0 | TIE | N | — | 209 |
| scored_0662 | 152 | 0 | TIE | N | — | 152 |
| scored_0663 | 162 | 0 | TIE | N | — | 162 |
| scored_0664 | 197 | 0 | TIE | N | — | 197 |
| scored_0665 | 84 | 0 | TIE | N | — | 84 |
| scored_0666 | 136 | 0 | LONGER | N | — | 136 |
| scored_0667 | 116 | 0 | LONGER | N | — | 116 |
| scored_0668 | 98 | 0 | LONGER | N | — | 98 |
| scored_0669 | 107 | 0 | LONGER | N | — | 107 |
| scored_0670 | 160 | 0 | LONGER | N | — | 160 |
| scored_0671 | 168 | 0 | TIE | N | — | 168 |
| scored_0672 | 50 | 0 | LONGER | N | — | 50 |
| scored_0673 | 152 | 0 | LONGER | N | — | 152 |
| scored_0674 | 101 | 0 | LONGER | N | — | 101 |
| scored_0675 | 112 | 0 | LONGER | N | — | 112 |
| scored_0676 | 6 | 0 | TIE | N | — | 6 |
| scored_0677 | 211 | 0 | TIE | N | — | 211 |
| scored_0678 | 150 | 0 | LONGER | N | — | 150 |
| scored_0679 | 102 | 0 | LONGER | N | — | 102 |
| scored_0680 | 176 | 0 | LONGER | N | — | 176 |
| scored_0681 | 177 | 0 | LONGER | N | — | 177 |
| scored_0682 | 247 | 2 | V | Y | 0 | 247 |
| scored_0683 | 116 | 0 | TIE | N | — | 116 |
| scored_0684 | 93 | 0 | TIE | N | — | 93 |
| scored_0685 | 164 | 0 | LONGER | N | — | 164 |
| scored_0686 | 85 | 0 | TIE | N | — | 85 |
| scored_0687 | 212 | 0 | V | N | — | 212 |
| scored_0688 | 147 | 0 | LONGER | N | — | 147 |
| scored_0689 | 168 | 0 | TIE | N | — | 168 |
| scored_0690 | 246 | 0 | TIE | N | — | 246 |
| scored_0691 | 119 | 0 | LONGER | N | — | 119 |
| scored_0692 | 185 | 0 | LONGER | N | — | 185 |
| scored_0693 | 117 | 0 | LONGER | N | — | 117 |
| scored_0694 | 140 | 0 | LONGER | N | — | 140 |
| scored_0695 | 100 | 0 | LONGER | N | — | 100 |
| scored_0696 | 71 | 0 | TIE | N | — | 71 |
| scored_0697 | 93 | 0 | TIE | N | — | 93 |
| scored_0698 | 202 | 2 | TIE | Y | 0 | 202 |
| scored_0699 | 112 | 0 | LONGER | N | — | 112 |
| scored_0700 | 155 | 0 | TIE | N | — | 155 |
| scored_0701 | 26 | 0 | LONGER | N | — | 26 |
| scored_0702 | 198 | 1 | TIE | Y | — | 198 |
| scored_0703 | 157 | 0 | LONGER | N | — | 157 |
| scored_0704 | 107 | 0 | LONGER | N | — | 107 |
| scored_0705 | 106 | 0 | LONGER | N | — | 106 |
| scored_0706 | 163 | 1 | LONGER | Y | 0 | 163 |
| scored_0707 | 79 | 0 | LONGER | N | — | 79 |
| scored_0708 | 136 | 0 | LONGER | N | — | 136 |
| scored_0709 | 99 | 0 | LONGER | N | — | 99 |
| scored_0710 | 100 | 0 | LONGER | N | — | 100 |
| scored_0711 | 20 | 0 | LONGER | N | — | 20 |
| scored_0712 | 165 | 1 | TIE | Y | — | 165 |
| scored_0713 | 90 | 0 | TIE | N | — | 90 |
| scored_0714 | 135 | 0 | TIE | N | — | 135 |
| scored_0715 | 116 | 0 | LONGER | N | — | 116 |
| scored_0716 | 105 | 0 | LONGER | N | — | 105 |
| scored_0717 | 105 | 0 | LONGER | N | — | 105 |
| scored_0718 | 108 | 0 | LONGER | N | — | 108 |
| scored_0719 | 236 | 0 | V | N | — | 236 |
| scored_0720 | 29 | 0 | LONGER | N | — | 29 |
| scored_0721 | 4 | 0 | TIE | N | — | 4 |
| scored_0722 | 114 | 0 | LONGER | N | — | 114 |
| scored_0723 | 86 | 0 | LONGER | N | — | 86 |
| scored_0724 | 151 | 0 | LONGER | N | — | 151 |
| scored_0725 | 194 | 1 | TIE | Y | 0 | 194 |
| scored_0726 | 134 | 0 | LONGER | N | — | 134 |
| scored_0727 | 72 | 0 | LONGER | N | — | 72 |
| scored_0728 | 238 | 1 | TIE | Y | 0 | 238 |
| scored_0729 | 259 | 3 | V | Y | 0 | 259 |
| scored_0730 | 104 | 0 | LONGER | N | — | 104 |
| scored_0731 | 119 | 0 | LONGER | N | — | 119 |
| scored_0732 | 106 | 0 | LONGER | N | — | 106 |
| scored_0733 | 86 | 0 | TIE | N | — | 86 |
| scored_0734 | 129 | 0 | LONGER | N | — | 129 |
| scored_0735 | 97 | 0 | TIE | N | — | 97 |
| scored_0736 | 108 | 0 | LONGER | N | — | 108 |
| scored_0737 | 99 | 0 | TIE | N | — | 99 |
| scored_0738 | 96 | 0 | LONGER | N | — | 96 |
| scored_0739 | 135 | 0 | LONGER | N | — | 135 |
| scored_0740 | 112 | 0 | LONGER | N | — | 112 |
| scored_0741 | 113 | 0 | LONGER | N | — | 113 |
| scored_0742 | 166 | 0 | LONGER | N | — | 166 |
| scored_0743 | 93 | 0 | LONGER | N | — | 93 |
| scored_0744 | 258 | 1 | V | Y | 0 | 258 |
| scored_0745 | 163 | 0 | LONGER | N | — | 163 |
| scored_0746 | 112 | 0 | LONGER | N | — | 112 |
| scored_0747 | 136 | 0 | LONGER | N | — | 136 |
| scored_0748 | 212 | 0 | LONGER | N | — | 212 |
| scored_0749 | 81 | 0 | LONGER | N | — | 81 |
| scored_0750 | 99 | 0 | LONGER | N | — | 99 |
| scored_0751 | 187 | 1 | TIE | Y | 0 | 187 |
| scored_0752 | 87 | 0 | TIE | N | — | 87 |
| scored_0753 | 83 | 0 | LONGER | N | — | 83 |
| scored_0754 | 156 | 0 | TIE | N | — | 156 |
| scored_0755 | 91 | 0 | TIE | N | — | 91 |
| scored_0756 | 138 | 0 | LONGER | N | — | 138 |
| scored_0757 | 118 | 1 | LONGER | Y | 0 | 118 |
| scored_0758 | 95 | 0 | TIE | N | — | 95 |
| scored_0759 | 166 | 0 | TIE | N | — | 166 |
| scored_0760 | 96 | 0 | LONGER | N | — | 96 |
| scored_0761 | 87 | 0 | LONGER | N | — | 87 |
| scored_0762 | 249 | 1 | TIE | Y | 0 | 249 |
| scored_0763 | 83 | 0 | LONGER | N | — | 83 |
| scored_0764 | 180 | 0 | TIE | N | — | 180 |
| scored_0765 | 169 | 0 | LONGER | N | — | 169 |
| scored_0766 | 195 | 0 | TIE | N | — | 195 |
| scored_0767 | 99 | 0 | TIE | N | — | 99 |
| scored_0768 | 92 | 0 | LONGER | N | — | 92 |
| scored_0769 | 94 | 0 | LONGER | N | — | 94 |
| scored_0770 | 109 | 0 | LONGER | N | — | 109 |
| scored_0771 | 241 | 0 | V | N | — | 241 |
| scored_0772 | 104 | 0 | LONGER | N | — | 104 |
| scored_0773 | 38 | 0 | LONGER | N | — | 38 |
| scored_0774 | 257 | 1 | V | Y | 0 | 257 |
| scored_0775 | 111 | 0 | LONGER | N | — | 111 |
| scored_0776 | 205 | 0 | LONGER | N | — | 205 |
| scored_0777 | 34 | 0 | TIE | N | — | 34 |
| scored_0778 | 109 | 0 | LONGER | N | — | 109 |
| scored_0779 | 111 | 0 | LONGER | N | — | 111 |
| scored_0780 | 243 | 0 | TIE | N | — | 243 |
| scored_0781 | 227 | 3 | V | Y | — | 227 |
| scored_0782 | 137 | 0 | TIE | N | — | 137 |
| scored_0783 | 100 | 0 | LONGER | N | — | 100 |
| scored_0784 | 208 | 0 | TIE | N | — | 208 |
| scored_0785 | 94 | 0 | LONGER | N | — | 94 |
| scored_0786 | 226 | 0 | V | N | — | 226 |
| scored_0787 | 89 | 0 | LONGER | N | — | 89 |
| scored_0788 | 202 | 1 | V | Y | — | 202 |
| scored_0789 | 117 | 0 | TIE | N | — | 117 |
| scored_0790 | 193 | 1 | LONGER | Y | 0 | 193 |
| scored_0791 | 117 | 0 | TIE | N | — | 117 |
| scored_0792 | 107 | 0 | LONGER | N | — | 107 |
| scored_0793 | 187 | 2 | LONGER | Y | 0 | 187 |
| scored_0794 | 114 | 0 | LONGER | N | — | 114 |
| scored_0795 | 167 | 0 | TIE | N | — | 167 |
| scored_0796 | 204 | 0 | TIE | N | — | 204 |
| scored_0797 | 69 | 1 | LONGER | Y | 0 | 69 |
| scored_0798 | 2 | 0 | TIE | N | — | 2 |
| scored_0799 | 216 | 1 | TIE | Y | 0 | 216 |
| scored_0800 | 70 | 0 | LONGER | N | — | 70 |
| scored_0801 | 90 | 0 | LONGER | N | — | 90 |
| scored_0802 | 157 | 0 | TIE | N | — | 157 |
| scored_0803 | 111 | 0 | LONGER | N | — | 111 |
| scored_0804 | 100 | 0 | TIE | N | — | 100 |
| scored_0805 | 108 | 0 | LONGER | N | — | 108 |
| scored_0806 | 81 | 0 | LONGER | N | — | 81 |
| scored_0807 | 112 | 0 | LONGER | N | — | 112 |
| scored_0808 | 231 | 1 | V | Y | 0 | 231 |
| scored_0809 | 107 | 0 | LONGER | N | — | 107 |
| scored_0810 | 29 | 0 | LONGER | N | — | 29 |
| scored_0811 | 78 | 0 | LONGER | N | — | 78 |
| scored_0812 | 92 | 0 | LONGER | N | — | 92 |
| scored_0813 | 205 | 2 | TIE | Y | 0 | 205 |
| scored_0814 | 116 | 0 | LONGER | N | — | 116 |
| scored_0815 | 185 | 3 | TIE | Y | 0 | 185 |
| scored_0816 | 94 | 0 | LONGER | N | — | 94 |
| scored_0817 | 148 | 0 | LONGER | N | — | 148 |
| scored_0818 | 21 | 0 | TIE | N | — | 21 |
| scored_0819 | 196 | 1 | TIE | Y | 0 | 196 |
| scored_0820 | 194 | 1 | LONGER | Y | 0 | 194 |
| scored_0821 | 89 | 1 | LONGER | Y | 0 | 89 |
| scored_0822 | 30 | 0 | TIE | N | — | 30 |
| scored_0823 | 121 | 0 | LONGER | N | — | 121 |
| scored_0824 | 114 | 0 | LONGER | N | — | 114 |
| scored_0825 | 108 | 0 | LONGER | N | — | 108 |
| scored_0826 | 186 | 0 | LONGER | N | — | 186 |
| scored_0827 | 166 | 0 | TIE | N | — | 166 |
| scored_0828 | 31 | 0 | TIE | N | — | 31 |
| scored_0829 | 158 | 0 | LONGER | N | — | 158 |
| scored_0830 | 91 | 0 | TIE | N | — | 91 |
| scored_0831 | 83 | 0 | LONGER | N | — | 83 |
| scored_0832 | 167 | 0 | LONGER | N | — | 167 |
| scored_0833 | 105 | 0 | LONGER | N | — | 105 |
| scored_0834 | 201 | 0 | TIE | N | — | 201 |
| scored_0835 | 98 | 0 | LONGER | N | — | 98 |
| scored_0836 | 171 | 0 | LONGER | N | — | 171 |
| scored_0837 | 210 | 0 | TIE | N | — | 210 |
| scored_0838 | 130 | 0 | LONGER | N | — | 130 |
| scored_0839 | 159 | 0 | LONGER | N | — | 159 |
| scored_0840 | 214 | 1 | TIE | Y | — | 214 |
| scored_0841 | 114 | 0 | LONGER | N | — | 114 |
| scored_0842 | 25 | 0 | LONGER | N | — | 25 |
| scored_0843 | 132 | 0 | LONGER | N | — | 132 |
| scored_0844 | 241 | 0 | V | N | — | 241 |
| scored_0845 | 202 | 1 | TIE | Y | 0 | 202 |
| scored_0846 | 87 | 0 | LONGER | N | — | 87 |
| scored_0847 | 161 | 0 | LONGER | N | — | 161 |
| scored_0848 | 234 | 3 | V | Y | 0 | 234 |
| scored_0849 | 174 | 0 | TIE | N | — | 174 |
| scored_0850 | 163 | 0 | LONGER | N | — | 163 |
| scored_0851 | 26 | 0 | TIE | N | — | 26 |
| scored_0852 | 115 | 0 | LONGER | N | — | 115 |
| scored_0853 | 163 | 0 | LONGER | N | — | 163 |
| scored_0854 | 149 | 0 | LONGER | N | — | 149 |
| scored_0855 | 61 | 0 | LONGER | N | — | 61 |
| scored_0856 | 202 | 0 | LONGER | N | — | 202 |
| scored_0857 | 193 | 3 | LONGER | Y | — | 193 |
| scored_0858 | 32 | 0 | LONGER | N | — | 32 |
| scored_0859 | 206 | 0 | TIE | N | — | 206 |
| scored_0860 | 130 | 0 | LONGER | N | — | 130 |
| scored_0861 | 146 | 0 | LONGER | N | — | 146 |
| scored_0862 | 104 | 0 | LONGER | N | — | 104 |
| scored_0863 | 30 | 0 | LONGER | N | — | 30 |
| scored_0864 | 166 | 0 | LONGER | N | — | 166 |
| scored_0865 | 218 | 1 | TIE | Y | 0 | 218 |
| scored_0866 | 25 | 0 | LONGER | N | — | 25 |
| scored_0867 | 82 | 0 | LONGER | N | — | 82 |
| scored_0868 | 28 | 0 | LONGER | N | — | 28 |
| scored_0869 | 100 | 0 | LONGER | N | — | 100 |
| scored_0870 | 187 | 3 | TIE | Y | 0 | 187 |
| scored_0871 | 99 | 0 | LONGER | N | — | 99 |
| scored_0872 | 97 | 0 | TIE | N | — | 97 |
| scored_0873 | 34 | 0 | LONGER | N | — | 34 |
| scored_0874 | 27 | 0 | LONGER | N | — | 27 |
| scored_0875 | 152 | 0 | LONGER | N | — | 152 |
| scored_0876 | 185 | 1 | LONGER | Y | — | 185 |
| scored_0877 | 49 | 0 | LONGER | N | — | 49 |
| scored_0878 | 139 | 0 | LONGER | N | — | 139 |
| scored_0879 | 96 | 0 | LONGER | N | — | 96 |
| scored_0880 | 32 | 0 | LONGER | N | — | 32 |
| scored_0881 | 78 | 0 | LONGER | N | — | 78 |
| scored_0882 | 23 | 0 | TIE | N | — | 23 |
| scored_0883 | 7 | 0 | TIE | N | — | 7 |
| scored_0884 | 96 | 0 | LONGER | N | — | 96 |
| scored_0885 | 144 | 0 | LONGER | N | — | 144 |
| scored_0886 | 116 | 0 | LONGER | N | — | 116 |
| scored_0887 | 3 | 0 | TIE | N | — | 3 |
| scored_0888 | 111 | 0 | LONGER | N | — | 111 |
| scored_0889 | 97 | 0 | LONGER | N | — | 97 |
| scored_0890 | 80 | 0 | LONGER | N | — | 80 |
| scored_0891 | 99 | 0 | LONGER | N | — | 99 |
| scored_0892 | 16 | 0 | TIE | N | — | 16 |
| scored_0893 | 110 | 0 | LONGER | N | — | 110 |
| scored_0894 | 105 | 0 | LONGER | N | — | 105 |
| scored_0895 | 106 | 0 | LONGER | N | — | 106 |
| scored_0896 | 127 | 0 | LONGER | N | — | 127 |
| scored_0897 | 33 | 0 | TIE | N | — | 33 |
| scored_0898 | 74 | 0 | LONGER | N | — | 74 |
| scored_0899 | 193 | 0 | LONGER | N | — | 193 |
| scored_0900 | 147 | 0 | LONGER | N | — | 147 |
| scored_0901 | 17 | 0 | LONGER | N | — | 17 |
| scored_0902 | 199 | 0 | TIE | N | — | 199 |
| scored_0903 | 139 | 0 | TIE | N | — | 139 |
| scored_0904 | 106 | 0 | LONGER | N | — | 106 |
| scored_0905 | 216 | 0 | TIE | N | — | 216 |
| scored_0906 | 193 | 0 | LONGER | N | — | 193 |
| scored_0907 | 103 | 0 | TIE | N | — | 103 |
| scored_0908 | 28 | 0 | LONGER | N | — | 28 |
| scored_0909 | 111 | 0 | LONGER | N | — | 111 |
| scored_0910 | 30 | 0 | TIE | N | — | 30 |
| scored_0911 | 74 | 0 | LONGER | N | — | 74 |
| scored_0912 | 196 | 0 | TIE | N | — | 196 |
| scored_0913 | 25 | 0 | TIE | N | — | 25 |
| scored_0914 | 35 | 0 | LONGER | N | — | 35 |
| scored_0915 | 169 | 0 | LONGER | N | — | 169 |
| scored_0916 | 208 | 0 | LONGER | N | — | 208 |
| scored_0917 | 192 | 0 | LONGER | N | — | 192 |
| scored_0918 | 198 | 0 | TIE | N | — | 198 |
| scored_0919 | 117 | 0 | LONGER | N | — | 117 |
| scored_0920 | 129 | 0 | LONGER | N | — | 129 |
| scored_0921 | 153 | 0 | LONGER | N | — | 153 |
| scored_0922 | 21 | 0 | LONGER | N | — | 21 |
| scored_0923 | 135 | 0 | LONGER | N | — | 135 |
| scored_0924 | 101 | 0 | LONGER | N | — | 101 |
| scored_0925 | 113 | 0 | LONGER | N | — | 113 |
| scored_0926 | 20 | 0 | LONGER | N | — | 20 |
| scored_0927 | 115 | 0 | LONGER | N | — | 115 |
| scored_0928 | 28 | 0 | LONGER | N | — | 28 |
| scored_0929 | 107 | 0 | LONGER | N | — | 107 |
| scored_0930 | 76 | 0 | LONGER | N | — | 76 |
| scored_0931 | 2 | 0 | TIE | N | — | 2 |
| scored_0932 | 199 | 0 | TIE | N | — | 199 |
| scored_0933 | 110 | 0 | LONGER | N | — | 110 |
| scored_0934 | 133 | 0 | TIE | N | — | 133 |
| scored_0935 | 153 | 0 | LONGER | N | — | 153 |
| scored_0936 | 135 | 0 | LONGER | N | — | 135 |
| scored_0937 | 24 | 0 | LONGER | N | — | 24 |
| scored_0938 | 99 | 0 | TIE | N | — | 99 |
| scored_0939 | 206 | 1 | V | Y | 0 | 206 |
| scored_0940 | 112 | 0 | LONGER | N | — | 112 |
| scored_0941 | 214 | 0 | V | N | — | 214 |
| scored_0942 | 108 | 0 | LONGER | N | — | 108 |
| scored_0943 | 81 | 0 | LONGER | N | — | 81 |
| scored_0944 | 191 | 0 | TIE | N | — | 191 |
| scored_0945 | 28 | 0 | TIE | N | — | 28 |
| scored_0946 | 200 | 0 | LONGER | N | — | 200 |
| scored_0947 | 83 | 0 | LONGER | N | — | 83 |
| scored_0948 | 113 | 0 | LONGER | N | — | 113 |
| scored_0949 | 78 | 0 | LONGER | N | — | 78 |
| scored_0950 | 107 | 0 | LONGER | N | — | 107 |
| scored_0951 | 81 | 0 | TIE | N | — | 81 |
| scored_0952 | 200 | 1 | LONGER | Y | 0 | 200 |
| scored_0953 | 165 | 0 | LONGER | N | — | 165 |
| scored_0954 | 70 | 0 | TIE | N | — | 70 |
| scored_0955 | 77 | 0 | LONGER | N | — | 77 |
| scored_0956 | 209 | 0 | TIE | N | — | 209 |
| scored_0957 | 26 | 0 | TIE | N | — | 26 |
| scored_0958 | 24 | 0 | LONGER | N | — | 24 |
| scored_0959 | 215 | 0 | LONGER | N | — | 215 |
| scored_0960 | 107 | 0 | LONGER | N | — | 107 |
| scored_0961 | 101 | 0 | LONGER | N | — | 101 |
| scored_0962 | 30 | 0 | LONGER | N | — | 30 |
| scored_0963 | 108 | 0 | LONGER | N | — | 108 |
| scored_0964 | 184 | 0 | LONGER | N | — | 184 |
| scored_0965 | 177 | 0 | LONGER | N | — | 177 |
| scored_0966 | 78 | 0 | TIE | N | — | 78 |
| scored_0967 | 95 | 0 | LONGER | N | — | 95 |
| scored_0968 | 148 | 0 | LONGER | N | — | 148 |
| scored_0969 | 136 | 0 | LONGER | N | — | 136 |
| scored_0970 | 216 | 0 | V | N | — | 216 |
| scored_0971 | 17 | 0 | LONGER | N | — | 17 |
| scored_0972 | 107 | 0 | TIE | N | — | 107 |
| scored_0973 | 96 | 0 | LONGER | N | — | 96 |
| scored_0974 | 214 | 0 | V | N | — | 214 |
| scored_0975 | 102 | 0 | TIE | N | — | 102 |
| scored_0976 | 95 | 0 | LONGER | N | — | 95 |
| scored_0977 | 152 | 0 | LONGER | N | — | 152 |
| scored_0978 | 93 | 0 | LONGER | N | — | 93 |
| scored_0979 | 155 | 1 | LONGER | Y | — | 155 |
| scored_0980 | 115 | 0 | LONGER | N | — | 115 |
| scored_0981 | 25 | 0 | LONGER | N | — | 25 |
| scored_0982 | 253 | 0 | TIE | N | — | 253 |
| scored_0983 | 114 | 0 | LONGER | N | — | 114 |
| scored_0984 | 113 | 0 | LONGER | N | — | 113 |
| scored_0985 | 106 | 0 | LONGER | N | — | 106 |
| scored_0986 | 159 | 0 | TIE | N | — | 159 |
| scored_0987 | 104 | 0 | LONGER | N | — | 104 |
| scored_0988 | 110 | 0 | TIE | N | — | 110 |
| scored_0989 | 75 | 0 | LONGER | N | — | 75 |
| scored_0990 | 161 | 0 | LONGER | N | — | 161 |
| scored_0991 | 156 | 1 | LONGER | Y | 0 | 156 |
| scored_0992 | 242 | 6 | V | Y | — | 242 |
| scored_0993 | 193 | 0 | TIE | N | — | 193 |
| scored_0994 | 117 | 0 | TIE | N | — | 117 |
| scored_0995 | 115 | 0 | LONGER | N | — | 115 |
| scored_0996 | 104 | 0 | LONGER | N | — | 104 |
| scored_0997 | 102 | 0 | LONGER | N | — | 102 |
| scored_0998 | 175 | 0 | LONGER | N | — | 175 |
| scored_0999 | 95 | 0 | LONGER | N | — | 95 |
| scored_1000 | 218 | 0 | TIE | N | — | 218 |

## 118 提示题明细（按提示差降序）

| id | cur | hint_target | gap | gpu_processed | gpu_iters | triwalk | best_after |
|---|---:|---:|---:|---|---:|---|---:|
| scored_0992 | 242 | 236 | 6 | N | - | Y | 242 |
| scored_0038 | 136 | 133 | 3 | Y | 171 | Y | 136 |
| scored_0251 | 191 | 188 | 3 | Y | 51 | Y | 191 |
| scored_0373 | 193 | 190 | 3 | Y | 41 | Y | 193 |
| scored_0468 | 143 | 140 | 3 | Y | 346 | Y | 143 |
| scored_0527 | 195 | 192 | 3 | Y | 37 | Y | 195 |
| scored_0581 | 237 | 234 | 3 | Y | 38 | Y | 237 |
| scored_0729 | 259 | 256 | 3 | Y | 2 | Y | 259 |
| scored_0781 | 227 | 224 | 3 | N | - | Y | 227 |
| scored_0815 | 185 | 182 | 3 | Y | 42 | Y | 185 |
| scored_0848 | 234 | 231 | 3 | Y | 29 | Y | 234 |
| scored_0857 | 193 | 190 | 3 | N | - | Y | 193 |
| scored_0870 | 187 | 184 | 3 | Y | 52 | Y | 187 |
| scored_0033 | 199 | 197 | 2 | Y | 50 | Y | 199 |
| scored_0074 | 196 | 194 | 2 | Y | 76 | Y | 196 |
| scored_0146 | 246 | 244 | 2 | N | - | Y | 246 |
| scored_0163 | 235 | 233 | 2 | N | - | Y | 235 |
| scored_0165 | 227 | 225 | 2 | Y | 14 | Y | 227 |
| scored_0167 | 230 | 228 | 2 | N | - | Y | 230 |
| scored_0255 | 256 | 254 | 2 | N | - | Y | 256 |
| scored_0268 | 181 | 179 | 2 | N | - | Y | 181 |
| scored_0279 | 243 | 241 | 2 | N | - | Y | 243 |
| scored_0321 | 258 | 256 | 2 | Y | 5 | Y | 258 |
| scored_0438 | 172 | 170 | 2 | N | - | Y | 172 |
| scored_0444 | 228 | 226 | 2 | N | - | Y | 228 |
| scored_0446 | 231 | 229 | 2 | N | - | Y | 231 |
| scored_0494 | 199 | 197 | 2 | Y | 33 | Y | 199 |
| scored_0536 | 230 | 228 | 2 | N | - | Y | 230 |
| scored_0682 | 247 | 245 | 2 | Y | 2 | Y | 247 |
| scored_0698 | 202 | 200 | 2 | Y | 43 | Y | 202 |
| scored_0793 | 187 | 185 | 2 | Y | 52 | Y | 187 |
| scored_0813 | 205 | 203 | 2 | Y | 79 | Y | 205 |
| scored_0001 | 214 | 213 | 1 | Y | 30 | Y | 214 |
| scored_0002 | 228 | 227 | 1 | N | - | Y | 228 |
| scored_0003 | 181 | 180 | 1 | Y | 49 | Y | 181 |
| scored_0012 | 168 | 167 | 1 | Y | 126 | Y | 168 |
| scored_0031 | 233 | 232 | 1 | Y | 45 | Y | 233 |
| scored_0035 | 99 | 98 | 1 | Y | 593 | Y | 99 |
| scored_0037 | 183 | 182 | 1 | Y | 60 | Y | 183 |
| scored_0047 | 158 | 157 | 1 | N | - | Y | 158 |
| scored_0051 | 260 | 259 | 1 | Y | 3 | Y | 260 |
| scored_0058 | 247 | 246 | 1 | Y | 4 | Y | 247 |
| scored_0060 | 239 | 238 | 1 | Y | 25 | Y | 239 |
| scored_0067 | 247 | 246 | 1 | N | - | Y | 247 |
| scored_0087 | 230 | 229 | 1 | Y | 35 | Y | 230 |
| scored_0094 | 234 | 233 | 1 | Y | 27 | Y | 234 |
| scored_0104 | 216 | 215 | 1 | Y | 43 | Y | 216 |
| scored_0106 | 202 | 201 | 1 | Y | 89 | Y | 202 |
| scored_0107 | 230 | 229 | 1 | Y | 43 | Y | 230 |
| scored_0110 | 151 | 150 | 1 | N | - | Y | 151 |
| scored_0119 | 193 | 192 | 1 | Y | 49 | Y | 193 |
| scored_0148 | 156 | 155 | 1 | Y | 89 | Y | 156 |
| scored_0159 | 201 | 200 | 1 | Y | 54 | Y | 201 |
| scored_0168 | 254 | 253 | 1 | Y | 2 | Y | 254 |
| scored_0170 | 199 | 198 | 1 | Y | 35 | Y | 199 |
| scored_0172 | 146 | 145 | 1 | N | - | Y | 146 |
| scored_0183 | 265 | 264 | 1 | Y | 2 | Y | 265 |
| scored_0203 | 188 | 187 | 1 | Y | 87 | Y | 188 |
| scored_0207 | 209 | 208 | 1 | N | - | Y | 209 |
| scored_0217 | 206 | 205 | 1 | Y | 38 | Y | 206 |
| scored_0218 | 262 | 261 | 1 | N | - | Y | 262 |
| scored_0249 | 239 | 238 | 1 | Y | 39 | Y | 239 |
| scored_0258 | 256 | 255 | 1 | N | - | Y | 256 |
| scored_0269 | 256 | 255 | 1 | Y | 4 | Y | 256 |
| scored_0285 | 197 | 196 | 1 | Y | 34 | Y | 197 |
| scored_0287 | 173 | 172 | 1 | Y | 71 | Y | 173 |
| scored_0292 | 46 | 45 | 1 | Y | 306 | Y | 46 |
| scored_0293 | 175 | 174 | 1 | Y | 66 | Y | 175 |
| scored_0314 | 166 | 165 | 1 | Y | 64 | Y | 166 |
| scored_0319 | 196 | 195 | 1 | N | - | Y | 196 |
| scored_0334 | 200 | 199 | 1 | Y | 70 | Y | 200 |
| scored_0357 | 212 | 211 | 1 | Y | 39 | Y | 212 |
| scored_0374 | 192 | 191 | 1 | Y | 56 | Y | 192 |
| scored_0400 | 210 | 209 | 1 | Y | 66 | Y | 210 |
| scored_0403 | 205 | 204 | 1 | Y | 86 | Y | 205 |
| scored_0424 | 193 | 192 | 1 | N | - | Y | 193 |
| scored_0440 | 166 | 165 | 1 | N | - | Y | 166 |
| scored_0441 | 157 | 156 | 1 | Y | 165 | Y | 157 |
| scored_0447 | 207 | 206 | 1 | Y | 51 | Y | 207 |
| scored_0470 | 239 | 238 | 1 | Y | 43 | Y | 239 |
| scored_0493 | 209 | 208 | 1 | Y | 45 | Y | 209 |
| scored_0504 | 163 | 162 | 1 | Y | 74 | Y | 163 |
| scored_0526 | 197 | 196 | 1 | Y | 93 | Y | 197 |
| scored_0552 | 206 | 205 | 1 | Y | 66 | Y | 206 |
| scored_0571 | 170 | 169 | 1 | N | - | Y | 170 |
| scored_0580 | 204 | 203 | 1 | Y | 42 | Y | 204 |
| scored_0582 | 153 | 152 | 1 | Y | 59 | Y | 153 |
| scored_0612 | 243 | 242 | 1 | N | - | Y | 243 |
| scored_0622 | 152 | 151 | 1 | Y | 94 | Y | 152 |
| scored_0638 | 248 | 247 | 1 | Y | 6 | Y | 248 |
| scored_0647 | 195 | 194 | 1 | Y | 37 | Y | 195 |
| scored_0655 | 240 | 239 | 1 | Y | 18 | Y | 240 |
| scored_0702 | 198 | 197 | 1 | N | - | Y | 198 |
| scored_0706 | 163 | 162 | 1 | Y | 144 | Y | 163 |
| scored_0712 | 165 | 164 | 1 | N | - | Y | 165 |
| scored_0725 | 194 | 193 | 1 | Y | 35 | Y | 194 |
| scored_0728 | 238 | 237 | 1 | Y | 23 | Y | 238 |
| scored_0744 | 258 | 257 | 1 | Y | 3 | Y | 258 |
| scored_0751 | 187 | 186 | 1 | Y | 39 | Y | 187 |
| scored_0757 | 118 | 117 | 1 | Y | 155 | Y | 118 |
| scored_0762 | 249 | 248 | 1 | Y | 3 | Y | 249 |
| scored_0774 | 257 | 256 | 1 | Y | 3 | Y | 257 |
| scored_0788 | 202 | 201 | 1 | N | - | Y | 202 |
| scored_0790 | 193 | 192 | 1 | Y | 51 | Y | 193 |
| scored_0797 | 69 | 68 | 1 | Y | 732 | Y | 69 |
| scored_0799 | 216 | 215 | 1 | Y | 38 | Y | 216 |
| scored_0808 | 231 | 230 | 1 | Y | 40 | Y | 231 |
| scored_0819 | 196 | 195 | 1 | Y | 33 | Y | 196 |
| scored_0820 | 194 | 193 | 1 | Y | 36 | Y | 194 |
| scored_0821 | 89 | 88 | 1 | Y | 272 | Y | 89 |
| scored_0840 | 214 | 213 | 1 | N | - | Y | 214 |
| scored_0845 | 202 | 201 | 1 | Y | 95 | Y | 202 |
| scored_0865 | 218 | 217 | 1 | Y | 62 | Y | 218 |
| scored_0876 | 185 | 184 | 1 | N | - | Y | 185 |
| scored_0939 | 206 | 205 | 1 | Y | 50 | Y | 206 |
| scored_0952 | 200 | 199 | 1 | Y | 74 | Y | 200 |
| scored_0979 | 155 | 154 | 1 | N | - | Y | 155 |
| scored_0991 | 156 | 155 | 1 | Y | 98 | Y | 156 |
