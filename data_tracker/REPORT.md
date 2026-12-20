# Coin tracker

Updated 2026-12-20 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13968 (each once, at first sight)
- Scam filter: 9862 pass, 4106 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4002 | 3998 | -16% | -4% | 3962 | -27% | -15% | 3900 | -32% | -28% | 20% of 3998 | +23054% |
| soltracker | 8975 | 8935 | -19% | -51% | 8807 | -31% | -60% | 8554 | -35% | -64% | 16% of 8942 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13968 | 13920 | -17% | -39% | 13759 | -29% | -56% | 13445 | -34% | -61% | 18% of 13931 | +6710% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4106 | 4093 | -11% | -30% | 4027 | -39% | -60% | 3905 | -41% | -65% | 23% of 4097 | +22712% |
| pass | 9862 | 9827 | -19% | -40% | 9732 | -25% | -55% | 9540 | -31% | -60% | 16% of 9834 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10283 | 10242 | -20% | -51% | 10102 | -32% | -61% | 9828 | -36% | -65% | 17% of 10250 | +103% |
| yes | 3685 | 3678 | -9% | -1% | 3657 | -22% | -6% | 3617 | -27% | -13% | 22% of 3681 | +24967% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9940 | 9896 | -17% | -48% | 9771 | -30% | -59% | 9519 | -35% | -63% | 18% of 9907 | +103% |
| yes | 4002 | 3998 | -16% | -4% | 3962 | -27% | -15% | 3900 | -32% | -28% | 20% of 3998 | +23054% |
