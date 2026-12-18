# Coin tracker

Updated 2026-12-18 22:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13381 (each once, at first sight)
- Scam filter: 9499 pass, 3882 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3885 | 3877 | -16% | -3% | 3853 | -27% | -15% | 3769 | -32% | -26% | 19% of 3877 | +23704% |
| soltracker | 8500 | 8463 | -19% | -51% | 8338 | -31% | -61% | 7950 | -36% | -65% | 16% of 8470 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13381 | 13332 | -17% | -38% | 13187 | -29% | -56% | 12720 | -35% | -61% | 18% of 13343 | +6996% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3882 | 3868 | -12% | -29% | 3811 | -39% | -60% | 3663 | -42% | -65% | 23% of 3872 | +23993% |
| pass | 9499 | 9464 | -19% | -40% | 9376 | -25% | -55% | 9057 | -32% | -60% | 16% of 9471 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9773 | 9733 | -20% | -51% | 9605 | -32% | -61% | 9194 | -38% | -65% | 17% of 9741 | +102% |
| yes | 3608 | 3599 | -9% | -1% | 3582 | -22% | -6% | 3526 | -26% | -13% | 22% of 3602 | +25489% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9470 | 9429 | -18% | -48% | 9308 | -30% | -59% | 8925 | -36% | -63% | 18% of 9440 | +102% |
| yes | 3885 | 3877 | -16% | -3% | 3853 | -27% | -15% | 3769 | -32% | -26% | 19% of 3877 | +23704% |
