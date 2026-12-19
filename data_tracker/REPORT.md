# Coin tracker

Updated 2026-12-19 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13931 (each once, at first sight)
- Scam filter: 9834 pass, 4097 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3998 | 3993 | -16% | -4% | 3957 | -27% | -15% | 3893 | -32% | -27% | 20% of 3993 | +23083% |
| soltracker | 8942 | 8906 | -19% | -51% | 8779 | -31% | -60% | 8524 | -36% | -64% | 16% of 8913 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13931 | 13886 | -17% | -39% | 13726 | -29% | -56% | 13408 | -34% | -61% | 18% of 13897 | +6726% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4097 | 4078 | -11% | -30% | 4014 | -39% | -60% | 3894 | -41% | -65% | 23% of 4082 | +22786% |
| pass | 9834 | 9808 | -19% | -40% | 9712 | -25% | -55% | 9514 | -32% | -60% | 16% of 9815 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10250 | 10212 | -20% | -51% | 10072 | -32% | -61% | 9796 | -37% | -65% | 17% of 10220 | +103% |
| yes | 3681 | 3674 | -9% | -1% | 3654 | -22% | -6% | 3612 | -27% | -13% | 22% of 3677 | +24988% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9907 | 9867 | -17% | -48% | 9743 | -30% | -59% | 9489 | -35% | -63% | 18% of 9878 | +103% |
| yes | 3998 | 3993 | -16% | -4% | 3957 | -27% | -15% | 3893 | -32% | -27% | 20% of 3993 | +23083% |
