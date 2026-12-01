# Coin tracker

Updated 2026-12-01 15:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2023 (each once, at first sight)
- Scam filter: 1372 pass, 651 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 217 | 208 | -26% | -29% | 176 | -47% | -58% | 88 | -52% | -68% | 29% of 210 | +56% |
| jup_trend | 1164 | 1152 | -5% | -0% | 1078 | -8% | -1% | 747 | -3% | +0% | 5% of 1152 | +84549% |
| soltracker | 695 | 672 | -22% | -47% | 602 | -34% | -59% | 279 | -34% | -61% | 12% of 672 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2023 | 1981 | -12% | -2% | 1819 | -20% | -6% | 1101 | -14% | -5% | 9% of 1983 | +50136% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 651 | 640 | -5% | -0% | 603 | -15% | -1% | 391 | -11% | -1% | 12% of 640 | +151168% |
| pass | 1372 | 1341 | -16% | -4% | 1216 | -22% | -11% | 710 | -16% | -8% | 8% of 1343 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 854 | 827 | -25% | -49% | 735 | -38% | -61% | 334 | -37% | -62% | 14% of 828 | +73% |
| yes | 1169 | 1154 | -3% | -0% | 1084 | -7% | -1% | 767 | -4% | +0% | 6% of 1155 | +84080% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 859 | 829 | -22% | -44% | 741 | -36% | -59% | 354 | -37% | -62% | 16% of 831 | +71% |
| yes | 1164 | 1152 | -5% | -0% | 1078 | -8% | -1% | 747 | -3% | +0% | 5% of 1152 | +84549% |
