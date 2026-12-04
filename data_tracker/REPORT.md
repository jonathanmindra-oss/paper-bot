# Coin tracker

Updated 2026-12-04 10:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4456 (each once, at first sight)
- Scam filter: 3195 pass, 1261 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 709 | 701 | -5% | -10% | 659 | -35% | -44% | 520 | -50% | -70% | 34% of 705 | +77% |
| jup_trend | 1921 | 1917 | -10% | -1% | 1892 | -13% | -3% | 1722 | -16% | -4% | 9% of 1917 | +48196% |
| soltracker | 1946 | 1924 | -11% | -51% | 1848 | -19% | -60% | 1459 | -37% | -63% | 13% of 1925 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4456 | 4422 | -10% | -7% | 4279 | -18% | -31% | 3590 | -28% | -43% | 14% of 4427 | +21377% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1261 | 1253 | -3% | -1% | 1226 | -25% | -9% | 1068 | -27% | -18% | 16% of 1253 | +74400% |
| pass | 3195 | 3169 | -12% | -11% | 3053 | -14% | -37% | 2522 | -28% | -49% | 14% of 3174 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2446 | 2418 | -12% | -49% | 2318 | -23% | -60% | 1836 | -40% | -65% | 15% of 2420 | +121% |
| yes | 2010 | 2004 | -7% | -0% | 1961 | -11% | -2% | 1754 | -15% | -4% | 13% of 2007 | +46502% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2521 | 2491 | -10% | -44% | 2373 | -21% | -57% | 1868 | -39% | -63% | 18% of 2496 | +119% |
| yes | 1921 | 1917 | -10% | -1% | 1892 | -13% | -3% | 1722 | -16% | -4% | 9% of 1917 | +48196% |
