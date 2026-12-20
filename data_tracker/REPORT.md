# Coin tracker

Updated 2026-12-20 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14228 (each once, at first sight)
- Scam filter: 10030 pass, 4198 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4046 | 4043 | -16% | -4% | 4033 | -28% | -17% | 3943 | -32% | -28% | 20% of 4043 | +22649% |
| soltracker | 9192 | 9159 | -19% | -51% | 9081 | -30% | -60% | 8691 | -35% | -64% | 16% of 9166 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14228 | 14188 | -17% | -39% | 14100 | -29% | -56% | 13624 | -34% | -61% | 18% of 14199 | +6551% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4198 | 4182 | -12% | -31% | 4151 | -37% | -60% | 3972 | -41% | -65% | 23% of 4186 | +22041% |
| pass | 10030 | 10006 | -19% | -41% | 9949 | -26% | -55% | 9652 | -31% | -60% | 16% of 10013 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10510 | 10475 | -20% | -51% | 10395 | -31% | -61% | 9978 | -36% | -65% | 17% of 10483 | +104% |
| yes | 3718 | 3713 | -10% | -1% | 3705 | -22% | -6% | 3646 | -26% | -14% | 22% of 3716 | +24644% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10156 | 10119 | -17% | -48% | 10041 | -29% | -59% | 9655 | -35% | -63% | 18% of 10130 | +104% |
| yes | 4046 | 4043 | -16% | -4% | 4033 | -28% | -17% | 3943 | -32% | -28% | 20% of 4043 | +22649% |
