# Coin tracker

Updated 2026-12-01 00:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1510 (each once, at first sight)
- Scam filter: 1005 pass, 505 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 132 | 129 | -27% | -25% | 98 | -47% | -53% | 0 | - | - | 27% of 131 | +46% |
| jup_trend | 936 | 920 | -3% | -0% | 797 | -4% | -1% | 0 | - | - | 3% of 920 | +114350% |
| soltracker | 477 | 454 | -19% | -43% | 347 | -34% | -59% | 0 | - | - | 11% of 454 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1510 | 1468 | -10% | -1% | 1224 | -15% | -3% | 0 | - | - | 7% of 1470 | +74482% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 505 | 497 | -2% | -0% | 424 | -11% | -1% | 0 | - | - | 10% of 497 | +214964% |
| pass | 1005 | 971 | -14% | -2% | 800 | -17% | -6% | 0 | - | - | 6% of 973 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 568 | 543 | -23% | -45% | 411 | -36% | -60% | 0 | - | - | 12% of 544 | +71% |
| yes | 942 | 925 | -2% | -0% | 813 | -5% | -1% | 0 | - | - | 5% of 926 | +112100% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 574 | 548 | -21% | -41% | 427 | -36% | -59% | 0 | - | - | 15% of 550 | +69% |
| yes | 936 | 920 | -3% | -0% | 797 | -4% | -1% | 0 | - | - | 3% of 920 | +114350% |
