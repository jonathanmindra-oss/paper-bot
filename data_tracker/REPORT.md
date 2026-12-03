# Coin tracker

Updated 2026-12-03 19:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3934 (each once, at first sight)
- Scam filter: 2783 pass, 1151 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 605 | 591 | -5% | -21% | 548 | -39% | -56% | 388 | -50% | -70% | 33% of 595 | +89% |
| jup_trend | 1800 | 1783 | -9% | -0% | 1744 | -11% | -2% | 1510 | -14% | -3% | 9% of 1783 | +52282% |
| soltracker | 1643 | 1613 | -11% | -51% | 1508 | -18% | -59% | 1181 | -33% | -63% | 12% of 1613 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3934 | 3873 | -9% | -6% | 3686 | -16% | -26% | 2988 | -24% | -36% | 13% of 3877 | +24800% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1151 | 1138 | -1% | -1% | 1094 | -24% | -8% | 904 | -23% | -12% | 16% of 1138 | +83371% |
| pass | 2783 | 2735 | -13% | -11% | 2592 | -13% | -34% | 2084 | -25% | -44% | 12% of 2739 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2071 | 2033 | -12% | -51% | 1906 | -23% | -60% | 1466 | -37% | -64% | 15% of 2034 | +121% |
| yes | 1863 | 1840 | -6% | -0% | 1780 | -10% | -2% | 1522 | -12% | -2% | 12% of 1843 | +51226% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2120 | 2076 | -10% | -46% | 1942 | -21% | -58% | 1478 | -35% | -63% | 17% of 2080 | +120% |
| yes | 1800 | 1783 | -9% | -0% | 1744 | -11% | -2% | 1510 | -14% | -3% | 9% of 1783 | +52282% |
