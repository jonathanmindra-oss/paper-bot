# Coin tracker

Updated 2026-12-03 07:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3517 (each once, at first sight)
- Scam filter: 2472 pass, 1045 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 503 | 489 | -4% | -29% | 447 | -44% | -60% | 314 | -47% | -68% | 32% of 493 | +89% |
| jup_trend | 1701 | 1686 | -8% | -0% | 1598 | -12% | -2% | 1416 | -12% | -2% | 9% of 1686 | +57054% |
| soltracker | 1423 | 1412 | -9% | -50% | 1328 | -16% | -60% | 951 | -29% | -62% | 12% of 1412 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3517 | 3477 | -8% | -6% | 3271 | -16% | -24% | 2607 | -21% | -25% | 13% of 3481 | +27935% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1045 | 1029 | +1% | -1% | 976 | -22% | -6% | 794 | -19% | -7% | 15% of 1029 | +93441% |
| pass | 2472 | 2448 | -12% | -10% | 2295 | -14% | -33% | 1813 | -22% | -36% | 12% of 2452 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1787 | 1771 | -11% | -50% | 1661 | -22% | -61% | 1182 | -34% | -64% | 15% of 1772 | +123% |
| yes | 1730 | 1706 | -6% | -0% | 1610 | -10% | -2% | 1425 | -10% | -2% | 11% of 1709 | +56629% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1816 | 1791 | -9% | -46% | 1673 | -21% | -59% | 1191 | -32% | -62% | 17% of 1795 | +122% |
| yes | 1701 | 1686 | -8% | -0% | 1598 | -12% | -2% | 1416 | -12% | -2% | 9% of 1686 | +57054% |
