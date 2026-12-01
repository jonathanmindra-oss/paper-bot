# Coin tracker

Updated 2026-12-01 04:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1680 (each once, at first sight)
- Scam filter: 1122 pass, 558 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 149 | 143 | -25% | -33% | 129 | -47% | -55% | 20 | -42% | -65% | 30% of 145 | +50% |
| jup_trend | 1011 | 995 | -4% | -0% | 915 | -7% | -1% | 265 | -4% | +1% | 4% of 995 | +99607% |
| soltracker | 556 | 545 | -21% | -45% | 442 | -36% | -58% | 82 | -13% | -61% | 12% of 545 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1680 | 1648 | -11% | -1% | 1451 | -18% | -4% | 363 | -7% | -1% | 8% of 1650 | +62836% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 558 | 546 | -3% | -0% | 492 | -13% | -1% | 146 | +5% | +0% | 11% of 546 | +185257% |
| pass | 1122 | 1102 | -15% | -3% | 959 | -21% | -8% | 217 | -16% | -7% | 7% of 1104 | +29% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 668 | 650 | -25% | -47% | 530 | -39% | -60% | 94 | -19% | -62% | 13% of 651 | +66% |
| yes | 1012 | 998 | -2% | -0% | 921 | -6% | -1% | 269 | -3% | +0% | 5% of 999 | +98957% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 669 | 653 | -22% | -44% | 536 | -38% | -58% | 98 | -17% | -61% | 16% of 655 | +65% |
| yes | 1011 | 995 | -4% | -0% | 915 | -7% | -1% | 265 | -4% | +1% | 4% of 995 | +99607% |
