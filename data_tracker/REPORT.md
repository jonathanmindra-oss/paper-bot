# Coin tracker

Updated 2026-12-03 02:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3294 (each once, at first sight)
- Scam filter: 2316 pass, 978 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 461 | 447 | -2% | -28% | 393 | -45% | -62% | 288 | -45% | -68% | 31% of 451 | +90% |
| jup_trend | 1604 | 1598 | -8% | -0% | 1528 | -11% | -2% | 1359 | -12% | -2% | 9% of 1598 | +59665% |
| soltracker | 1333 | 1328 | -11% | -50% | 1219 | -13% | -59% | 892 | -38% | -62% | 12% of 1328 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3294 | 3271 | -9% | -5% | 3048 | -15% | -20% | 2467 | -24% | -24% | 12% of 3275 | +29973% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 978 | 976 | +1% | -1% | 920 | -21% | -5% | 753 | -17% | -5% | 14% of 976 | +99124% |
| pass | 2316 | 2295 | -13% | -10% | 2128 | -12% | -30% | 1714 | -26% | -35% | 12% of 2299 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1674 | 1661 | -12% | -50% | 1512 | -19% | -60% | 1109 | -41% | -64% | 14% of 1662 | +125% |
| yes | 1620 | 1610 | -6% | -0% | 1536 | -10% | -2% | 1358 | -9% | -2% | 11% of 1613 | +59354% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1690 | 1673 | -10% | -46% | 1520 | -18% | -58% | 1108 | -38% | -62% | 16% of 1677 | +124% |
| yes | 1604 | 1598 | -8% | -0% | 1528 | -11% | -2% | 1359 | -12% | -2% | 9% of 1598 | +59665% |
