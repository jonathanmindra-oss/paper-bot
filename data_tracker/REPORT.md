# Coin tracker

Updated 2026-12-01 11:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1874 (each once, at first sight)
- Scam filter: 1258 pass, 616 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 192 | 182 | -24% | -29% | 150 | -46% | -58% | 63 | -51% | -66% | 29% of 184 | +55% |
| jup_trend | 1090 | 1084 | -4% | -0% | 1026 | -8% | -1% | 589 | -4% | +0% | 4% of 1084 | +88833% |
| soltracker | 633 | 622 | -20% | -44% | 561 | -34% | -59% | 207 | -29% | -62% | 12% of 622 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1874 | 1848 | -11% | -1% | 1700 | -19% | -6% | 849 | -13% | -4% | 9% of 1850 | +53639% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 616 | 609 | -4% | -0% | 563 | -14% | -1% | 307 | -10% | -1% | 11% of 609 | +161901% |
| pass | 1258 | 1239 | -14% | -3% | 1137 | -22% | -10% | 542 | -15% | -8% | 8% of 1241 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 777 | 759 | -23% | -47% | 674 | -38% | -60% | 246 | -33% | -63% | 14% of 760 | +66% |
| yes | 1097 | 1089 | -2% | -0% | 1026 | -7% | -1% | 603 | -5% | +0% | 6% of 1090 | +88833% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 784 | 764 | -21% | -43% | 674 | -36% | -59% | 260 | -34% | -63% | 16% of 766 | +65% |
| yes | 1090 | 1084 | -4% | -0% | 1026 | -8% | -1% | 589 | -4% | +0% | 4% of 1084 | +88833% |
