# Coin tracker

Updated 2026-12-01 06:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1718 (each once, at first sight)
- Scam filter: 1151 pass, 567 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 153 | 147 | -26% | -34% | 130 | -47% | -55% | 31 | -39% | -63% | 30% of 149 | +50% |
| jup_trend | 1034 | 1018 | -5% | -0% | 934 | -7% | -1% | 363 | -3% | +1% | 4% of 1018 | +97581% |
| soltracker | 568 | 556 | -21% | -45% | 477 | -31% | -58% | 106 | -10% | -61% | 12% of 556 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1718 | 1685 | -11% | -1% | 1506 | -17% | -4% | 495 | -7% | -2% | 8% of 1687 | +60543% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 567 | 559 | -4% | -0% | 505 | -12% | -1% | 184 | -0% | +0% | 11% of 559 | +180490% |
| pass | 1151 | 1126 | -15% | -3% | 1001 | -20% | -8% | 311 | -10% | -6% | 7% of 1128 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 685 | 668 | -25% | -49% | 567 | -34% | -60% | 124 | -16% | -62% | 13% of 669 | +67% |
| yes | 1033 | 1017 | -2% | -0% | 939 | -7% | -1% | 371 | -3% | +1% | 5% of 1018 | +97061% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 684 | 667 | -22% | -44% | 572 | -34% | -58% | 132 | -15% | -61% | 16% of 669 | +66% |
| yes | 1034 | 1018 | -5% | -0% | 934 | -7% | -1% | 363 | -3% | +1% | 4% of 1018 | +97581% |
