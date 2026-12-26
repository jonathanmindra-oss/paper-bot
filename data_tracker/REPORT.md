# Coin tracker

Updated 2026-12-26 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17792 (each once, at first sight)
- Scam filter: 12274 pass, 5518 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4749 | 4744 | -17% | -7% | 4718 | -29% | -30% | 4629 | -34% | -45% | 21% of 4744 | +19375% |
| soltracker | 12094 | 12068 | -18% | -51% | 11996 | -32% | -60% | 11632 | -34% | -64% | 16% of 12075 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17792 | 17757 | -17% | -43% | 17661 | -31% | -57% | 17213 | -34% | -62% | 18% of 17768 | +5250% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5518 | 5503 | -13% | -38% | 5470 | -39% | -60% | 5308 | -40% | -65% | 23% of 5507 | +16753% |
| pass | 12274 | 12254 | -19% | -44% | 12191 | -27% | -56% | 11905 | -31% | -61% | 16% of 12261 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13597 | 13570 | -20% | -51% | 13491 | -33% | -61% | 13105 | -36% | -65% | 17% of 13578 | +103% |
| yes | 4195 | 4187 | -10% | -2% | 4170 | -23% | -9% | 4108 | -27% | -18% | 23% of 4190 | +21907% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13017 | 12987 | -17% | -49% | 12917 | -31% | -59% | 12558 | -34% | -63% | 17% of 12998 | +103% |
| yes | 4749 | 4744 | -17% | -7% | 4718 | -29% | -30% | 4629 | -34% | -45% | 21% of 4744 | +19375% |
