# Coin tracker

Updated 2026-12-04 14:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4579 (each once, at first sight)
- Scam filter: 3287 pass, 1292 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 752 | 735 | -5% | -10% | 698 | -33% | -38% | 572 | -49% | -68% | 34% of 739 | +73% |
| jup_trend | 1939 | 1933 | -10% | -1% | 1916 | -14% | -3% | 1752 | -16% | -4% | 9% of 1933 | +47593% |
| soltracker | 2011 | 1998 | -11% | -50% | 1917 | -20% | -60% | 1538 | -38% | -63% | 13% of 1999 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4579 | 4544 | -10% | -7% | 4411 | -18% | -31% | 3748 | -29% | -45% | 14% of 4549 | +20739% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1292 | 1285 | -3% | -1% | 1251 | -25% | -10% | 1117 | -28% | -21% | 16% of 1285 | +72916% |
| pass | 3287 | 3259 | -13% | -12% | 3160 | -15% | -38% | 2631 | -29% | -49% | 14% of 3264 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2537 | 2512 | -12% | -48% | 2411 | -23% | -60% | 1948 | -41% | -65% | 15% of 2514 | +119% |
| yes | 2042 | 2032 | -7% | -0% | 2000 | -12% | -2% | 1800 | -15% | -4% | 14% of 2035 | +45595% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2626 | 2597 | -10% | -42% | 2481 | -21% | -57% | 1996 | -40% | -63% | 18% of 2602 | +117% |
| yes | 1939 | 1933 | -10% | -1% | 1916 | -14% | -3% | 1752 | -16% | -4% | 9% of 1933 | +47593% |
