# Coin tracker

Updated 2026-12-04 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4454 (each once, at first sight)
- Scam filter: 3193 pass, 1261 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 707 | 700 | -4% | -10% | 656 | -35% | -45% | 519 | -50% | -70% | 35% of 704 | +77% |
| jup_trend | 1921 | 1916 | -10% | -1% | 1892 | -13% | -3% | 1721 | -16% | -4% | 9% of 1916 | +48196% |
| soltracker | 1946 | 1924 | -11% | -51% | 1848 | -19% | -60% | 1452 | -37% | -63% | 13% of 1925 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4454 | 4420 | -10% | -7% | 4276 | -18% | -31% | 3581 | -28% | -43% | 14% of 4425 | +21392% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1261 | 1253 | -3% | -1% | 1225 | -25% | -9% | 1066 | -27% | -17% | 16% of 1253 | +74461% |
| pass | 3193 | 3167 | -12% | -11% | 3051 | -14% | -37% | 2515 | -28% | -48% | 14% of 3172 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2444 | 2418 | -12% | -49% | 2316 | -23% | -60% | 1828 | -40% | -65% | 15% of 2420 | +121% |
| yes | 2010 | 2002 | -7% | -0% | 1960 | -11% | -2% | 1753 | -15% | -4% | 13% of 2005 | +46525% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2519 | 2490 | -10% | -44% | 2370 | -21% | -57% | 1860 | -39% | -63% | 18% of 2495 | +119% |
| yes | 1921 | 1916 | -10% | -1% | 1892 | -13% | -3% | 1721 | -16% | -4% | 9% of 1916 | +48196% |
