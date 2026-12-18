# Coin tracker

Updated 2026-12-18 15:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13176 (each once, at first sight)
- Scam filter: 9363 pass, 3813 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3851 | 3848 | -16% | -3% | 3832 | -27% | -15% | 3725 | -31% | -24% | 19% of 3848 | +23833% |
| soltracker | 8325 | 8290 | -19% | -51% | 8219 | -30% | -61% | 7813 | -36% | -65% | 16% of 8297 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13176 | 13134 | -17% | -38% | 13048 | -29% | -56% | 12540 | -34% | -61% | 18% of 13145 | +7070% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3813 | 3794 | -12% | -29% | 3764 | -39% | -60% | 3617 | -41% | -65% | 23% of 3798 | +24291% |
| pass | 9363 | 9340 | -19% | -40% | 9284 | -25% | -55% | 8923 | -31% | -60% | 16% of 9347 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9591 | 9553 | -20% | -51% | 9475 | -32% | -61% | 9045 | -37% | -65% | 17% of 9561 | +102% |
| yes | 3585 | 3581 | -9% | -1% | 3573 | -22% | -6% | 3495 | -26% | -12% | 22% of 3584 | +25553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9299 | 9260 | -18% | -48% | 9190 | -30% | -59% | 8789 | -36% | -63% | 18% of 9271 | +102% |
| yes | 3851 | 3848 | -16% | -3% | 3832 | -27% | -15% | 3725 | -31% | -24% | 19% of 3848 | +23833% |
