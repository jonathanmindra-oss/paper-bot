# Coin tracker

Updated 2026-12-03 03:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3306 (each once, at first sight)
- Scam filter: 2328 pass, 978 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 461 | 450 | -2% | -28% | 398 | -45% | -61% | 289 | -45% | -68% | 31% of 454 | +89% |
| jup_trend | 1606 | 1598 | -8% | -0% | 1532 | -12% | -2% | 1361 | -12% | -2% | 9% of 1598 | +59510% |
| soltracker | 1343 | 1328 | -11% | -50% | 1219 | -13% | -59% | 900 | -37% | -62% | 12% of 1328 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3306 | 3274 | -9% | -5% | 3057 | -15% | -20% | 2478 | -23% | -24% | 12% of 3278 | +29884% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 978 | 976 | +1% | -1% | 922 | -21% | -5% | 756 | -17% | -5% | 14% of 976 | +98909% |
| pass | 2328 | 2298 | -13% | -10% | 2135 | -12% | -30% | 1722 | -26% | -35% | 12% of 2302 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1684 | 1664 | -12% | -50% | 1515 | -20% | -60% | 1118 | -40% | -64% | 14% of 1665 | +124% |
| yes | 1622 | 1610 | -6% | -0% | 1542 | -10% | -2% | 1360 | -10% | -2% | 11% of 1613 | +59123% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1700 | 1676 | -10% | -46% | 1525 | -18% | -58% | 1117 | -38% | -61% | 16% of 1680 | +123% |
| yes | 1606 | 1598 | -8% | -0% | 1532 | -12% | -2% | 1361 | -12% | -2% | 9% of 1598 | +59510% |
