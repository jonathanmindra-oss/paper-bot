# Coin tracker

Updated 2026-12-03 19:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3953 (each once, at first sight)
- Scam filter: 2797 pass, 1156 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 608 | 598 | -5% | -21% | 560 | -39% | -56% | 390 | -50% | -70% | 33% of 602 | +88% |
| jup_trend | 1809 | 1794 | -9% | -0% | 1746 | -11% | -2% | 1515 | -14% | -3% | 9% of 1794 | +52222% |
| soltracker | 1650 | 1628 | -11% | -51% | 1514 | -18% | -59% | 1192 | -33% | -63% | 12% of 1628 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3953 | 3906 | -9% | -6% | 3706 | -17% | -26% | 3005 | -25% | -36% | 13% of 3910 | +24666% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1156 | 1149 | -2% | -1% | 1100 | -24% | -8% | 908 | -23% | -12% | 15% of 1149 | +82916% |
| pass | 2797 | 2757 | -13% | -11% | 2606 | -14% | -34% | 2097 | -25% | -45% | 12% of 2761 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2081 | 2052 | -12% | -50% | 1919 | -23% | -60% | 1480 | -37% | -64% | 15% of 2053 | +120% |
| yes | 1872 | 1854 | -6% | -0% | 1787 | -10% | -2% | 1525 | -12% | -2% | 12% of 1857 | +51025% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2130 | 2098 | -10% | -46% | 1960 | -22% | -58% | 1490 | -35% | -63% | 17% of 2102 | +119% |
| yes | 1809 | 1794 | -9% | -0% | 1746 | -11% | -2% | 1515 | -14% | -3% | 9% of 1794 | +52222% |
