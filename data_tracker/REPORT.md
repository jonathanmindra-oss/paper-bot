# Coin tracker

Updated 2026-12-02 18:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2990 (each once, at first sight)
- Scam filter: 2086 pass, 904 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 390 | 381 | -3% | -29% | 341 | -42% | -55% | 237 | -47% | -66% | 33% of 385 | +70% |
| jup_trend | 1509 | 1494 | -7% | -0% | 1449 | -10% | -2% | 1218 | -11% | -1% | 8% of 1494 | +62915% |
| soltracker | 1181 | 1151 | -9% | -47% | 1036 | -8% | -58% | 754 | -38% | -62% | 12% of 1151 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2990 | 2937 | -8% | -3% | 2746 | -12% | -14% | 2150 | -23% | -19% | 12% of 2941 | +33255% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 904 | 891 | +2% | -1% | 837 | -18% | -3% | 684 | -17% | -4% | 15% of 891 | +108936% |
| pass | 2086 | 2046 | -12% | -7% | 1909 | -9% | -22% | 1466 | -26% | -31% | 11% of 2050 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1465 | 1431 | -11% | -48% | 1285 | -16% | -60% | 932 | -41% | -63% | 14% of 1432 | +121% |
| yes | 1525 | 1506 | -6% | -0% | 1461 | -8% | -1% | 1218 | -10% | -1% | 10% of 1509 | +62398% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1481 | 1443 | -9% | -44% | 1297 | -14% | -57% | 932 | -39% | -62% | 16% of 1447 | +120% |
| yes | 1509 | 1494 | -7% | -0% | 1449 | -10% | -2% | 1218 | -11% | -1% | 8% of 1494 | +62915% |
