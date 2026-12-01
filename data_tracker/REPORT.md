# Coin tracker

Updated 2026-12-01 12:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1903 (each once, at first sight)
- Scam filter: 1275 pass, 628 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 197 | 189 | -25% | -33% | 155 | -46% | -55% | 72 | -52% | -68% | 29% of 191 | +56% |
| jup_trend | 1099 | 1089 | -4% | -0% | 1050 | -9% | -1% | 633 | -4% | +0% | 4% of 1089 | +86804% |
| soltracker | 648 | 633 | -20% | -45% | 568 | -34% | -59% | 213 | -30% | -62% | 12% of 633 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1903 | 1870 | -11% | -1% | 1736 | -19% | -6% | 906 | -14% | -4% | 9% of 1872 | +52528% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 628 | 616 | -4% | -0% | 573 | -14% | -1% | 327 | -10% | -1% | 12% of 616 | +159078% |
| pass | 1275 | 1254 | -15% | -4% | 1163 | -22% | -10% | 579 | -16% | -9% | 8% of 1256 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 797 | 774 | -24% | -49% | 689 | -38% | -60% | 259 | -34% | -63% | 14% of 775 | +67% |
| yes | 1106 | 1096 | -2% | -0% | 1047 | -7% | -1% | 647 | -5% | +0% | 6% of 1097 | +87051% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 804 | 781 | -21% | -44% | 686 | -36% | -58% | 273 | -35% | -63% | 16% of 783 | +65% |
| yes | 1099 | 1089 | -4% | -0% | 1050 | -9% | -1% | 633 | -4% | +0% | 4% of 1089 | +86804% |
