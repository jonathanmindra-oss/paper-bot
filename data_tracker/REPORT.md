# Coin tracker

Updated 2026-12-01 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1650 (each once, at first sight)
- Scam filter: 1104 pass, 546 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 145 | 138 | -25% | -34% | 121 | -47% | -60% | 12 | -45% | -71% | 31% of 140 | +49% |
| jup_trend | 995 | 988 | -5% | -0% | 902 | -6% | -1% | 144 | -0% | +2% | 4% of 988 | +101042% |
| soltracker | 545 | 530 | -20% | -45% | 432 | -36% | -58% | 54 | +16% | -45% | 12% of 530 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1650 | 1621 | -11% | -1% | 1423 | -18% | -4% | 206 | +3% | -0% | 9% of 1623 | +64071% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 546 | 539 | -3% | -0% | 485 | -13% | -1% | 85 | +22% | +2% | 11% of 539 | +187930% |
| pass | 1104 | 1082 | -15% | -3% | 938 | -20% | -7% | 121 | -11% | -4% | 7% of 1084 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 651 | 630 | -24% | -47% | 514 | -38% | -60% | 59 | +9% | -49% | 13% of 631 | +67% |
| yes | 999 | 991 | -2% | -0% | 909 | -6% | -1% | 147 | -0% | +2% | 5% of 992 | +100263% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 655 | 633 | -21% | -44% | 521 | -37% | -58% | 62 | +9% | -45% | 16% of 635 | +65% |
| yes | 995 | 988 | -5% | -0% | 902 | -6% | -1% | 144 | -0% | +2% | 4% of 988 | +101042% |
