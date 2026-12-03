# Coin tracker

Updated 2026-12-03 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4016 (each once, at first sight)
- Scam filter: 2846 pass, 1170 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 618 | 605 | -5% | -20% | 574 | -39% | -55% | 400 | -50% | -70% | 34% of 609 | +86% |
| jup_trend | 1822 | 1813 | -9% | -0% | 1753 | -11% | -2% | 1537 | -14% | -3% | 9% of 1813 | +52014% |
| soltracker | 1691 | 1665 | -11% | -51% | 1538 | -18% | -60% | 1219 | -34% | -63% | 12% of 1666 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4016 | 3968 | -9% | -7% | 3751 | -17% | -27% | 3063 | -25% | -38% | 13% of 3973 | +24371% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1170 | 1160 | -2% | -1% | 1117 | -24% | -8% | 923 | -24% | -13% | 16% of 1160 | +81656% |
| pass | 2846 | 2808 | -12% | -11% | 2634 | -14% | -34% | 2140 | -26% | -45% | 13% of 2813 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2129 | 2095 | -12% | -50% | 1950 | -23% | -60% | 1515 | -37% | -65% | 15% of 2097 | +120% |
| yes | 1887 | 1873 | -6% | -0% | 1801 | -10% | -2% | 1548 | -13% | -3% | 12% of 1876 | +50629% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2180 | 2141 | -10% | -46% | 1998 | -22% | -58% | 1526 | -36% | -63% | 18% of 2146 | +118% |
| yes | 1822 | 1813 | -9% | -0% | 1753 | -11% | -2% | 1537 | -14% | -3% | 9% of 1813 | +52014% |
