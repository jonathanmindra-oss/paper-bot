# Coin tracker

Updated 2026-12-19 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13552 (each once, at first sight)
- Scam filter: 9610 pass, 3942 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3933 | 3929 | -16% | -3% | 3904 | -27% | -15% | 3825 | -32% | -27% | 19% of 3929 | +23395% |
| soltracker | 8624 | 8596 | -19% | -51% | 8568 | -31% | -60% | 8162 | -36% | -65% | 16% of 8603 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13552 | 13516 | -17% | -38% | 13463 | -29% | -56% | 12985 | -35% | -61% | 18% of 13527 | +6855% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3942 | 3926 | -13% | -29% | 3914 | -39% | -60% | 3747 | -41% | -65% | 23% of 3930 | +23364% |
| pass | 9610 | 9590 | -19% | -40% | 9549 | -25% | -55% | 9238 | -32% | -60% | 16% of 9597 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9910 | 9881 | -20% | -51% | 9844 | -32% | -61% | 9416 | -38% | -65% | 17% of 9889 | +102% |
| yes | 3642 | 3635 | -9% | -1% | 3619 | -22% | -6% | 3569 | -26% | -13% | 22% of 3638 | +25229% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9593 | 9561 | -18% | -48% | 9533 | -30% | -59% | 9134 | -36% | -63% | 18% of 9572 | +102% |
| yes | 3933 | 3929 | -16% | -3% | 3904 | -27% | -15% | 3825 | -32% | -27% | 19% of 3929 | +23395% |
