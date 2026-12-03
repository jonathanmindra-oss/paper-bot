# Coin tracker

Updated 2026-12-03 18:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3877 (each once, at first sight)
- Scam filter: 2739 pass, 1138 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 595 | 586 | -5% | -23% | 535 | -40% | -56% | 384 | -50% | -70% | 33% of 590 | +90% |
| jup_trend | 1783 | 1767 | -8% | -0% | 1731 | -11% | -2% | 1496 | -14% | -3% | 9% of 1767 | +52674% |
| soltracker | 1613 | 1588 | -10% | -51% | 1485 | -17% | -59% | 1151 | -34% | -63% | 12% of 1588 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3877 | 3827 | -9% | -6% | 3640 | -16% | -25% | 2942 | -25% | -35% | 13% of 3831 | +25113% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1138 | 1129 | -1% | -1% | 1082 | -23% | -7% | 893 | -23% | -11% | 16% of 1129 | +84295% |
| pass | 2739 | 2698 | -12% | -10% | 2558 | -13% | -34% | 2049 | -25% | -44% | 12% of 2702 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2034 | 2005 | -12% | -50% | 1873 | -22% | -60% | 1432 | -37% | -64% | 15% of 2006 | +123% |
| yes | 1843 | 1822 | -6% | -0% | 1767 | -10% | -2% | 1510 | -13% | -2% | 12% of 1825 | +51602% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 0 | - | - | 0 | - | - | 0 | - | - | - | - |
| no | 2080 | 2060 | -10% | -46% | 1909 | -21% | -58% | 1446 | -36% | -63% | 17% of 2064 | +121% |
| yes | 1783 | 1767 | -8% | -0% | 1731 | -11% | -2% | 1496 | -14% | -3% | 9% of 1767 | +52674% |
