# Coin tracker

Updated 2026-12-02 20:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3036 (each once, at first sight)
- Scam filter: 2123 pass, 913 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 396 | 388 | -4% | -31% | 349 | -43% | -56% | 251 | -43% | -66% | 33% of 392 | +70% |
| jup_trend | 1527 | 1513 | -8% | -0% | 1459 | -11% | -2% | 1242 | -12% | -1% | 8% of 1513 | +62484% |
| soltracker | 1205 | 1192 | -9% | -48% | 1067 | -9% | -58% | 783 | -37% | -62% | 12% of 1192 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3036 | 3001 | -8% | -4% | 2792 | -13% | -15% | 2216 | -23% | -20% | 12% of 3005 | +32709% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 913 | 908 | +2% | -1% | 851 | -18% | -3% | 698 | -16% | -5% | 15% of 908 | +107145% |
| pass | 2123 | 2093 | -13% | -8% | 1941 | -10% | -23% | 1518 | -26% | -33% | 11% of 2097 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1499 | 1478 | -11% | -49% | 1324 | -17% | -60% | 974 | -39% | -63% | 14% of 1479 | +120% |
| yes | 1537 | 1523 | -6% | -0% | 1468 | -9% | -1% | 1242 | -10% | -1% | 10% of 1526 | +62101% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1509 | 1488 | -9% | -45% | 1333 | -15% | -57% | 974 | -37% | -61% | 16% of 1492 | +119% |
| yes | 1527 | 1513 | -8% | -0% | 1459 | -11% | -2% | 1242 | -12% | -1% | 8% of 1513 | +62484% |
