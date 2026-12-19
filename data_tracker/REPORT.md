# Coin tracker

Updated 2026-12-19 03:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13501 (each once, at first sight)
- Scam filter: 9577 pass, 3924 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3917 | 3911 | -16% | -3% | 3881 | -27% | -15% | 3809 | -32% | -26% | 19% of 3911 | +23533% |
| soltracker | 8589 | 8581 | -19% | -51% | 8480 | -31% | -60% | 8094 | -36% | -65% | 16% of 8588 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13501 | 13483 | -17% | -38% | 13353 | -29% | -56% | 12902 | -34% | -61% | 18% of 13494 | +6910% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3924 | 3919 | -13% | -29% | 3873 | -39% | -60% | 3715 | -41% | -65% | 23% of 3923 | +23610% |
| pass | 9577 | 9564 | -19% | -40% | 9480 | -25% | -55% | 9187 | -32% | -60% | 16% of 9571 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9871 | 9859 | -20% | -51% | 9751 | -32% | -61% | 9343 | -37% | -65% | 17% of 9867 | +102% |
| yes | 3630 | 3624 | -9% | -1% | 3602 | -22% | -6% | 3559 | -26% | -13% | 22% of 3627 | +25348% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9558 | 9546 | -18% | -48% | 9446 | -30% | -59% | 9067 | -36% | -63% | 18% of 9557 | +102% |
| yes | 3917 | 3911 | -16% | -3% | 3881 | -27% | -15% | 3809 | -32% | -26% | 19% of 3911 | +23533% |
