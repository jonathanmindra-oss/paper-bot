# Coin tracker

Updated 2026-12-04 14:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4559 (each once, at first sight)
- Scam filter: 3273 pass, 1286 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 744 | 726 | -5% | -10% | 693 | -33% | -38% | 570 | -49% | -68% | 34% of 730 | +74% |
| jup_trend | 1934 | 1932 | -10% | -1% | 1915 | -14% | -3% | 1746 | -16% | -4% | 9% of 1932 | +47618% |
| soltracker | 2003 | 1992 | -11% | -50% | 1910 | -20% | -60% | 1528 | -38% | -63% | 13% of 1993 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4559 | 4529 | -10% | -7% | 4398 | -18% | -31% | 3730 | -29% | -45% | 14% of 4534 | +20800% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1286 | 1280 | -3% | -1% | 1250 | -25% | -10% | 1109 | -28% | -20% | 16% of 1280 | +72975% |
| pass | 3273 | 3249 | -13% | -12% | 3148 | -15% | -38% | 2621 | -29% | -49% | 14% of 3254 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2523 | 2501 | -12% | -48% | 2403 | -23% | -60% | 1936 | -41% | -65% | 15% of 2503 | +120% |
| yes | 2036 | 2028 | -7% | -0% | 1995 | -12% | -2% | 1794 | -15% | -4% | 14% of 2031 | +45709% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2611 | 2583 | -10% | -42% | 2469 | -21% | -57% | 1984 | -39% | -63% | 18% of 2588 | +117% |
| yes | 1934 | 1932 | -10% | -1% | 1915 | -14% | -3% | 1746 | -16% | -4% | 9% of 1932 | +47618% |
