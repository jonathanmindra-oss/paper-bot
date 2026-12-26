# Coin tracker

Updated 2026-12-26 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17877 (each once, at first sight)
- Scam filter: 12326 pass, 5551 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4760 | 4758 | -17% | -7% | 4739 | -30% | -30% | 4640 | -34% | -44% | 22% of 4758 | +19289% |
| soltracker | 12170 | 12150 | -18% | -51% | 12053 | -32% | -60% | 11703 | -35% | -64% | 16% of 12157 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17877 | 17852 | -17% | -43% | 17738 | -31% | -57% | 17295 | -34% | -62% | 18% of 17863 | +5228% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5551 | 5542 | -13% | -38% | 5496 | -39% | -61% | 5339 | -40% | -65% | 23% of 5546 | +16674% |
| pass | 12326 | 12310 | -19% | -44% | 12242 | -27% | -56% | 11956 | -31% | -61% | 16% of 12317 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13675 | 13654 | -19% | -51% | 13555 | -33% | -61% | 13179 | -36% | -65% | 17% of 13662 | +103% |
| yes | 4202 | 4198 | -10% | -2% | 4183 | -23% | -9% | 4116 | -27% | -18% | 23% of 4201 | +21839% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13091 | 13068 | -17% | -49% | 12973 | -31% | -59% | 12629 | -34% | -63% | 17% of 13079 | +103% |
| yes | 4760 | 4758 | -17% | -7% | 4739 | -30% | -30% | 4640 | -34% | -44% | 22% of 4758 | +19289% |
