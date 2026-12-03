# Coin tracker

Updated 2026-12-03 18:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3886 (each once, at first sight)
- Scam filter: 2746 pass, 1140 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 598 | 587 | -5% | -23% | 537 | -39% | -56% | 384 | -50% | -70% | 33% of 591 | +90% |
| jup_trend | 1789 | 1769 | -8% | -0% | 1738 | -11% | -2% | 1497 | -14% | -3% | 9% of 1769 | +52462% |
| soltracker | 1613 | 1601 | -10% | -51% | 1485 | -17% | -59% | 1166 | -32% | -63% | 12% of 1601 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3886 | 3843 | -9% | -6% | 3649 | -16% | -25% | 2957 | -24% | -36% | 13% of 3847 | +25051% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1140 | 1129 | -1% | -1% | 1083 | -23% | -7% | 896 | -23% | -11% | 16% of 1129 | +84217% |
| pass | 2746 | 2714 | -12% | -11% | 2566 | -13% | -34% | 2061 | -25% | -44% | 12% of 2718 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2036 | 2018 | -12% | -50% | 1875 | -22% | -60% | 1446 | -36% | -64% | 15% of 2019 | +122% |
| yes | 1850 | 1825 | -6% | -0% | 1774 | -10% | -2% | 1511 | -13% | -2% | 12% of 1828 | +51399% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2083 | 2060 | -10% | -46% | 1911 | -21% | -58% | 1460 | -35% | -63% | 17% of 2064 | +121% |
| yes | 1789 | 1769 | -8% | -0% | 1738 | -11% | -2% | 1497 | -14% | -3% | 9% of 1769 | +52462% |
