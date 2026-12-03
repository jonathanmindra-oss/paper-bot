# Coin tracker

Updated 2026-12-03 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3305 (each once, at first sight)
- Scam filter: 2327 pass, 978 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 461 | 447 | -2% | -28% | 396 | -44% | -61% | 289 | -45% | -68% | 31% of 451 | +90% |
| jup_trend | 1605 | 1598 | -8% | -0% | 1531 | -11% | -2% | 1359 | -12% | -2% | 9% of 1598 | +59548% |
| soltracker | 1343 | 1328 | -11% | -50% | 1219 | -13% | -59% | 900 | -37% | -62% | 12% of 1328 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3305 | 3271 | -9% | -5% | 3054 | -15% | -20% | 2476 | -23% | -24% | 12% of 3275 | +29914% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 978 | 976 | +1% | -1% | 921 | -21% | -5% | 755 | -17% | -5% | 14% of 976 | +99016% |
| pass | 2327 | 2295 | -13% | -10% | 2133 | -12% | -30% | 1721 | -26% | -35% | 12% of 2299 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1684 | 1661 | -12% | -50% | 1514 | -20% | -60% | 1118 | -40% | -64% | 14% of 1662 | +124% |
| yes | 1621 | 1610 | -6% | -0% | 1540 | -10% | -2% | 1358 | -9% | -2% | 11% of 1613 | +59200% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1700 | 1673 | -10% | -46% | 1523 | -18% | -58% | 1117 | -38% | -61% | 16% of 1677 | +123% |
| yes | 1605 | 1598 | -8% | -0% | 1531 | -11% | -2% | 1359 | -12% | -2% | 9% of 1598 | +59548% |
