# Coin tracker

Updated 2026-12-20 01:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14007 (each once, at first sight)
- Scam filter: 9890 pass, 4117 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4009 | 4005 | -16% | -4% | 3971 | -27% | -16% | 3908 | -32% | -28% | 20% of 4005 | +23002% |
| soltracker | 9008 | 8981 | -18% | -51% | 8844 | -30% | -60% | 8581 | -35% | -64% | 16% of 8988 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14007 | 13972 | -17% | -39% | 13804 | -29% | -56% | 13480 | -34% | -61% | 18% of 13983 | +6690% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4117 | 4105 | -11% | -30% | 4044 | -37% | -60% | 3919 | -41% | -65% | 23% of 4109 | +22620% |
| pass | 9890 | 9867 | -19% | -40% | 9760 | -25% | -55% | 9561 | -31% | -60% | 16% of 9874 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10319 | 10290 | -20% | -51% | 10141 | -31% | -61% | 9857 | -36% | -65% | 17% of 10298 | +104% |
| yes | 3688 | 3682 | -10% | -1% | 3663 | -22% | -6% | 3623 | -27% | -13% | 22% of 3685 | +24927% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9972 | 9941 | -17% | -48% | 9807 | -29% | -59% | 9546 | -35% | -63% | 18% of 9952 | +104% |
| yes | 4009 | 4005 | -16% | -4% | 3971 | -27% | -16% | 3908 | -32% | -28% | 20% of 4005 | +23002% |
