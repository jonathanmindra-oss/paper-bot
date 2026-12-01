# Coin tracker

Updated 2026-12-01 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1504 (each once, at first sight)
- Scam filter: 999 pass, 505 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 132 | 129 | -27% | -25% | 97 | -46% | -51% | 0 | - | - | 27% of 131 | +46% |
| jup_trend | 930 | 917 | -3% | -0% | 794 | -4% | -1% | 0 | - | - | 3% of 917 | +114782% |
| soltracker | 477 | 454 | -19% | -43% | 338 | -34% | -59% | 0 | - | - | 11% of 454 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1504 | 1465 | -10% | -1% | 1213 | -15% | -3% | 0 | - | - | 7% of 1467 | +75157% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 505 | 496 | -2% | -0% | 419 | -11% | -1% | 0 | - | - | 9% of 496 | +217528% |
| pass | 999 | 969 | -14% | -2% | 794 | -17% | -6% | 0 | - | - | 6% of 971 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 568 | 542 | -23% | -45% | 402 | -36% | -60% | 0 | - | - | 12% of 543 | +70% |
| yes | 936 | 923 | -2% | -0% | 811 | -5% | -1% | 0 | - | - | 5% of 924 | +112376% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 574 | 548 | -21% | -41% | 419 | -37% | -59% | 0 | - | - | 14% of 550 | +68% |
| yes | 930 | 917 | -3% | -0% | 794 | -4% | -1% | 0 | - | - | 3% of 917 | +114782% |
