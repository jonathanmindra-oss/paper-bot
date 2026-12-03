# Coin tracker

Updated 2026-12-03 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3955 (each once, at first sight)
- Scam filter: 2799 pass, 1156 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 609 | 599 | -5% | -20% | 565 | -39% | -56% | 390 | -50% | -70% | 33% of 603 | +87% |
| jup_trend | 1810 | 1796 | -9% | -0% | 1746 | -11% | -2% | 1516 | -14% | -3% | 9% of 1796 | +52222% |
| soltracker | 1650 | 1628 | -11% | -51% | 1514 | -18% | -59% | 1192 | -33% | -63% | 12% of 1628 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3955 | 3909 | -9% | -6% | 3711 | -17% | -26% | 3006 | -24% | -36% | 13% of 3913 | +24633% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1156 | 1149 | -2% | -1% | 1101 | -24% | -8% | 908 | -23% | -12% | 15% of 1149 | +82841% |
| pass | 2799 | 2760 | -13% | -11% | 2610 | -14% | -34% | 2098 | -25% | -45% | 12% of 2764 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2081 | 2054 | -12% | -50% | 1920 | -23% | -60% | 1480 | -37% | -64% | 15% of 2055 | +120% |
| yes | 1874 | 1855 | -6% | -0% | 1791 | -10% | -2% | 1526 | -12% | -2% | 12% of 1858 | +50911% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2131 | 2099 | -10% | -46% | 1965 | -22% | -58% | 1490 | -35% | -63% | 17% of 2103 | +119% |
| yes | 1810 | 1796 | -9% | -0% | 1746 | -11% | -2% | 1516 | -14% | -3% | 9% of 1796 | +52222% |
