# Coin tracker

Updated 2026-12-02 20:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3033 (each once, at first sight)
- Scam filter: 2120 pass, 913 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 395 | 388 | -4% | -31% | 349 | -43% | -56% | 248 | -43% | -66% | 33% of 392 | +70% |
| jup_trend | 1525 | 1510 | -8% | -0% | 1457 | -10% | -2% | 1236 | -12% | -1% | 8% of 1510 | +62569% |
| soltracker | 1205 | 1181 | -9% | -47% | 1067 | -9% | -58% | 775 | -38% | -62% | 12% of 1181 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3033 | 2988 | -8% | -4% | 2790 | -12% | -15% | 2200 | -23% | -20% | 12% of 2992 | +32732% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 913 | 904 | +2% | -1% | 851 | -18% | -3% | 695 | -16% | -5% | 15% of 904 | +107145% |
| pass | 2120 | 2084 | -13% | -8% | 1939 | -10% | -23% | 1505 | -27% | -32% | 11% of 2088 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1497 | 1466 | -11% | -49% | 1324 | -17% | -60% | 965 | -41% | -64% | 15% of 1467 | +120% |
| yes | 1536 | 1522 | -6% | -0% | 1466 | -9% | -1% | 1235 | -10% | -1% | 10% of 1525 | +62186% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1508 | 1478 | -9% | -45% | 1333 | -15% | -57% | 964 | -38% | -61% | 17% of 1482 | +119% |
| yes | 1525 | 1510 | -8% | -0% | 1457 | -10% | -2% | 1236 | -12% | -1% | 8% of 1510 | +62569% |
