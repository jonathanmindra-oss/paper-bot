# Coin tracker

Updated 2026-12-02 18:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2969 (each once, at first sight)
- Scam filter: 2072 pass, 897 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 389 | 380 | -4% | -30% | 338 | -42% | -55% | 236 | -47% | -66% | 33% of 384 | +71% |
| jup_trend | 1504 | 1490 | -7% | -0% | 1446 | -10% | -2% | 1216 | -11% | -1% | 8% of 1490 | +63045% |
| soltracker | 1166 | 1140 | -10% | -47% | 1036 | -8% | -58% | 754 | -38% | -62% | 12% of 1140 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2969 | 2921 | -8% | -3% | 2740 | -12% | -13% | 2147 | -23% | -19% | 12% of 2925 | +33328% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 897 | 888 | +2% | -1% | 836 | -17% | -3% | 684 | -17% | -4% | 15% of 888 | +109066% |
| pass | 2072 | 2033 | -13% | -7% | 1904 | -9% | -21% | 1463 | -26% | -31% | 11% of 2037 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1447 | 1418 | -12% | -48% | 1283 | -16% | -60% | 930 | -41% | -63% | 14% of 1419 | +121% |
| yes | 1522 | 1503 | -6% | -0% | 1457 | -8% | -1% | 1217 | -9% | -1% | 10% of 1506 | +62569% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1465 | 1431 | -10% | -44% | 1294 | -14% | -57% | 931 | -39% | -62% | 16% of 1435 | +120% |
| yes | 1504 | 1490 | -7% | -0% | 1446 | -10% | -2% | 1216 | -11% | -1% | 8% of 1490 | +63045% |
