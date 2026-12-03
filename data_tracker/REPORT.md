# Coin tracker

Updated 2026-12-03 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3337 (each once, at first sight)
- Scam filter: 2349 pass, 988 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 471 | 457 | -3% | -28% | 409 | -44% | -58% | 296 | -46% | -68% | 32% of 461 | +89% |
| jup_trend | 1615 | 1604 | -8% | -0% | 1549 | -11% | -2% | 1377 | -12% | -2% | 9% of 1604 | +58858% |
| soltracker | 1356 | 1333 | -11% | -50% | 1236 | -14% | -59% | 908 | -38% | -62% | 12% of 1333 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3337 | 3290 | -9% | -6% | 3100 | -15% | -20% | 2509 | -24% | -24% | 13% of 3294 | +29471% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 988 | 978 | +0% | -1% | 930 | -21% | -5% | 765 | -18% | -6% | 15% of 978 | +98058% |
| pass | 2349 | 2312 | -13% | -10% | 2170 | -12% | -30% | 1744 | -26% | -35% | 12% of 2316 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1703 | 1673 | -12% | -50% | 1539 | -20% | -60% | 1131 | -41% | -64% | 15% of 1674 | +123% |
| yes | 1634 | 1617 | -6% | -0% | 1561 | -9% | -2% | 1378 | -9% | -2% | 11% of 1620 | +58405% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1722 | 1686 | -10% | -46% | 1551 | -19% | -58% | 1132 | -38% | -61% | 17% of 1690 | +122% |
| yes | 1615 | 1604 | -8% | -0% | 1549 | -11% | -2% | 1377 | -12% | -2% | 9% of 1604 | +58858% |
