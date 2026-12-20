# Coin tracker

Updated 2026-12-20 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14477 (each once, at first sight)
- Scam filter: 10195 pass, 4282 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4082 | 4076 | -16% | -4% | 4053 | -28% | -17% | 3989 | -32% | -29% | 20% of 4076 | +22538% |
| soltracker | 9408 | 9370 | -18% | -51% | 9236 | -30% | -60% | 8894 | -34% | -64% | 15% of 9377 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14477 | 14429 | -17% | -39% | 14275 | -29% | -56% | 13871 | -33% | -61% | 18% of 14440 | +6472% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4282 | 4264 | -12% | -31% | 4210 | -37% | -60% | 4072 | -38% | -65% | 23% of 4268 | +21733% |
| pass | 10195 | 10165 | -19% | -41% | 10065 | -26% | -55% | 9799 | -31% | -60% | 16% of 10172 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10741 | 10701 | -20% | -51% | 10556 | -32% | -61% | 10199 | -35% | -65% | 17% of 10709 | +104% |
| yes | 3736 | 3728 | -10% | -1% | 3719 | -22% | -6% | 3672 | -26% | -14% | 22% of 3731 | +24552% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10369 | 10327 | -17% | -48% | 10196 | -30% | -59% | 9856 | -34% | -63% | 18% of 10338 | +104% |
| yes | 4082 | 4076 | -16% | -4% | 4053 | -28% | -17% | 3989 | -32% | -29% | 20% of 4076 | +22538% |
