# Coin tracker

Updated 2026-12-03 18:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3883 (each once, at first sight)
- Scam filter: 2744 pass, 1139 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 597 | 586 | -5% | -23% | 537 | -39% | -56% | 384 | -50% | -70% | 33% of 590 | +90% |
| jup_trend | 1787 | 1769 | -8% | -0% | 1738 | -11% | -2% | 1496 | -14% | -3% | 9% of 1769 | +52462% |
| soltracker | 1613 | 1588 | -10% | -51% | 1485 | -17% | -59% | 1151 | -34% | -63% | 12% of 1588 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3883 | 3829 | -9% | -6% | 3649 | -16% | -25% | 2942 | -25% | -35% | 13% of 3833 | +25051% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1139 | 1129 | -1% | -1% | 1083 | -23% | -7% | 893 | -23% | -11% | 16% of 1129 | +84217% |
| pass | 2744 | 2700 | -12% | -10% | 2566 | -13% | -34% | 2049 | -25% | -44% | 12% of 2704 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2036 | 2005 | -12% | -50% | 1875 | -22% | -60% | 1432 | -37% | -64% | 15% of 2006 | +122% |
| yes | 1847 | 1824 | -6% | -0% | 1774 | -10% | -2% | 1510 | -13% | -2% | 12% of 1827 | +51399% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 0 | - | - | 0 | - | - | 0 | - | - | - | - |
| no | 2082 | 2060 | -10% | -46% | 1911 | -21% | -58% | 1446 | -36% | -63% | 17% of 2064 | +121% |
| yes | 1787 | 1769 | -8% | -0% | 1738 | -11% | -2% | 1496 | -14% | -3% | 9% of 1769 | +52462% |
