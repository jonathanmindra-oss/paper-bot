# Coin tracker

Updated 2026-12-01 07:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1763 (each once, at first sight)
- Scam filter: 1184 pass, 579 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 161 | 151 | -25% | -25% | 134 | -47% | -58% | 36 | -40% | -57% | 29% of 153 | +54% |
| jup_trend | 1057 | 1031 | -4% | -0% | 964 | -8% | -1% | 391 | -4% | +0% | 4% of 1031 | +94545% |
| soltracker | 582 | 568 | -22% | -45% | 495 | -32% | -58% | 115 | -14% | -62% | 12% of 568 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1763 | 1713 | -11% | -2% | 1558 | -18% | -5% | 536 | -8% | -2% | 9% of 1715 | +58524% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 579 | 566 | -4% | -0% | 519 | -12% | -1% | 199 | -2% | -0% | 11% of 566 | +175622% |
| pass | 1184 | 1147 | -15% | -4% | 1039 | -21% | -9% | 337 | -12% | -7% | 7% of 1149 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 708 | 683 | -25% | -49% | 589 | -35% | -60% | 136 | -20% | -63% | 13% of 684 | +66% |
| yes | 1055 | 1030 | -2% | -0% | 969 | -7% | -1% | 400 | -4% | +0% | 5% of 1031 | +94057% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 706 | 682 | -22% | -44% | 594 | -34% | -58% | 145 | -20% | -62% | 16% of 684 | +66% |
| yes | 1057 | 1031 | -4% | -0% | 964 | -8% | -1% | 391 | -4% | +0% | 4% of 1031 | +94545% |
