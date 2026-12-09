# Coin tracker

Updated 2026-12-09 20:22 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7894 (each once, at first sight)
- Scam filter: 5785 pass, 2109 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2753 | 2744 | -13% | -1% | 2712 | -20% | -5% | 2629 | -23% | -10% | 14% of 2744 | +33643% |
| soltracker | 4083 | 4066 | -16% | -49% | 3956 | -29% | -60% | 3629 | -40% | -63% | 15% of 4069 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7894 | 7864 | -14% | -19% | 7724 | -25% | -47% | 7318 | -33% | -54% | 18% of 7871 | +11873% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2109 | 2102 | -6% | -4% | 2065 | -32% | -37% | 1955 | -33% | -51% | 22% of 2103 | +44190% |
| pass | 5785 | 5762 | -17% | -26% | 5659 | -23% | -48% | 5363 | -33% | -55% | 16% of 5768 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5075 | 5054 | -17% | -47% | 4937 | -30% | -59% | 4588 | -40% | -63% | 17% of 5058 | +100% |
| yes | 2819 | 2810 | -8% | -0% | 2787 | -17% | -3% | 2730 | -21% | -8% | 19% of 2813 | +32736% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 26 | +33% |
| no | 5115 | 5094 | -14% | -40% | 4998 | -28% | -56% | 4675 | -38% | -61% | 20% of 5101 | +98% |
| yes | 2753 | 2744 | -13% | -1% | 2712 | -20% | -5% | 2629 | -23% | -10% | 14% of 2744 | +33643% |
