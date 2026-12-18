# Coin tracker

Updated 2026-12-18 21:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13345 (each once, at first sight)
- Scam filter: 9472 pass, 3873 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3879 | 3872 | -16% | -3% | 3849 | -27% | -15% | 3758 | -31% | -26% | 19% of 3872 | +23729% |
| soltracker | 8470 | 8451 | -19% | -51% | 8306 | -31% | -61% | 7940 | -36% | -65% | 16% of 8458 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13345 | 13315 | -17% | -38% | 13151 | -29% | -56% | 12699 | -34% | -61% | 18% of 13326 | +7015% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3873 | 3857 | -12% | -29% | 3803 | -39% | -60% | 3661 | -41% | -65% | 23% of 3861 | +24043% |
| pass | 9472 | 9458 | -19% | -40% | 9348 | -25% | -55% | 9038 | -32% | -60% | 16% of 9465 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9742 | 9720 | -20% | -51% | 9570 | -32% | -61% | 9182 | -38% | -65% | 17% of 9728 | +102% |
| yes | 3603 | 3595 | -9% | -1% | 3581 | -22% | -6% | 3517 | -26% | -13% | 22% of 3598 | +25496% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9440 | 9417 | -18% | -48% | 9276 | -30% | -59% | 8915 | -36% | -63% | 18% of 9428 | +102% |
| yes | 3879 | 3872 | -16% | -3% | 3849 | -27% | -15% | 3758 | -31% | -26% | 19% of 3872 | +23729% |
