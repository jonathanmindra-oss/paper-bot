# Coin tracker

Updated 2026-12-01 14:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1971 (each once, at first sight)
- Scam filter: 1333 pass, 638 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 208 | 202 | -25% | -32% | 167 | -46% | -56% | 80 | -51% | -68% | 28% of 204 | +56% |
| jup_trend | 1140 | 1114 | -4% | -0% | 1066 | -8% | -1% | 694 | -3% | +0% | 4% of 1114 | +85501% |
| soltracker | 672 | 657 | -21% | -47% | 596 | -34% | -59% | 248 | -33% | -62% | 12% of 657 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1971 | 1926 | -12% | -2% | 1792 | -19% | -6% | 1010 | -14% | -5% | 9% of 1928 | +50891% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 638 | 633 | -5% | -0% | 591 | -14% | -1% | 361 | -11% | -1% | 12% of 633 | +154236% |
| pass | 1333 | 1293 | -15% | -4% | 1201 | -22% | -11% | 649 | -15% | -9% | 8% of 1295 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 826 | 809 | -24% | -49% | 726 | -37% | -60% | 299 | -36% | -63% | 14% of 810 | +74% |
| yes | 1145 | 1117 | -3% | -0% | 1066 | -7% | -1% | 711 | -4% | +0% | 6% of 1118 | +85500% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 831 | 812 | -22% | -44% | 726 | -36% | -58% | 316 | -37% | -63% | 16% of 814 | +71% |
| yes | 1140 | 1114 | -4% | -0% | 1066 | -8% | -1% | 694 | -3% | +0% | 4% of 1114 | +85501% |
