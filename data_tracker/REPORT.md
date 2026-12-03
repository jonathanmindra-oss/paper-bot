# Coin tracker

Updated 2026-12-03 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3872 (each once, at first sight)
- Scam filter: 2737 pass, 1135 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 594 | 586 | -5% | -23% | 534 | -40% | -56% | 381 | -49% | -70% | 33% of 590 | +90% |
| jup_trend | 1779 | 1765 | -8% | -0% | 1730 | -11% | -2% | 1494 | -14% | -3% | 9% of 1765 | +52705% |
| soltracker | 1613 | 1588 | -10% | -51% | 1485 | -17% | -59% | 1151 | -34% | -63% | 12% of 1588 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3872 | 3825 | -9% | -6% | 3638 | -16% | -25% | 2937 | -25% | -35% | 13% of 3829 | +25127% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1135 | 1129 | -1% | -1% | 1082 | -23% | -7% | 891 | -22% | -11% | 16% of 1129 | +84295% |
| pass | 2737 | 2696 | -12% | -10% | 2556 | -13% | -34% | 2046 | -25% | -44% | 12% of 2700 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2034 | 2003 | -12% | -50% | 1872 | -22% | -60% | 1431 | -37% | -64% | 15% of 2004 | +123% |
| yes | 1838 | 1822 | -6% | -0% | 1766 | -10% | -2% | 1506 | -12% | -2% | 12% of 1825 | +51632% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 0 | - | - | 0 | - | - | 0 | - | - | - | - |
| no | 2079 | 2060 | -10% | -46% | 1908 | -21% | -58% | 1443 | -36% | -63% | 17% of 2064 | +121% |
| yes | 1779 | 1765 | -8% | -0% | 1730 | -11% | -2% | 1494 | -14% | -3% | 9% of 1765 | +52705% |
