# Coin tracker

Updated 2026-12-01 23:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2331 (each once, at first sight)
- Scam filter: 1609 pass, 722 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 274 | 269 | -19% | -25% | 225 | -45% | -51% | 129 | -50% | -68% | 28% of 271 | +55% |
| jup_trend | 1294 | 1268 | -7% | -0% | 1187 | -10% | -1% | 919 | -7% | -0% | 6% of 1268 | +76787% |
| soltracker | 828 | 815 | -20% | -46% | 729 | -37% | -59% | 454 | -38% | -61% | 11% of 815 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2331 | 2288 | -12% | -2% | 2084 | -22% | -8% | 1467 | -19% | -9% | 10% of 2290 | +43764% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 722 | 717 | -5% | -0% | 667 | -16% | -2% | 496 | -14% | -1% | 12% of 717 | +136665% |
| pass | 1609 | 1571 | -16% | -6% | 1417 | -25% | -14% | 971 | -22% | -17% | 9% of 1573 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1035 | 1015 | -22% | -47% | 895 | -39% | -60% | 543 | -41% | -63% | 13% of 1016 | +68% |
| yes | 1296 | 1273 | -5% | -0% | 1189 | -9% | -1% | 924 | -6% | -0% | 7% of 1274 | +76656% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1037 | 1020 | -19% | -43% | 897 | -37% | -58% | 548 | -40% | -61% | 15% of 1022 | +66% |
| yes | 1294 | 1268 | -7% | -0% | 1187 | -10% | -1% | 919 | -7% | -0% | 6% of 1268 | +76787% |
