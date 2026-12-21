# Coin tracker

Updated 2026-12-21 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14666 (each once, at first sight)
- Scam filter: 10313 pass, 4353 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4117 | 4116 | -16% | -4% | 4097 | -28% | -18% | 4024 | -32% | -30% | 20% of 4116 | +22297% |
| soltracker | 9564 | 9535 | -18% | -51% | 9434 | -30% | -60% | 9060 | -34% | -64% | 16% of 9542 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14666 | 14632 | -17% | -39% | 14514 | -29% | -56% | 14070 | -33% | -61% | 18% of 14643 | +6367% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4353 | 4342 | -11% | -31% | 4298 | -37% | -60% | 4136 | -38% | -65% | 23% of 4346 | +21291% |
| pass | 10313 | 10290 | -19% | -41% | 10216 | -26% | -55% | 9934 | -31% | -60% | 16% of 10297 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10905 | 10874 | -19% | -51% | 10770 | -31% | -61% | 10374 | -36% | -65% | 17% of 10882 | +104% |
| yes | 3761 | 3758 | -10% | -1% | 3744 | -22% | -6% | 3696 | -27% | -14% | 23% of 3761 | +24388% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10523 | 10490 | -17% | -48% | 10391 | -29% | -59% | 10020 | -34% | -63% | 18% of 10501 | +104% |
| yes | 4117 | 4116 | -16% | -4% | 4097 | -28% | -18% | 4024 | -32% | -30% | 20% of 4116 | +22297% |
