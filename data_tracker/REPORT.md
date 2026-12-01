# Coin tracker

Updated 2026-12-01 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2019 (each once, at first sight)
- Scam filter: 1369 pass, 650 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 215 | 206 | -25% | -29% | 172 | -47% | -57% | 85 | -51% | -66% | 29% of 208 | +56% |
| jup_trend | 1162 | 1141 | -5% | -0% | 1076 | -8% | -1% | 737 | -3% | +0% | 5% of 1141 | +84707% |
| soltracker | 695 | 672 | -22% | -47% | 602 | -34% | -59% | 273 | -34% | -61% | 12% of 672 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2019 | 1970 | -12% | -2% | 1813 | -20% | -6% | 1082 | -14% | -5% | 9% of 1972 | +50301% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 650 | 638 | -5% | -0% | 599 | -14% | -1% | 388 | -12% | -1% | 12% of 638 | +152177% |
| pass | 1369 | 1332 | -16% | -4% | 1214 | -22% | -11% | 694 | -15% | -8% | 8% of 1334 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 853 | 825 | -25% | -49% | 733 | -38% | -60% | 327 | -37% | -62% | 14% of 826 | +73% |
| yes | 1166 | 1145 | -3% | -0% | 1080 | -7% | -1% | 755 | -4% | +0% | 6% of 1146 | +84391% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 857 | 829 | -22% | -44% | 737 | -36% | -59% | 345 | -37% | -62% | 16% of 831 | +71% |
| yes | 1162 | 1141 | -5% | -0% | 1076 | -8% | -1% | 737 | -3% | +0% | 5% of 1141 | +84707% |
