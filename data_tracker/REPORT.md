# Coin tracker

Updated 2026-12-02 19:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2992 (each once, at first sight)
- Scam filter: 2088 pass, 904 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 392 | 384 | -3% | -30% | 343 | -42% | -55% | 240 | -47% | -66% | 33% of 388 | +71% |
| jup_trend | 1510 | 1496 | -7% | -0% | 1452 | -10% | -2% | 1224 | -12% | -1% | 8% of 1496 | +62785% |
| soltracker | 1181 | 1151 | -9% | -47% | 1052 | -9% | -58% | 764 | -38% | -62% | 12% of 1151 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2992 | 2942 | -8% | -3% | 2766 | -12% | -14% | 2169 | -24% | -19% | 12% of 2946 | +33016% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 904 | 893 | +2% | -1% | 845 | -18% | -3% | 690 | -17% | -5% | 15% of 893 | +107905% |
| pass | 2088 | 2049 | -13% | -7% | 1921 | -10% | -22% | 1479 | -26% | -32% | 11% of 2053 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1467 | 1432 | -11% | -48% | 1303 | -16% | -60% | 948 | -41% | -64% | 14% of 1433 | +120% |
| yes | 1525 | 1510 | -6% | -0% | 1463 | -8% | -1% | 1221 | -10% | -1% | 10% of 1513 | +62313% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1482 | 1446 | -9% | -44% | 1314 | -14% | -57% | 945 | -39% | -62% | 16% of 1450 | +120% |
| yes | 1510 | 1496 | -7% | -0% | 1452 | -10% | -2% | 1224 | -12% | -1% | 8% of 1496 | +62785% |
