# Coin tracker

Updated 2026-12-20 00:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13983 (each once, at first sight)
- Scam filter: 9874 pass, 4109 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4005 | 3998 | -16% | -4% | 3964 | -27% | -15% | 3901 | -32% | -27% | 20% of 3998 | +23043% |
| soltracker | 8988 | 8955 | -18% | -51% | 8817 | -30% | -60% | 8564 | -35% | -64% | 16% of 8962 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13983 | 13940 | -17% | -39% | 13771 | -29% | -56% | 13456 | -34% | -61% | 18% of 13951 | +6705% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4109 | 4101 | -11% | -30% | 4033 | -37% | -60% | 3911 | -41% | -65% | 23% of 4105 | +22681% |
| pass | 9874 | 9839 | -19% | -40% | 9738 | -25% | -55% | 9545 | -31% | -60% | 16% of 9846 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10298 | 10262 | -20% | -51% | 10112 | -31% | -61% | 9839 | -36% | -65% | 17% of 10270 | +104% |
| yes | 3685 | 3678 | -9% | -1% | 3659 | -22% | -6% | 3617 | -27% | -13% | 22% of 3681 | +24954% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9952 | 9916 | -17% | -48% | 9781 | -29% | -59% | 9529 | -35% | -63% | 18% of 9927 | +104% |
| yes | 4005 | 3998 | -16% | -4% | 3964 | -27% | -15% | 3901 | -32% | -27% | 20% of 3998 | +23043% |
