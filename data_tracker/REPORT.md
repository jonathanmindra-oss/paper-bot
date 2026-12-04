# Coin tracker

Updated 2026-12-04 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4591 (each once, at first sight)
- Scam filter: 3296 pass, 1295 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 754 | 737 | -5% | -10% | 700 | -33% | -38% | 574 | -49% | -68% | 34% of 741 | +73% |
| jup_trend | 1941 | 1934 | -10% | -1% | 1916 | -14% | -3% | 1753 | -16% | -4% | 10% of 1934 | +47593% |
| soltracker | 2020 | 2002 | -11% | -50% | 1917 | -20% | -60% | 1538 | -38% | -63% | 13% of 2003 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4591 | 4551 | -10% | -7% | 4413 | -18% | -31% | 3751 | -29% | -45% | 14% of 4556 | +20729% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1295 | 1285 | -3% | -1% | 1251 | -25% | -10% | 1117 | -28% | -21% | 16% of 1285 | +72916% |
| pass | 3296 | 3266 | -13% | -12% | 3162 | -15% | -38% | 2634 | -29% | -49% | 14% of 3271 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2548 | 2518 | -12% | -48% | 2411 | -23% | -60% | 1950 | -41% | -65% | 15% of 2520 | +119% |
| yes | 2043 | 2033 | -7% | -0% | 2002 | -12% | -2% | 1801 | -15% | -4% | 14% of 2036 | +45550% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2636 | 2603 | -10% | -42% | 2483 | -21% | -57% | 1998 | -39% | -63% | 18% of 2608 | +117% |
| yes | 1941 | 1934 | -10% | -1% | 1916 | -14% | -3% | 1753 | -16% | -4% | 10% of 1934 | +47593% |
