# Coin tracker

Updated 2026-12-03 19:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3937 (each once, at first sight)
- Scam filter: 2785 pass, 1152 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 605 | 592 | -5% | -22% | 550 | -39% | -56% | 388 | -50% | -70% | 33% of 596 | +89% |
| jup_trend | 1803 | 1785 | -9% | -0% | 1744 | -11% | -2% | 1510 | -14% | -3% | 9% of 1785 | +52282% |
| soltracker | 1643 | 1613 | -11% | -51% | 1508 | -18% | -59% | 1181 | -33% | -63% | 12% of 1613 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3937 | 3876 | -9% | -6% | 3688 | -16% | -26% | 2988 | -24% | -36% | 13% of 3880 | +24786% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1152 | 1139 | -1% | -1% | 1094 | -24% | -8% | 904 | -23% | -12% | 16% of 1139 | +83371% |
| pass | 2785 | 2737 | -13% | -11% | 2594 | -13% | -34% | 2084 | -25% | -44% | 12% of 2741 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2073 | 2034 | -12% | -50% | 1906 | -23% | -60% | 1466 | -37% | -64% | 15% of 2035 | +121% |
| yes | 1864 | 1842 | -6% | -0% | 1782 | -10% | -2% | 1522 | -12% | -2% | 12% of 1845 | +51168% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2120 | 2077 | -10% | -46% | 1944 | -21% | -58% | 1478 | -35% | -63% | 17% of 2081 | +120% |
| yes | 1803 | 1785 | -9% | -0% | 1744 | -11% | -2% | 1510 | -14% | -3% | 9% of 1785 | +52282% |
