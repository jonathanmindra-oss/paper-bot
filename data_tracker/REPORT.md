# Coin tracker

Updated 2026-12-01 03:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1649 (each once, at first sight)
- Scam filter: 1104 pass, 545 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 145 | 138 | -25% | -34% | 120 | -47% | -58% | 11 | -40% | -63% | 31% of 140 | +50% |
| jup_trend | 994 | 988 | -5% | -0% | 900 | -6% | -1% | 133 | +1% | +2% | 4% of 988 | +101266% |
| soltracker | 545 | 530 | -20% | -45% | 420 | -36% | -59% | 54 | +16% | -45% | 12% of 530 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1649 | 1621 | -11% | -1% | 1411 | -17% | -3% | 195 | +4% | +0% | 9% of 1623 | +64616% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 545 | 539 | -3% | -0% | 483 | -13% | -1% | 80 | +25% | +2% | 11% of 539 | +188708% |
| pass | 1104 | 1082 | -15% | -3% | 928 | -20% | -7% | 115 | -11% | -4% | 7% of 1084 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 651 | 630 | -24% | -47% | 502 | -38% | -60% | 58 | +11% | -47% | 13% of 631 | +68% |
| yes | 998 | 991 | -2% | -0% | 909 | -6% | -1% | 137 | +1% | +2% | 5% of 992 | +100263% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 655 | 633 | -21% | -44% | 511 | -37% | -58% | 62 | +9% | -45% | 16% of 635 | +66% |
| yes | 994 | 988 | -5% | -0% | 900 | -6% | -1% | 133 | +1% | +2% | 4% of 988 | +101266% |
