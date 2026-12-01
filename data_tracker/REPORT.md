# Coin tracker

Updated 2026-12-01 14:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1976 (each once, at first sight)
- Scam filter: 1338 pass, 638 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 209 | 203 | -25% | -30% | 167 | -46% | -56% | 80 | -51% | -68% | 28% of 205 | +56% |
| jup_trend | 1145 | 1120 | -5% | -0% | 1067 | -8% | -1% | 709 | -3% | +0% | 4% of 1120 | +85421% |
| soltracker | 672 | 657 | -21% | -47% | 596 | -34% | -59% | 258 | -33% | -61% | 12% of 657 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1976 | 1933 | -12% | -2% | 1793 | -19% | -6% | 1035 | -14% | -5% | 9% of 1935 | +50862% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 638 | 633 | -5% | -0% | 591 | -14% | -1% | 371 | -11% | -1% | 12% of 633 | +154236% |
| pass | 1338 | 1300 | -15% | -4% | 1202 | -22% | -11% | 664 | -15% | -8% | 8% of 1302 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 827 | 809 | -24% | -49% | 726 | -37% | -60% | 309 | -36% | -63% | 14% of 810 | +74% |
| yes | 1149 | 1124 | -3% | -0% | 1067 | -7% | -1% | 726 | -4% | +0% | 6% of 1125 | +85419% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 831 | 813 | -22% | -44% | 726 | -36% | -58% | 326 | -37% | -63% | 16% of 815 | +71% |
| yes | 1145 | 1120 | -5% | -0% | 1067 | -8% | -1% | 709 | -3% | +0% | 4% of 1120 | +85421% |
