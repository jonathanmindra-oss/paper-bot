# Coin tracker

Updated 2026-12-04 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4376 (each once, at first sight)
- Scam filter: 3135 pass, 1241 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 686 | 675 | -5% | -13% | 642 | -36% | -47% | 493 | -51% | -71% | 35% of 679 | +79% |
| jup_trend | 1909 | 1907 | -9% | -1% | 1862 | -13% | -2% | 1691 | -16% | -4% | 9% of 1907 | +48972% |
| soltracker | 1901 | 1878 | -11% | -51% | 1786 | -18% | -60% | 1412 | -37% | -63% | 13% of 1879 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4376 | 4340 | -10% | -7% | 4173 | -17% | -31% | 3486 | -28% | -43% | 14% of 4345 | +21918% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1241 | 1236 | -3% | -1% | 1205 | -25% | -9% | 1035 | -26% | -16% | 16% of 1236 | +75696% |
| pass | 3135 | 3104 | -12% | -12% | 2968 | -14% | -38% | 2451 | -28% | -48% | 14% of 3109 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2387 | 2357 | -12% | -50% | 2243 | -23% | -60% | 1773 | -40% | -65% | 15% of 2359 | +122% |
| yes | 1989 | 1983 | -7% | -0% | 1930 | -11% | -2% | 1713 | -15% | -4% | 13% of 1986 | +47248% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2453 | 2419 | -10% | -44% | 2297 | -21% | -57% | 1795 | -39% | -63% | 18% of 2424 | +120% |
| yes | 1909 | 1907 | -9% | -1% | 1862 | -13% | -2% | 1691 | -16% | -4% | 9% of 1907 | +48972% |
