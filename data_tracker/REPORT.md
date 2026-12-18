# Coin tracker

Updated 2026-12-18 21:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13364 (each once, at first sight)
- Scam filter: 9487 pass, 3877 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3883 | 3875 | -16% | -3% | 3850 | -27% | -15% | 3764 | -31% | -26% | 19% of 3875 | +23722% |
| soltracker | 8485 | 8451 | -19% | -51% | 8320 | -31% | -61% | 7940 | -36% | -65% | 16% of 8458 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13364 | 13318 | -17% | -38% | 13166 | -29% | -56% | 12705 | -34% | -61% | 18% of 13329 | +7007% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3877 | 3859 | -12% | -29% | 3809 | -39% | -60% | 3661 | -41% | -65% | 23% of 3863 | +24005% |
| pass | 9487 | 9459 | -19% | -40% | 9357 | -25% | -55% | 9044 | -32% | -60% | 16% of 9466 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9758 | 9720 | -20% | -51% | 9584 | -32% | -61% | 9184 | -38% | -65% | 17% of 9728 | +102% |
| yes | 3606 | 3598 | -9% | -1% | 3582 | -22% | -6% | 3521 | -26% | -13% | 22% of 3601 | +25489% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9455 | 9417 | -18% | -48% | 9290 | -30% | -59% | 8915 | -36% | -63% | 18% of 9428 | +102% |
| yes | 3883 | 3875 | -16% | -3% | 3850 | -27% | -15% | 3764 | -31% | -26% | 19% of 3875 | +23722% |
