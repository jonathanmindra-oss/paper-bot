# Coin tracker

Updated 2026-12-01 03:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1651 (each once, at first sight)
- Scam filter: 1104 pass, 547 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 145 | 138 | -25% | -34% | 122 | -48% | -61% | 13 | -31% | -63% | 31% of 140 | +49% |
| jup_trend | 996 | 988 | -5% | -0% | 903 | -6% | -1% | 152 | +1% | +2% | 4% of 988 | +100930% |
| soltracker | 545 | 530 | -20% | -45% | 432 | -36% | -58% | 54 | +16% | -45% | 12% of 530 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1651 | 1621 | -11% | -1% | 1425 | -18% | -4% | 215 | +4% | -0% | 9% of 1623 | +63982% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 547 | 539 | -3% | -0% | 486 | -13% | -1% | 87 | +25% | +2% | 11% of 539 | +187543% |
| pass | 1104 | 1082 | -15% | -3% | 939 | -20% | -7% | 128 | -11% | -4% | 7% of 1084 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 651 | 630 | -24% | -47% | 514 | -38% | -60% | 60 | +7% | -50% | 13% of 631 | +67% |
| yes | 1000 | 991 | -2% | -0% | 911 | -6% | -1% | 155 | +2% | +2% | 5% of 992 | +100043% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 655 | 633 | -21% | -44% | 522 | -37% | -58% | 63 | +11% | -45% | 16% of 635 | +65% |
| yes | 996 | 988 | -5% | -0% | 903 | -6% | -1% | 152 | +1% | +2% | 4% of 988 | +100930% |
