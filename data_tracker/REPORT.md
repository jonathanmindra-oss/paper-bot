# Coin tracker

Updated 2026-12-01 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1696 (each once, at first sight)
- Scam filter: 1134 pass, 562 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 151 | 145 | -25% | -34% | 129 | -47% | -55% | 24 | -42% | -65% | 31% of 147 | +50% |
| jup_trend | 1021 | 1004 | -5% | -0% | 921 | -7% | -1% | 297 | -4% | +0% | 4% of 1004 | +98958% |
| soltracker | 561 | 551 | -21% | -45% | 454 | -37% | -58% | 93 | -14% | -61% | 12% of 551 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1696 | 1664 | -11% | -1% | 1469 | -19% | -4% | 410 | -8% | -2% | 9% of 1666 | +62066% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 562 | 554 | -3% | -0% | 498 | -14% | -1% | 159 | +3% | +0% | 11% of 554 | +183025% |
| pass | 1134 | 1110 | -15% | -3% | 971 | -21% | -8% | 251 | -14% | -7% | 7% of 1112 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 675 | 660 | -25% | -48% | 543 | -39% | -60% | 107 | -19% | -62% | 13% of 661 | +66% |
| yes | 1021 | 1004 | -2% | -0% | 926 | -7% | -1% | 303 | -4% | +0% | 5% of 1005 | +98423% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 675 | 660 | -22% | -44% | 548 | -38% | -58% | 113 | -18% | -61% | 16% of 662 | +65% |
| yes | 1021 | 1004 | -5% | -0% | 921 | -7% | -1% | 297 | -4% | +0% | 4% of 1004 | +98958% |
