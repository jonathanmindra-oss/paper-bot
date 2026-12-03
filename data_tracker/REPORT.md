# Coin tracker

Updated 2026-12-03 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3905 (each once, at first sight)
- Scam filter: 2758 pass, 1147 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 600 | 588 | -5% | -23% | 539 | -39% | -56% | 384 | -50% | -70% | 33% of 592 | +90% |
| jup_trend | 1791 | 1771 | -8% | -0% | 1739 | -11% | -2% | 1498 | -14% | -3% | 9% of 1771 | +52432% |
| soltracker | 1628 | 1601 | -10% | -51% | 1492 | -18% | -59% | 1166 | -32% | -63% | 12% of 1601 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3905 | 3846 | -9% | -6% | 3657 | -16% | -25% | 2958 | -24% | -36% | 13% of 3850 | +24996% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1147 | 1129 | -1% | -1% | 1085 | -23% | -7% | 896 | -23% | -11% | 16% of 1129 | +84062% |
| pass | 2758 | 2717 | -12% | -11% | 2572 | -13% | -34% | 2062 | -25% | -44% | 12% of 2721 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2052 | 2018 | -12% | -50% | 1882 | -23% | -60% | 1446 | -36% | -64% | 15% of 2019 | +122% |
| yes | 1853 | 1828 | -6% | -0% | 1775 | -10% | -2% | 1512 | -12% | -2% | 12% of 1831 | +51370% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2100 | 2061 | -10% | -46% | 1918 | -21% | -58% | 1460 | -35% | -63% | 17% of 2065 | +121% |
| yes | 1791 | 1771 | -8% | -0% | 1739 | -11% | -2% | 1498 | -14% | -3% | 9% of 1771 | +52432% |
