# Coin tracker

Updated 2026-12-01 11:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1873 (each once, at first sight)
- Scam filter: 1257 pass, 616 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 192 | 182 | -24% | -29% | 149 | -47% | -60% | 62 | -50% | -66% | 29% of 184 | +55% |
| jup_trend | 1089 | 1084 | -4% | -0% | 1024 | -9% | -1% | 586 | -4% | +0% | 4% of 1084 | +89006% |
| soltracker | 633 | 622 | -20% | -44% | 561 | -34% | -59% | 207 | -29% | -62% | 12% of 622 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1873 | 1848 | -11% | -1% | 1697 | -19% | -6% | 845 | -13% | -4% | 9% of 1850 | +53734% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 616 | 609 | -4% | -0% | 562 | -14% | -1% | 305 | -10% | -1% | 11% of 609 | +162189% |
| pass | 1257 | 1239 | -14% | -3% | 1135 | -22% | -10% | 540 | -15% | -8% | 8% of 1241 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 776 | 759 | -23% | -47% | 674 | -38% | -60% | 246 | -33% | -63% | 14% of 760 | +66% |
| yes | 1097 | 1089 | -2% | -0% | 1023 | -7% | -1% | 599 | -5% | +0% | 6% of 1090 | +89093% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 784 | 764 | -21% | -43% | 673 | -36% | -59% | 259 | -33% | -63% | 16% of 766 | +66% |
| yes | 1089 | 1084 | -4% | -0% | 1024 | -9% | -1% | 586 | -4% | +0% | 4% of 1084 | +89006% |
