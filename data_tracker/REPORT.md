# Coin tracker

Updated 2026-12-18 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13362 (each once, at first sight)
- Scam filter: 9485 pass, 3877 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3881 | 3873 | -16% | -3% | 3849 | -27% | -15% | 3762 | -31% | -26% | 19% of 3873 | +23729% |
| soltracker | 8485 | 8451 | -19% | -51% | 8320 | -31% | -61% | 7940 | -36% | -65% | 16% of 8458 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13362 | 13316 | -17% | -38% | 13165 | -29% | -56% | 12703 | -34% | -61% | 18% of 13327 | +7008% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3877 | 3857 | -12% | -29% | 3809 | -39% | -60% | 3661 | -41% | -65% | 23% of 3861 | +24005% |
| pass | 9485 | 9459 | -19% | -40% | 9356 | -25% | -55% | 9042 | -32% | -60% | 16% of 9466 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9757 | 9720 | -20% | -51% | 9584 | -32% | -61% | 9183 | -38% | -65% | 17% of 9728 | +102% |
| yes | 3605 | 3596 | -9% | -1% | 3581 | -22% | -6% | 3520 | -26% | -13% | 22% of 3599 | +25496% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9455 | 9417 | -18% | -48% | 9290 | -30% | -59% | 8915 | -36% | -63% | 18% of 9428 | +102% |
| yes | 3881 | 3873 | -16% | -3% | 3849 | -27% | -15% | 3762 | -31% | -26% | 19% of 3873 | +23729% |
