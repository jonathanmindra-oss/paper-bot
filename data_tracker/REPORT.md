# Coin tracker

Updated 2026-12-01 11:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1878 (each once, at first sight)
- Scam filter: 1261 pass, 617 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 193 | 186 | -25% | -32% | 150 | -46% | -58% | 64 | -51% | -67% | 29% of 188 | +55% |
| jup_trend | 1093 | 1087 | -4% | -0% | 1027 | -8% | -1% | 595 | -4% | +0% | 4% of 1087 | +88746% |
| soltracker | 633 | 627 | -20% | -44% | 561 | -34% | -59% | 207 | -29% | -62% | 12% of 627 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1878 | 1859 | -11% | -1% | 1701 | -19% | -6% | 855 | -13% | -4% | 9% of 1861 | +53608% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 617 | 612 | -4% | -0% | 564 | -14% | -1% | 310 | -10% | -1% | 11% of 612 | +161614% |
| pass | 1261 | 1247 | -15% | -3% | 1137 | -22% | -10% | 545 | -15% | -8% | 8% of 1249 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 779 | 766 | -23% | -47% | 674 | -38% | -60% | 246 | -33% | -63% | 14% of 767 | +66% |
| yes | 1099 | 1093 | -2% | -0% | 1027 | -7% | -1% | 609 | -5% | +0% | 6% of 1094 | +88746% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 785 | 772 | -21% | -43% | 674 | -36% | -59% | 260 | -34% | -63% | 16% of 774 | +65% |
| yes | 1093 | 1087 | -4% | -0% | 1027 | -8% | -1% | 595 | -4% | +0% | 4% of 1087 | +88746% |
