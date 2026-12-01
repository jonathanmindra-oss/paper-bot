# Coin tracker

Updated 2026-12-01 10:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1838 (each once, at first sight)
- Scam filter: 1231 pass, 607 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 182 | 172 | -25% | -30% | 145 | -47% | -63% | 50 | -48% | -65% | 29% of 174 | +55% |
| jup_trend | 1082 | 1076 | -4% | -0% | 1001 | -8% | -1% | 562 | -4% | +0% | 4% of 1076 | +91051% |
| soltracker | 613 | 602 | -21% | -45% | 545 | -34% | -59% | 173 | -25% | -61% | 12% of 602 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1838 | 1813 | -11% | -1% | 1656 | -19% | -6% | 776 | -11% | -3% | 9% of 1815 | +55064% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 607 | 599 | -4% | -0% | 550 | -13% | -1% | 276 | -6% | -0% | 11% of 599 | +165728% |
| pass | 1231 | 1214 | -15% | -3% | 1106 | -22% | -10% | 500 | -14% | -7% | 8% of 1216 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 750 | 733 | -24% | -49% | 654 | -37% | -60% | 204 | -29% | -62% | 14% of 734 | +66% |
| yes | 1088 | 1080 | -2% | -0% | 1002 | -7% | -1% | 572 | -5% | +0% | 5% of 1081 | +90960% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 756 | 737 | -21% | -44% | 655 | -36% | -59% | 214 | -29% | -61% | 16% of 739 | +66% |
| yes | 1082 | 1076 | -4% | -0% | 1001 | -8% | -1% | 562 | -4% | +0% | 4% of 1076 | +91051% |
