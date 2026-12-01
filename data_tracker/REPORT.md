# Coin tracker

Updated 2026-12-01 04:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1653 (each once, at first sight)
- Scam filter: 1105 pass, 548 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 146 | 140 | -24% | -29% | 122 | -48% | -61% | 13 | -31% | -63% | 31% of 142 | +49% |
| jup_trend | 997 | 988 | -5% | -0% | 904 | -6% | -1% | 171 | +1% | +2% | 4% of 988 | +100818% |
| soltracker | 545 | 530 | -20% | -45% | 432 | -36% | -58% | 67 | -1% | -56% | 12% of 530 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1653 | 1623 | -11% | -1% | 1426 | -18% | -4% | 247 | -0% | -0% | 9% of 1625 | +63937% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 548 | 540 | -3% | -0% | 486 | -13% | -1% | 106 | +14% | +2% | 11% of 540 | +187543% |
| pass | 1105 | 1083 | -15% | -3% | 940 | -20% | -7% | 141 | -11% | -4% | 7% of 1085 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 653 | 631 | -24% | -47% | 515 | -38% | -60% | 74 | -7% | -58% | 13% of 632 | +67% |
| yes | 1000 | 992 | -2% | -0% | 911 | -6% | -1% | 173 | +2% | +2% | 5% of 993 | +100043% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 656 | 635 | -21% | -43% | 522 | -37% | -58% | 76 | -3% | -55% | 16% of 637 | +65% |
| yes | 997 | 988 | -5% | -0% | 904 | -6% | -1% | 171 | +1% | +2% | 4% of 988 | +100818% |
