# Coin tracker

Updated 2026-12-20 01:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13984 (each once, at first sight)
- Scam filter: 9875 pass, 4109 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4006 | 4000 | -16% | -4% | 3966 | -27% | -16% | 3902 | -32% | -28% | 20% of 4000 | +23031% |
| soltracker | 8988 | 8968 | -18% | -51% | 8817 | -30% | -60% | 8564 | -35% | -64% | 16% of 8975 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13984 | 13955 | -17% | -39% | 13773 | -29% | -56% | 13457 | -34% | -61% | 18% of 13966 | +6704% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4109 | 4102 | -11% | -30% | 4033 | -37% | -60% | 3911 | -41% | -65% | 23% of 4106 | +22681% |
| pass | 9875 | 9853 | -19% | -40% | 9740 | -25% | -55% | 9546 | -31% | -60% | 16% of 9860 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10298 | 10275 | -20% | -51% | 10113 | -31% | -61% | 9840 | -36% | -65% | 17% of 10283 | +104% |
| yes | 3686 | 3680 | -10% | -1% | 3660 | -22% | -6% | 3617 | -27% | -13% | 22% of 3683 | +24947% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9952 | 9929 | -17% | -48% | 9781 | -29% | -59% | 9529 | -35% | -63% | 18% of 9940 | +104% |
| yes | 4006 | 4000 | -16% | -4% | 3966 | -27% | -16% | 3902 | -32% | -28% | 20% of 4000 | +23031% |
