# Coin tracker

Updated 2026-12-02 00:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2366 (each once, at first sight)
- Scam filter: 1636 pass, 730 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 276 | 271 | -20% | -25% | 231 | -42% | -51% | 130 | -49% | -68% | 28% of 273 | +59% |
| jup_trend | 1322 | 1287 | -7% | -0% | 1203 | -11% | -1% | 931 | -7% | -0% | 6% of 1287 | +75765% |
| soltracker | 833 | 828 | -20% | -46% | 750 | -34% | -59% | 477 | -38% | -61% | 11% of 828 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2366 | 2321 | -13% | -2% | 2125 | -21% | -8% | 1503 | -20% | -9% | 10% of 2323 | +42922% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 730 | 721 | -5% | -0% | 678 | -15% | -2% | 505 | -14% | -2% | 12% of 721 | +134449% |
| pass | 1636 | 1600 | -16% | -6% | 1447 | -24% | -14% | 998 | -22% | -19% | 9% of 1602 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1043 | 1033 | -22% | -48% | 922 | -37% | -60% | 567 | -41% | -63% | 13% of 1034 | +71% |
| yes | 1323 | 1288 | -5% | -0% | 1203 | -9% | -1% | 936 | -6% | -0% | 7% of 1289 | +75764% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1044 | 1034 | -19% | -43% | 922 | -35% | -58% | 572 | -39% | -61% | 15% of 1036 | +70% |
| yes | 1322 | 1287 | -7% | -0% | 1203 | -11% | -1% | 931 | -7% | -0% | 6% of 1287 | +75765% |
