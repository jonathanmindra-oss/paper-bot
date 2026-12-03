# Coin tracker

Updated 2026-12-03 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3947 (each once, at first sight)
- Scam filter: 2792 pass, 1155 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 606 | 596 | -5% | -21% | 553 | -39% | -56% | 388 | -50% | -70% | 33% of 600 | +88% |
| jup_trend | 1805 | 1791 | -9% | -0% | 1745 | -11% | -2% | 1512 | -14% | -3% | 9% of 1791 | +52252% |
| soltracker | 1650 | 1628 | -11% | -51% | 1514 | -18% | -59% | 1181 | -33% | -63% | 12% of 1628 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3947 | 3901 | -9% | -6% | 3698 | -17% | -26% | 2990 | -24% | -36% | 13% of 3905 | +24719% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1155 | 1147 | -2% | -1% | 1098 | -24% | -8% | 905 | -23% | -12% | 16% of 1147 | +83067% |
| pass | 2792 | 2754 | -13% | -11% | 2600 | -14% | -34% | 2085 | -25% | -44% | 12% of 2758 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2080 | 2051 | -12% | -50% | 1914 | -23% | -60% | 1467 | -37% | -64% | 15% of 2052 | +120% |
| yes | 1867 | 1850 | -6% | -0% | 1784 | -10% | -2% | 1523 | -12% | -2% | 12% of 1853 | +51111% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2128 | 2096 | -10% | -46% | 1953 | -22% | -58% | 1478 | -35% | -63% | 17% of 2100 | +119% |
| yes | 1805 | 1791 | -9% | -0% | 1745 | -11% | -2% | 1512 | -14% | -3% | 9% of 1791 | +52252% |
