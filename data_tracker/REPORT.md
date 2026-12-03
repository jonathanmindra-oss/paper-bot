# Coin tracker

Updated 2026-12-03 19:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3931 (each once, at first sight)
- Scam filter: 2780 pass, 1151 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 605 | 590 | -5% | -22% | 547 | -39% | -56% | 386 | -50% | -70% | 33% of 594 | +89% |
| jup_trend | 1797 | 1781 | -9% | -0% | 1743 | -11% | -2% | 1509 | -14% | -3% | 9% of 1781 | +52312% |
| soltracker | 1643 | 1613 | -11% | -51% | 1508 | -18% | -59% | 1181 | -33% | -63% | 12% of 1613 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3931 | 3870 | -9% | -6% | 3684 | -16% | -26% | 2986 | -24% | -36% | 13% of 3874 | +24813% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1151 | 1137 | -1% | -1% | 1093 | -24% | -8% | 904 | -23% | -12% | 15% of 1137 | +83447% |
| pass | 2780 | 2733 | -12% | -11% | 2591 | -13% | -34% | 2082 | -25% | -44% | 12% of 2737 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2071 | 2033 | -12% | -51% | 1905 | -23% | -60% | 1464 | -37% | -64% | 15% of 2034 | +121% |
| yes | 1860 | 1837 | -6% | -0% | 1779 | -10% | -2% | 1522 | -12% | -2% | 12% of 1840 | +51254% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2120 | 2075 | -10% | -46% | 1941 | -21% | -58% | 1477 | -35% | -63% | 17% of 2079 | +120% |
| yes | 1797 | 1781 | -9% | -0% | 1743 | -11% | -2% | 1509 | -14% | -3% | 9% of 1781 | +52312% |
