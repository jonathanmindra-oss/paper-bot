# Coin tracker

Updated 2026-12-01 05:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1681 (each once, at first sight)
- Scam filter: 1123 pass, 558 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 149 | 143 | -25% | -33% | 129 | -47% | -55% | 22 | -47% | -72% | 30% of 145 | +50% |
| jup_trend | 1012 | 996 | -4% | -0% | 917 | -7% | -1% | 272 | -4% | +1% | 4% of 996 | +99389% |
| soltracker | 556 | 545 | -21% | -45% | 454 | -37% | -58% | 82 | -13% | -61% | 12% of 545 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1681 | 1649 | -11% | -1% | 1465 | -19% | -4% | 372 | -8% | -1% | 8% of 1651 | +62236% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 558 | 547 | -3% | -0% | 496 | -13% | -1% | 149 | +4% | +0% | 11% of 547 | +183763% |
| pass | 1123 | 1102 | -15% | -3% | 969 | -21% | -8% | 223 | -16% | -7% | 7% of 1104 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 668 | 650 | -25% | -47% | 542 | -39% | -60% | 95 | -19% | -62% | 13% of 651 | +66% |
| yes | 1013 | 999 | -2% | -0% | 923 | -7% | -1% | 277 | -4% | +0% | 5% of 1000 | +98743% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 669 | 653 | -22% | -44% | 548 | -38% | -58% | 100 | -19% | -62% | 16% of 655 | +65% |
| yes | 1012 | 996 | -4% | -0% | 917 | -7% | -1% | 272 | -4% | +1% | 4% of 996 | +99389% |
