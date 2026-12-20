# Coin tracker

Updated 2026-12-20 18:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14363 (each once, at first sight)
- Scam filter: 10125 pass, 4238 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4065 | 4060 | -16% | -4% | 4043 | -28% | -17% | 3962 | -32% | -29% | 20% of 4060 | +22593% |
| soltracker | 9309 | 9275 | -19% | -51% | 9161 | -30% | -60% | 8808 | -35% | -64% | 16% of 9282 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14363 | 14320 | -17% | -39% | 14190 | -29% | -56% | 13760 | -34% | -61% | 18% of 14331 | +6510% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4238 | 4224 | -12% | -31% | 4182 | -36% | -60% | 4028 | -41% | -65% | 23% of 4228 | +21878% |
| pass | 10125 | 10096 | -19% | -40% | 10008 | -26% | -55% | 9732 | -31% | -60% | 16% of 10103 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10637 | 10598 | -20% | -51% | 10477 | -31% | -61% | 10103 | -37% | -65% | 17% of 10606 | +104% |
| yes | 3726 | 3722 | -10% | -1% | 3713 | -22% | -6% | 3657 | -26% | -14% | 22% of 3725 | +24591% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10272 | 10234 | -17% | -48% | 10121 | -29% | -59% | 9772 | -35% | -63% | 18% of 10245 | +104% |
| yes | 4065 | 4060 | -16% | -4% | 4043 | -28% | -17% | 3962 | -32% | -29% | 20% of 4060 | +22593% |
