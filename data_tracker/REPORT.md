# Coin tracker

Updated 2026-12-02 20:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3035 (each once, at first sight)
- Scam filter: 2122 pass, 913 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 396 | 388 | -4% | -31% | 349 | -43% | -56% | 249 | -43% | -66% | 33% of 392 | +70% |
| jup_trend | 1526 | 1512 | -7% | -0% | 1458 | -11% | -2% | 1241 | -12% | -1% | 8% of 1512 | +62526% |
| soltracker | 1205 | 1181 | -9% | -47% | 1067 | -9% | -58% | 783 | -37% | -62% | 12% of 1181 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3035 | 2990 | -8% | -4% | 2791 | -13% | -15% | 2214 | -23% | -20% | 12% of 2994 | +32720% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 913 | 905 | +2% | -1% | 851 | -18% | -3% | 698 | -16% | -5% | 15% of 905 | +107145% |
| pass | 2122 | 2085 | -13% | -8% | 1940 | -10% | -23% | 1516 | -26% | -33% | 11% of 2089 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1498 | 1467 | -11% | -49% | 1324 | -17% | -60% | 973 | -39% | -63% | 15% of 1468 | +120% |
| yes | 1537 | 1523 | -6% | -0% | 1467 | -9% | -1% | 1241 | -10% | -1% | 10% of 1526 | +62143% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1509 | 1478 | -9% | -45% | 1333 | -15% | -57% | 973 | -37% | -61% | 17% of 1482 | +119% |
| yes | 1526 | 1512 | -7% | -0% | 1458 | -11% | -2% | 1241 | -12% | -1% | 8% of 1512 | +62526% |
