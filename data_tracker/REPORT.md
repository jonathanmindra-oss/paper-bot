# Coin tracker

Updated 2026-12-03 03:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3308 (each once, at first sight)
- Scam filter: 2329 pass, 979 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 463 | 450 | -2% | -28% | 398 | -45% | -61% | 292 | -46% | -68% | 32% of 454 | +89% |
| jup_trend | 1607 | 1598 | -8% | -0% | 1534 | -10% | -2% | 1361 | -12% | -2% | 9% of 1598 | +59433% |
| soltracker | 1343 | 1328 | -11% | -50% | 1219 | -13% | -59% | 900 | -37% | -62% | 12% of 1328 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3308 | 3274 | -9% | -5% | 3059 | -14% | -20% | 2481 | -24% | -24% | 13% of 3278 | +29865% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 979 | 976 | +1% | -1% | 923 | -21% | -5% | 758 | -17% | -6% | 15% of 976 | +98801% |
| pass | 2329 | 2298 | -13% | -10% | 2136 | -11% | -30% | 1723 | -26% | -35% | 12% of 2302 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1685 | 1664 | -12% | -50% | 1515 | -20% | -60% | 1120 | -41% | -64% | 14% of 1665 | +124% |
| yes | 1623 | 1610 | -6% | -0% | 1544 | -9% | -2% | 1361 | -10% | -2% | 11% of 1613 | +59048% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1701 | 1676 | -10% | -46% | 1525 | -18% | -58% | 1120 | -38% | -61% | 16% of 1680 | +123% |
| yes | 1607 | 1598 | -8% | -0% | 1534 | -10% | -2% | 1361 | -12% | -2% | 9% of 1598 | +59433% |
