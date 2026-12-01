# Coin tracker

Updated 2026-12-01 12:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1904 (each once, at first sight)
- Scam filter: 1276 pass, 628 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 198 | 189 | -25% | -33% | 155 | -46% | -55% | 72 | -52% | -68% | 29% of 191 | +56% |
| jup_trend | 1099 | 1089 | -4% | -0% | 1051 | -9% | -1% | 635 | -4% | +0% | 4% of 1089 | +86721% |
| soltracker | 648 | 633 | -20% | -45% | 576 | -34% | -59% | 213 | -30% | -62% | 12% of 633 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1904 | 1870 | -11% | -1% | 1745 | -19% | -6% | 908 | -14% | -4% | 9% of 1872 | +52260% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 628 | 616 | -4% | -0% | 575 | -14% | -1% | 328 | -10% | -1% | 12% of 616 | +158526% |
| pass | 1276 | 1254 | -15% | -4% | 1170 | -22% | -10% | 580 | -16% | -9% | 8% of 1256 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 798 | 774 | -24% | -49% | 697 | -37% | -60% | 259 | -34% | -63% | 14% of 775 | +74% |
| yes | 1106 | 1096 | -2% | -0% | 1048 | -7% | -1% | 649 | -5% | +0% | 6% of 1097 | +86968% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 805 | 781 | -21% | -44% | 694 | -35% | -58% | 273 | -35% | -63% | 16% of 783 | +72% |
| yes | 1099 | 1089 | -4% | -0% | 1051 | -9% | -1% | 635 | -4% | +0% | 4% of 1089 | +86721% |
