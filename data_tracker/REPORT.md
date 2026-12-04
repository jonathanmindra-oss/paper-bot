# Coin tracker

Updated 2026-12-04 07:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4365 (each once, at first sight)
- Scam filter: 3125 pass, 1240 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 684 | 674 | -5% | -13% | 639 | -36% | -47% | 491 | -52% | -71% | 35% of 678 | +79% |
| jup_trend | 1909 | 1906 | -9% | -1% | 1860 | -13% | -2% | 1689 | -16% | -4% | 9% of 1906 | +49025% |
| soltracker | 1892 | 1873 | -11% | -51% | 1786 | -18% | -60% | 1412 | -37% | -63% | 13% of 1874 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4365 | 4333 | -10% | -7% | 4168 | -17% | -31% | 3482 | -28% | -43% | 14% of 4338 | +21944% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1240 | 1234 | -3% | -1% | 1205 | -25% | -9% | 1034 | -26% | -16% | 16% of 1234 | +75696% |
| pass | 3125 | 3099 | -12% | -12% | 2963 | -14% | -38% | 2448 | -28% | -48% | 14% of 3104 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2377 | 2352 | -12% | -50% | 2241 | -23% | -60% | 1772 | -40% | -65% | 15% of 2354 | +122% |
| yes | 1988 | 1981 | -7% | -0% | 1927 | -11% | -2% | 1710 | -15% | -4% | 13% of 1984 | +47322% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2442 | 2413 | -10% | -44% | 2294 | -21% | -57% | 1793 | -39% | -63% | 18% of 2418 | +120% |
| yes | 1909 | 1906 | -9% | -1% | 1860 | -13% | -2% | 1689 | -16% | -4% | 9% of 1906 | +49025% |
