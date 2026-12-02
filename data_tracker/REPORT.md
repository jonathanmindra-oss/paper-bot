# Coin tracker

Updated 2026-12-02 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2988 (each once, at first sight)
- Scam filter: 2085 pass, 903 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 390 | 380 | -4% | -30% | 340 | -42% | -56% | 237 | -47% | -66% | 33% of 384 | +71% |
| jup_trend | 1507 | 1492 | -7% | -0% | 1447 | -10% | -2% | 1218 | -11% | -1% | 8% of 1492 | +63002% |
| soltracker | 1181 | 1151 | -9% | -47% | 1036 | -8% | -58% | 754 | -38% | -62% | 12% of 1151 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2988 | 2934 | -8% | -3% | 2743 | -12% | -14% | 2150 | -23% | -19% | 12% of 2938 | +33292% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 903 | 889 | +2% | -1% | 837 | -18% | -3% | 684 | -17% | -4% | 15% of 889 | +108936% |
| pass | 2085 | 2045 | -13% | -7% | 1906 | -9% | -22% | 1466 | -26% | -31% | 11% of 2049 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1464 | 1430 | -11% | -48% | 1284 | -16% | -60% | 932 | -41% | -63% | 14% of 1431 | +121% |
| yes | 1524 | 1504 | -6% | -0% | 1459 | -8% | -1% | 1218 | -10% | -1% | 10% of 1507 | +62484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1481 | 1442 | -9% | -44% | 1296 | -14% | -57% | 932 | -39% | -62% | 16% of 1446 | +120% |
| yes | 1507 | 1492 | -7% | -0% | 1447 | -10% | -2% | 1218 | -11% | -1% | 8% of 1492 | +63002% |
