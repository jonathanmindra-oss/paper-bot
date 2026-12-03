# Coin tracker

Updated 2026-12-03 20:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3972 (each once, at first sight)
- Scam filter: 2812 pass, 1160 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 609 | 601 | -5% | -20% | 567 | -39% | -55% | 390 | -50% | -70% | 33% of 605 | +87% |
| jup_trend | 1812 | 1796 | -9% | -0% | 1746 | -11% | -2% | 1521 | -14% | -3% | 9% of 1796 | +52222% |
| soltracker | 1666 | 1643 | -11% | -51% | 1514 | -18% | -59% | 1192 | -33% | -63% | 12% of 1643 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3972 | 3926 | -10% | -6% | 3713 | -17% | -26% | 3011 | -25% | -36% | 13% of 3930 | +24620% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1160 | 1151 | -2% | -1% | 1102 | -24% | -8% | 908 | -23% | -12% | 16% of 1151 | +82766% |
| pass | 2812 | 2775 | -13% | -11% | 2611 | -14% | -34% | 2103 | -25% | -45% | 13% of 2779 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2097 | 2070 | -13% | -50% | 1922 | -23% | -60% | 1481 | -37% | -65% | 15% of 2071 | +120% |
| yes | 1875 | 1856 | -6% | -0% | 1791 | -10% | -2% | 1530 | -13% | -3% | 12% of 1859 | +50911% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2146 | 2116 | -10% | -46% | 1967 | -22% | -58% | 1490 | -35% | -63% | 17% of 2120 | +118% |
| yes | 1812 | 1796 | -9% | -0% | 1746 | -11% | -2% | 1521 | -14% | -3% | 9% of 1796 | +52222% |
