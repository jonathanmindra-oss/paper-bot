# Coin tracker

Updated 2026-12-03 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3975 (each once, at first sight)
- Scam filter: 2814 pass, 1161 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 610 | 601 | -5% | -20% | 570 | -39% | -55% | 390 | -50% | -70% | 33% of 605 | +86% |
| jup_trend | 1814 | 1798 | -9% | -0% | 1746 | -11% | -2% | 1521 | -14% | -3% | 9% of 1798 | +52222% |
| soltracker | 1666 | 1643 | -11% | -51% | 1528 | -18% | -59% | 1205 | -33% | -63% | 12% of 1643 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3975 | 3928 | -10% | -6% | 3730 | -17% | -26% | 3024 | -25% | -37% | 13% of 3932 | +24508% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1161 | 1151 | -2% | -1% | 1109 | -24% | -8% | 912 | -23% | -12% | 16% of 1151 | +82245% |
| pass | 2814 | 2777 | -13% | -11% | 2621 | -14% | -34% | 2112 | -25% | -45% | 13% of 2781 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2098 | 2070 | -13% | -50% | 1936 | -23% | -60% | 1494 | -37% | -64% | 15% of 2071 | +120% |
| yes | 1877 | 1858 | -6% | -0% | 1794 | -10% | -2% | 1530 | -13% | -3% | 12% of 1861 | +50826% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2147 | 2116 | -10% | -46% | 1984 | -22% | -58% | 1503 | -35% | -63% | 17% of 2120 | +118% |
| yes | 1814 | 1798 | -9% | -0% | 1746 | -11% | -2% | 1521 | -14% | -3% | 9% of 1798 | +52222% |
