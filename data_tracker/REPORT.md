# Coin tracker

Updated 2026-12-03 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3913 (each once, at first sight)
- Scam filter: 2764 pass, 1149 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 603 | 590 | -5% | -22% | 544 | -39% | -56% | 385 | -50% | -70% | 33% of 594 | +90% |
| jup_trend | 1796 | 1778 | -9% | -0% | 1742 | -11% | -2% | 1507 | -14% | -3% | 9% of 1778 | +52342% |
| soltracker | 1628 | 1613 | -11% | -51% | 1492 | -18% | -59% | 1166 | -32% | -63% | 12% of 1613 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3913 | 3867 | -9% | -6% | 3665 | -16% | -25% | 2968 | -24% | -35% | 13% of 3871 | +24942% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1149 | 1134 | -2% | -1% | 1085 | -23% | -7% | 897 | -23% | -11% | 15% of 1134 | +84062% |
| pass | 2764 | 2733 | -12% | -11% | 2580 | -13% | -34% | 2071 | -25% | -44% | 12% of 2737 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2055 | 2033 | -12% | -51% | 1887 | -23% | -60% | 1448 | -36% | -64% | 15% of 2034 | +122% |
| yes | 1858 | 1834 | -6% | -0% | 1778 | -10% | -2% | 1520 | -12% | -2% | 12% of 1837 | +51283% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2103 | 2075 | -10% | -46% | 1923 | -21% | -58% | 1461 | -35% | -63% | 17% of 2079 | +121% |
| yes | 1796 | 1778 | -9% | -0% | 1742 | -11% | -2% | 1507 | -14% | -3% | 9% of 1778 | +52342% |
