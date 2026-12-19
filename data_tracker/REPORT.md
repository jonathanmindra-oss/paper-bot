# Coin tracker

Updated 2026-12-19 18:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13768 (each once, at first sight)
- Scam filter: 9737 pass, 4031 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3962 | 3957 | -15% | -3% | 3942 | -27% | -15% | 3863 | -32% | -27% | 19% of 3957 | +23171% |
| soltracker | 8812 | 8777 | -19% | -51% | 8681 | -31% | -60% | 8394 | -36% | -64% | 16% of 8784 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13768 | 13724 | -17% | -38% | 13614 | -29% | -56% | 13253 | -35% | -61% | 18% of 13735 | +6781% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4031 | 4014 | -12% | -30% | 3968 | -39% | -60% | 3836 | -41% | -65% | 23% of 4018 | +23048% |
| pass | 9737 | 9710 | -19% | -40% | 9646 | -25% | -55% | 9417 | -32% | -60% | 16% of 9717 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10108 | 10070 | -20% | -51% | 9968 | -32% | -61% | 9663 | -37% | -65% | 17% of 10078 | +103% |
| yes | 3660 | 3654 | -9% | -1% | 3646 | -22% | -6% | 3590 | -26% | -13% | 22% of 3657 | +25043% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9780 | 9741 | -17% | -48% | 9646 | -30% | -59% | 9364 | -36% | -63% | 18% of 9752 | +103% |
| yes | 3962 | 3957 | -15% | -3% | 3942 | -27% | -15% | 3863 | -32% | -27% | 19% of 3957 | +23171% |
