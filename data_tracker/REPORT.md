# Coin tracker

Updated 2026-12-01 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1730 (each once, at first sight)
- Scam filter: 1160 pass, 570 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 156 | 149 | -25% | -33% | 130 | -47% | -55% | 31 | -39% | -63% | 30% of 151 | +50% |
| jup_trend | 1043 | 1021 | -5% | -0% | 942 | -7% | -1% | 372 | -4% | +0% | 4% of 1021 | +96752% |
| soltracker | 568 | 556 | -21% | -45% | 477 | -31% | -58% | 106 | -10% | -61% | 12% of 556 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1730 | 1689 | -11% | -1% | 1514 | -17% | -4% | 504 | -7% | -2% | 9% of 1691 | +60224% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 570 | 560 | -4% | -0% | 506 | -12% | -1% | 186 | -0% | +0% | 11% of 560 | +180134% |
| pass | 1160 | 1129 | -15% | -3% | 1008 | -20% | -8% | 318 | -10% | -6% | 7% of 1131 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 688 | 669 | -25% | -49% | 567 | -34% | -60% | 125 | -16% | -62% | 13% of 670 | +67% |
| yes | 1042 | 1020 | -2% | -0% | 947 | -7% | -1% | 379 | -4% | +0% | 5% of 1021 | +96241% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 687 | 668 | -22% | -44% | 572 | -34% | -58% | 132 | -15% | -61% | 16% of 670 | +66% |
| yes | 1043 | 1021 | -5% | -0% | 942 | -7% | -1% | 372 | -4% | +0% | 4% of 1021 | +96752% |
