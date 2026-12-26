# Coin tracker

Updated 2026-12-26 22:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18232 (each once, at first sight)
- Scam filter: 12558 pass, 5674 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4822 | 4813 | -17% | -7% | 4783 | -30% | -31% | 4709 | -34% | -47% | 22% of 4813 | +19113% |
| soltracker | 12470 | 12446 | -19% | -51% | 12307 | -32% | -60% | 11981 | -35% | -64% | 16% of 12453 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18232 | 18195 | -18% | -43% | 18030 | -31% | -57% | 17637 | -34% | -62% | 18% of 18206 | +5144% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5674 | 5663 | -13% | -39% | 5596 | -39% | -61% | 5467 | -41% | -65% | 23% of 5667 | +16377% |
| pass | 12558 | 12532 | -19% | -44% | 12434 | -27% | -56% | 12170 | -31% | -61% | 16% of 12539 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13993 | 13965 | -20% | -51% | 13816 | -33% | -61% | 13476 | -37% | -65% | 17% of 13973 | +102% |
| yes | 4239 | 4230 | -11% | -2% | 4214 | -23% | -9% | 4161 | -27% | -19% | 23% of 4233 | +21679% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13384 | 13356 | -18% | -49% | 13221 | -32% | -59% | 12902 | -35% | -63% | 17% of 13367 | +102% |
| yes | 4822 | 4813 | -17% | -7% | 4783 | -30% | -31% | 4709 | -34% | -47% | 22% of 4813 | +19113% |
