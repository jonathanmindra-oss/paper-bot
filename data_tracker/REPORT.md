# Coin tracker

Updated 2026-12-04 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4595 (each once, at first sight)
- Scam filter: 3297 pass, 1298 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 758 | 739 | -5% | -10% | 701 | -33% | -38% | 576 | -49% | -68% | 34% of 743 | +73% |
| jup_trend | 1941 | 1934 | -10% | -1% | 1917 | -14% | -3% | 1753 | -16% | -4% | 10% of 1934 | +47568% |
| soltracker | 2020 | 2002 | -11% | -50% | 1925 | -20% | -60% | 1538 | -38% | -63% | 13% of 2003 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4595 | 4553 | -10% | -7% | 4423 | -18% | -32% | 3753 | -29% | -45% | 15% of 4558 | +20683% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1298 | 1286 | -3% | -1% | 1253 | -26% | -10% | 1117 | -28% | -21% | 16% of 1286 | +72800% |
| pass | 3297 | 3267 | -13% | -12% | 3170 | -15% | -38% | 2636 | -29% | -49% | 14% of 3272 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2551 | 2520 | -12% | -48% | 2419 | -24% | -60% | 1950 | -41% | -65% | 15% of 2522 | +119% |
| yes | 2044 | 2033 | -7% | -0% | 2004 | -12% | -2% | 1803 | -15% | -4% | 14% of 2036 | +45504% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2640 | 2605 | -10% | -42% | 2492 | -21% | -57% | 2000 | -40% | -63% | 18% of 2610 | +117% |
| yes | 1941 | 1934 | -10% | -1% | 1917 | -14% | -3% | 1753 | -16% | -4% | 10% of 1934 | +47568% |
