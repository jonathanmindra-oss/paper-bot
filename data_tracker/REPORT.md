# Coin tracker

Updated 2026-12-04 06:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4363 (each once, at first sight)
- Scam filter: 3124 pass, 1239 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 683 | 674 | -5% | -13% | 637 | -36% | -47% | 488 | -51% | -70% | 35% of 678 | +79% |
| jup_trend | 1908 | 1904 | -9% | -0% | 1858 | -13% | -2% | 1683 | -16% | -4% | 9% of 1904 | +49078% |
| soltracker | 1892 | 1873 | -11% | -51% | 1786 | -18% | -60% | 1406 | -37% | -63% | 13% of 1874 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4363 | 4331 | -10% | -7% | 4164 | -17% | -31% | 3468 | -28% | -43% | 14% of 4336 | +21965% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1239 | 1234 | -3% | -1% | 1204 | -25% | -9% | 1026 | -26% | -16% | 16% of 1234 | +75759% |
| pass | 3124 | 3097 | -12% | -12% | 2960 | -14% | -38% | 2442 | -28% | -48% | 14% of 3102 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2376 | 2350 | -12% | -50% | 2240 | -23% | -60% | 1765 | -40% | -65% | 15% of 2352 | +122% |
| yes | 1987 | 1981 | -7% | -0% | 1924 | -11% | -2% | 1703 | -15% | -4% | 13% of 1984 | +47395% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2441 | 2413 | -10% | -44% | 2292 | -21% | -57% | 1785 | -39% | -63% | 18% of 2418 | +120% |
| yes | 1908 | 1904 | -9% | -0% | 1858 | -13% | -2% | 1683 | -16% | -4% | 9% of 1904 | +49078% |
