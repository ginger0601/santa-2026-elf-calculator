# DSH hint-union audit

> 基线：本地验证最佳 **124,166**（SHA-256 `047bdf7366352f9ea7cdf2d6ab62d33fb8da739beea11a74297fafb24e80e89e`，含 Codex joint2 的 0870 187→186、0373 193→192）。
> `lengths.csv` = `liuzewen123/santa-2026-lengths-124053` 的公开长度表（1000 行，总 124,053）；`hints_all.csv` = `data/watch/hints_all.csv`（129 行，来自 pawekonrad / yashashmathur01 / cosmorin 等公开长度合集）。
> 提示只用于排优先级，不是程序，也不保证能兑现；只有 `frontier.replay` 通过且严格更短的候选才替换。

- candidate: `submissions\local-verified-124166\candidate.csv` (1000 rows, total **124,166**)
- length signals: `lengths.csv`, `hints_all.csv`

| signal | puzzles with hint < current | gap sum | max gap |
|---|---:|---:|---:|
| lengths.csv | 114 | 158 | 6 |
| hints_all.csv | 102 | 162 | 6 |
| union | 170 | 271 | 6 |

Union gap distribution: {1: 109, 2: 36, 3: 17, 4: 3, 5: 3, 6: 2}
Puzzles whose shorter hint is supplied by only one signal: lengths.csv: 78 puzzles / gap sum 121; hints_all.csv: 65 puzzles / gap sum 123.

## Top 40 union gaps

| id | current | hint | gap | source |
|---|---:|---:|---:|---|
| scored_0992 | 242 | 236 | 6 | lengths.csv |
| scored_0993 | 193 | 187 | 6 | hints_all.csv |
| scored_0117 | 181 | 176 | 5 | hints_all.csv |
| scored_0257 | 171 | 166 | 5 | hints_all.csv |
| scored_0508 | 178 | 173 | 5 | hints_all.csv |
| scored_0204 | 191 | 187 | 4 | hints_all.csv |
| scored_0494 | 199 | 195 | 4 | hints_all.csv |
| scored_0580 | 204 | 200 | 4 | hints_all.csv |
| scored_0090 | 163 | 160 | 3 | hints_all.csv |
| scored_0251 | 191 | 188 | 3 | lengths.csv |
| scored_0400 | 208 | 205 | 3 | hints_all.csv |
| scored_0442 | 158 | 155 | 3 | hints_all.csv |
| scored_0448 | 193 | 190 | 3 | hints_all.csv |
| scored_0468 | 143 | 140 | 3 | lengths.csv |
| scored_0527 | 195 | 192 | 3 | lengths.csv |
| scored_0581 | 237 | 234 | 3 | lengths.csv |
| scored_0594 | 200 | 197 | 3 | hints_all.csv |
| scored_0725 | 194 | 191 | 3 | hints_all.csv |
| scored_0729 | 259 | 256 | 3 | lengths.csv |
| scored_0781 | 227 | 224 | 3 | lengths.csv |
| scored_0815 | 185 | 182 | 3 | lengths.csv |
| scored_0840 | 214 | 211 | 3 | hints_all.csv |
| scored_0848 | 234 | 231 | 3 | lengths.csv |
| scored_0857 | 193 | 190 | 3 | lengths.csv |
| scored_0876 | 185 | 182 | 3 | hints_all.csv |
| scored_0033 | 199 | 197 | 2 | lengths.csv |
| scored_0074 | 196 | 194 | 2 | lengths.csv |
| scored_0111 | 187 | 185 | 2 | hints_all.csv |
| scored_0146 | 246 | 244 | 2 | lengths.csv |
| scored_0148 | 156 | 154 | 2 | hints_all.csv |
| scored_0163 | 235 | 233 | 2 | lengths.csv |
| scored_0165 | 227 | 225 | 2 | lengths.csv |
| scored_0167 | 230 | 228 | 2 | lengths.csv |
| scored_0207 | 209 | 207 | 2 | hints_all.csv |
| scored_0230 | 198 | 196 | 2 | hints_all.csv |
| scored_0255 | 256 | 254 | 2 | lengths.csv |
| scored_0265 | 175 | 173 | 2 | hints_all.csv |
| scored_0268 | 181 | 179 | 2 | lengths.csv |
| scored_0279 | 243 | 241 | 2 | lengths.csv |
| scored_0299 | 88 | 86 | 2 | hints_all.csv |

## All union gaps

| id | current | hint | gap | source |
|---|---:|---:|---:|---|
| scored_0992 | 242 | 236 | 6 | lengths.csv |
| scored_0993 | 193 | 187 | 6 | hints_all.csv |
| scored_0117 | 181 | 176 | 5 | hints_all.csv |
| scored_0257 | 171 | 166 | 5 | hints_all.csv |
| scored_0508 | 178 | 173 | 5 | hints_all.csv |
| scored_0204 | 191 | 187 | 4 | hints_all.csv |
| scored_0494 | 199 | 195 | 4 | hints_all.csv |
| scored_0580 | 204 | 200 | 4 | hints_all.csv |
| scored_0090 | 163 | 160 | 3 | hints_all.csv |
| scored_0251 | 191 | 188 | 3 | lengths.csv |
| scored_0400 | 208 | 205 | 3 | hints_all.csv |
| scored_0442 | 158 | 155 | 3 | hints_all.csv |
| scored_0448 | 193 | 190 | 3 | hints_all.csv |
| scored_0468 | 143 | 140 | 3 | lengths.csv |
| scored_0527 | 195 | 192 | 3 | lengths.csv |
| scored_0581 | 237 | 234 | 3 | lengths.csv |
| scored_0594 | 200 | 197 | 3 | hints_all.csv |
| scored_0725 | 194 | 191 | 3 | hints_all.csv |
| scored_0729 | 259 | 256 | 3 | lengths.csv |
| scored_0781 | 227 | 224 | 3 | lengths.csv |
| scored_0815 | 185 | 182 | 3 | lengths.csv |
| scored_0840 | 214 | 211 | 3 | hints_all.csv |
| scored_0848 | 234 | 231 | 3 | lengths.csv |
| scored_0857 | 193 | 190 | 3 | lengths.csv |
| scored_0876 | 185 | 182 | 3 | hints_all.csv |
| scored_0033 | 199 | 197 | 2 | lengths.csv |
| scored_0074 | 196 | 194 | 2 | lengths.csv |
| scored_0111 | 187 | 185 | 2 | hints_all.csv |
| scored_0146 | 246 | 244 | 2 | lengths.csv |
| scored_0148 | 156 | 154 | 2 | hints_all.csv |
| scored_0163 | 235 | 233 | 2 | lengths.csv |
| scored_0165 | 227 | 225 | 2 | lengths.csv |
| scored_0167 | 230 | 228 | 2 | lengths.csv |
| scored_0207 | 209 | 207 | 2 | hints_all.csv |
| scored_0230 | 198 | 196 | 2 | hints_all.csv |
| scored_0255 | 256 | 254 | 2 | lengths.csv |
| scored_0265 | 175 | 173 | 2 | hints_all.csv |
| scored_0268 | 181 | 179 | 2 | lengths.csv |
| scored_0279 | 243 | 241 | 2 | lengths.csv |
| scored_0299 | 88 | 86 | 2 | hints_all.csv |
| scored_0321 | 258 | 256 | 2 | lengths.csv |
| scored_0373 | 192 | 190 | 2 | lengths.csv |
| scored_0403 | 205 | 203 | 2 | hints_all.csv |
| scored_0438 | 172 | 170 | 2 | lengths.csv |
| scored_0444 | 228 | 226 | 2 | lengths.csv |
| scored_0446 | 231 | 229 | 2 | lengths.csv |
| scored_0497 | 158 | 156 | 2 | hints_all.csv |
| scored_0536 | 230 | 228 | 2 | lengths.csv |
| scored_0682 | 247 | 245 | 2 | lengths.csv |
| scored_0698 | 202 | 200 | 2 | lengths.csv |
| scored_0748 | 212 | 210 | 2 | hints_all.csv |
| scored_0788 | 202 | 200 | 2 | hints_all.csv |
| scored_0793 | 187 | 185 | 2 | lengths.csv |
| scored_0813 | 205 | 203 | 2 | lengths.csv |
| scored_0826 | 185 | 183 | 2 | hints_all.csv |
| scored_0859 | 206 | 204 | 2 | hints_all.csv |
| scored_0870 | 186 | 184 | 2 | lengths.csv |
| scored_0905 | 216 | 214 | 2 | hints_all.csv |
| scored_0944 | 191 | 189 | 2 | hints_all.csv |
| scored_0964 | 184 | 182 | 2 | hints_all.csv |
| scored_0965 | 177 | 175 | 2 | hints_all.csv |
| scored_0001 | 214 | 213 | 1 | lengths.csv+hints_all.csv |
| scored_0002 | 228 | 227 | 1 | lengths.csv |
| scored_0003 | 181 | 180 | 1 | lengths.csv |
| scored_0016 | 120 | 119 | 1 | hints_all.csv |
| scored_0031 | 233 | 232 | 1 | lengths.csv |
| scored_0035 | 99 | 98 | 1 | lengths.csv |
| scored_0037 | 183 | 182 | 1 | lengths.csv+hints_all.csv |
| scored_0038 | 134 | 133 | 1 | lengths.csv |
| scored_0047 | 158 | 157 | 1 | lengths.csv |
| scored_0051 | 260 | 259 | 1 | lengths.csv |
| scored_0058 | 247 | 246 | 1 | lengths.csv+hints_all.csv |
| scored_0060 | 239 | 238 | 1 | lengths.csv |
| scored_0067 | 247 | 246 | 1 | lengths.csv |
| scored_0087 | 230 | 229 | 1 | lengths.csv+hints_all.csv |
| scored_0094 | 234 | 233 | 1 | lengths.csv |
| scored_0104 | 216 | 215 | 1 | lengths.csv+hints_all.csv |
| scored_0106 | 202 | 201 | 1 | lengths.csv |
| scored_0107 | 230 | 229 | 1 | lengths.csv |
| scored_0110 | 151 | 150 | 1 | lengths.csv |
| scored_0119 | 193 | 192 | 1 | lengths.csv |
| scored_0159 | 201 | 200 | 1 | lengths.csv |
| scored_0168 | 254 | 253 | 1 | lengths.csv |
| scored_0170 | 199 | 198 | 1 | lengths.csv |
| scored_0172 | 146 | 145 | 1 | lengths.csv+hints_all.csv |
| scored_0174 | 115 | 114 | 1 | hints_all.csv |
| scored_0176 | 97 | 96 | 1 | hints_all.csv |
| scored_0183 | 265 | 264 | 1 | lengths.csv |
| scored_0203 | 188 | 187 | 1 | lengths.csv+hints_all.csv |
| scored_0217 | 206 | 205 | 1 | lengths.csv |
| scored_0218 | 262 | 261 | 1 | lengths.csv |
| scored_0224 | 168 | 167 | 1 | hints_all.csv |
| scored_0249 | 239 | 238 | 1 | lengths.csv |
| scored_0258 | 256 | 255 | 1 | lengths.csv |
| scored_0269 | 256 | 255 | 1 | lengths.csv |
| scored_0273 | 166 | 165 | 1 | hints_all.csv |
| scored_0275 | 135 | 134 | 1 | hints_all.csv |
| scored_0285 | 197 | 196 | 1 | lengths.csv+hints_all.csv |
| scored_0287 | 172 | 171 | 1 | hints_all.csv |
| scored_0292 | 46 | 45 | 1 | lengths.csv |
| scored_0293 | 175 | 174 | 1 | lengths.csv+hints_all.csv |
| scored_0314 | 166 | 165 | 1 | lengths.csv+hints_all.csv |
| scored_0319 | 196 | 195 | 1 | lengths.csv |
| scored_0324 | 153 | 152 | 1 | hints_all.csv |
| scored_0328 | 196 | 195 | 1 | hints_all.csv |
| scored_0333 | 200 | 199 | 1 | hints_all.csv |
| scored_0334 | 200 | 199 | 1 | lengths.csv+hints_all.csv |
| scored_0335 | 172 | 171 | 1 | hints_all.csv |
| scored_0349 | 159 | 158 | 1 | hints_all.csv |
| scored_0357 | 212 | 211 | 1 | lengths.csv+hints_all.csv |
| scored_0374 | 192 | 191 | 1 | lengths.csv+hints_all.csv |
| scored_0398 | 194 | 193 | 1 | hints_all.csv |
| scored_0424 | 193 | 192 | 1 | lengths.csv+hints_all.csv |
| scored_0440 | 166 | 165 | 1 | lengths.csv+hints_all.csv |
| scored_0441 | 157 | 156 | 1 | lengths.csv |
| scored_0447 | 207 | 206 | 1 | lengths.csv+hints_all.csv |
| scored_0451 | 104 | 103 | 1 | hints_all.csv |
| scored_0470 | 239 | 238 | 1 | lengths.csv |
| scored_0482 | 167 | 166 | 1 | hints_all.csv |
| scored_0493 | 209 | 208 | 1 | lengths.csv |
| scored_0504 | 163 | 162 | 1 | lengths.csv+hints_all.csv |
| scored_0526 | 197 | 196 | 1 | lengths.csv |
| scored_0552 | 206 | 205 | 1 | lengths.csv+hints_all.csv |
| scored_0571 | 170 | 169 | 1 | lengths.csv |
| scored_0576 | 150 | 149 | 1 | hints_all.csv |
| scored_0582 | 153 | 152 | 1 | lengths.csv+hints_all.csv |
| scored_0612 | 243 | 242 | 1 | lengths.csv |
| scored_0622 | 152 | 151 | 1 | lengths.csv |
| scored_0628 | 196 | 195 | 1 | hints_all.csv |
| scored_0638 | 248 | 247 | 1 | lengths.csv+hints_all.csv |
| scored_0647 | 195 | 194 | 1 | lengths.csv+hints_all.csv |
| scored_0655 | 240 | 239 | 1 | lengths.csv |
| scored_0662 | 152 | 151 | 1 | hints_all.csv |
| scored_0671 | 167 | 166 | 1 | hints_all.csv |
| scored_0680 | 176 | 175 | 1 | hints_all.csv |
| scored_0687 | 212 | 211 | 1 | hints_all.csv |
| scored_0702 | 198 | 197 | 1 | lengths.csv |
| scored_0706 | 163 | 162 | 1 | lengths.csv+hints_all.csv |
| scored_0712 | 165 | 164 | 1 | lengths.csv |
| scored_0728 | 238 | 237 | 1 | lengths.csv |
| scored_0744 | 258 | 257 | 1 | lengths.csv |
| scored_0751 | 187 | 186 | 1 | lengths.csv |
| scored_0756 | 138 | 137 | 1 | hints_all.csv |
| scored_0762 | 249 | 248 | 1 | lengths.csv |
| scored_0766 | 195 | 194 | 1 | hints_all.csv |
| scored_0774 | 257 | 256 | 1 | lengths.csv |
| scored_0790 | 193 | 192 | 1 | lengths.csv |
| scored_0797 | 69 | 68 | 1 | lengths.csv |
| scored_0799 | 216 | 215 | 1 | lengths.csv+hints_all.csv |
| scored_0808 | 231 | 230 | 1 | lengths.csv |
| scored_0819 | 196 | 195 | 1 | lengths.csv+hints_all.csv |
| scored_0820 | 194 | 193 | 1 | lengths.csv+hints_all.csv |
| scored_0821 | 89 | 88 | 1 | lengths.csv |
| scored_0827 | 166 | 165 | 1 | hints_all.csv |
| scored_0834 | 201 | 200 | 1 | hints_all.csv |
| scored_0839 | 159 | 158 | 1 | hints_all.csv |
| scored_0845 | 202 | 201 | 1 | lengths.csv |
| scored_0860 | 130 | 129 | 1 | hints_all.csv |
| scored_0865 | 218 | 217 | 1 | lengths.csv |
| scored_0875 | 151 | 150 | 1 | hints_all.csv |
| scored_0906 | 193 | 192 | 1 | hints_all.csv |
| scored_0915 | 169 | 168 | 1 | hints_all.csv |
| scored_0939 | 206 | 205 | 1 | lengths.csv |
| scored_0952 | 200 | 199 | 1 | lengths.csv |
| scored_0970 | 216 | 215 | 1 | hints_all.csv |
| scored_0973 | 96 | 95 | 1 | hints_all.csv |
| scored_0974 | 214 | 213 | 1 | hints_all.csv |
| scored_0979 | 155 | 154 | 1 | lengths.csv+hints_all.csv |
| scored_0989 | 75 | 74 | 1 | hints_all.csv |
| scored_0991 | 156 | 155 | 1 | lengths.csv+hints_all.csv |

Hint lengths are public claims; a gap is not a proof that a program exists at that length. Only a valid replayed program replaces the current candidate.
