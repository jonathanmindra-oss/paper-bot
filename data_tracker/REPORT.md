# Coin tracker

Updated 2026-12-01 06:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1738 (each once, at first sight)
- Scam filter: 1165 pass, 573 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 157 | 149 | -25% | -33% | 131 | -47% | -55% | 32 | -38% | -63% | 30% of 151 | +49% |
| jup_trend | 1050 | 1021 | -5% | -0% | 949 | -8% | -1% | 381 | -4% | +0% | 4% of 1021 | +96039% |
| soltracker | 568 | 561 | -22% | -45% | 477 | -31% | -58% | 106 | -10% | -61% | 12% of 561 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1738 | 1694 | -12% | -1% | 1522 | -17% | -4% | 513 | -7% | -2% | 9% of 1696 | +59907% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 573 | 562 | -4% | -0% | 508 | -12% | -1% | 191 | -0% | +0% | 11% of 562 | +179425% |
| pass | 1165 | 1132 | -15% | -3% | 1014 | -20% | -8% | 322 | -11% | -6% | 7% of 1134 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 690 | 674 | -25% | -49% | 568 | -35% | -60% | 125 | -16% | -62% | 13% of 675 | +67% |
| yes | 1048 | 1020 | -2% | -0% | 954 | -7% | -1% | 388 | -4% | +0% | 5% of 1021 | +95535% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 688 | 673 | -22% | -44% | 573 | -34% | -58% | 132 | -15% | -61% | 16% of 675 | +66% |
| yes | 1050 | 1021 | -5% | -0% | 949 | -8% | -1% | 381 | -4% | +0% | 4% of 1021 | +96039% |
