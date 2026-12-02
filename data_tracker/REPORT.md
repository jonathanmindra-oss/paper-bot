# Coin tracker

Updated 2026-12-02 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2842 (each once, at first sight)
- Scam filter: 1973 pass, 869 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 364 | 349 | -16% | -28% | 318 | -42% | -56% | 213 | -52% | -68% | 32% of 352 | +62% |
| jup_trend | 1470 | 1458 | -7% | -0% | 1425 | -10% | -2% | 1163 | -10% | -1% | 7% of 1458 | +63974% |
| soltracker | 1095 | 1067 | -14% | -47% | 972 | -5% | -58% | 695 | -39% | -62% | 12% of 1067 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2842 | 2791 | -10% | -3% | 2640 | -11% | -12% | 2018 | -23% | -17% | 11% of 2794 | +34587% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 869 | 851 | -4% | -0% | 802 | -16% | -3% | 651 | -18% | -4% | 14% of 851 | +113687% |
| pass | 1973 | 1940 | -12% | -6% | 1838 | -8% | -20% | 1367 | -25% | -28% | 10% of 1943 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1360 | 1324 | -15% | -48% | 1207 | -14% | -60% | 852 | -42% | -64% | 14% of 1325 | +121% |
| yes | 1482 | 1467 | -5% | -0% | 1433 | -8% | -1% | 1166 | -8% | -1% | 9% of 1469 | +63617% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1372 | 1333 | -13% | -44% | 1215 | -12% | -57% | 855 | -40% | -62% | 16% of 1336 | +121% |
| yes | 1470 | 1458 | -7% | -0% | 1425 | -10% | -2% | 1163 | -10% | -1% | 7% of 1458 | +63974% |
