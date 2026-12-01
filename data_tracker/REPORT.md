# Coin tracker

Updated 2026-12-01 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1899 (each once, at first sight)
- Scam filter: 1271 pass, 628 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 197 | 189 | -25% | -33% | 154 | -46% | -58% | 71 | -51% | -68% | 29% of 191 | +56% |
| jup_trend | 1099 | 1088 | -4% | -0% | 1043 | -9% | -1% | 624 | -4% | +0% | 4% of 1088 | +87386% |
| soltracker | 644 | 627 | -20% | -44% | 568 | -34% | -59% | 213 | -30% | -62% | 12% of 627 | +67% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1899 | 1863 | -11% | -1% | 1728 | -19% | -6% | 896 | -14% | -4% | 9% of 1865 | +52771% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 628 | 615 | -4% | -0% | 570 | -14% | -1% | 324 | -10% | -1% | 12% of 615 | +159914% |
| pass | 1271 | 1248 | -15% | -4% | 1158 | -22% | -10% | 572 | -16% | -9% | 8% of 1250 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 793 | 768 | -23% | -47% | 687 | -38% | -60% | 257 | -34% | -63% | 14% of 769 | +67% |
| yes | 1106 | 1095 | -2% | -0% | 1041 | -7% | -1% | 639 | -6% | +0% | 6% of 1096 | +87553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 800 | 775 | -21% | -43% | 685 | -36% | -58% | 272 | -35% | -63% | 16% of 777 | +65% |
| yes | 1099 | 1088 | -4% | -0% | 1043 | -9% | -1% | 624 | -4% | +0% | 4% of 1088 | +87386% |
