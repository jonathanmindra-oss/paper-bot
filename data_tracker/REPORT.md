# Coin tracker

Updated 2026-12-01 00:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1508 (each once, at first sight)
- Scam filter: 1003 pass, 505 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 132 | 129 | -27% | -25% | 98 | -47% | -53% | 0 | - | - | 27% of 131 | +46% |
| jup_trend | 934 | 919 | -3% | -0% | 796 | -4% | -1% | 0 | - | - | 3% of 919 | +114494% |
| soltracker | 477 | 454 | -19% | -43% | 347 | -34% | -59% | 0 | - | - | 11% of 454 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1508 | 1467 | -10% | -1% | 1223 | -15% | -3% | 0 | - | - | 7% of 1469 | +74543% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 505 | 496 | -2% | -0% | 423 | -11% | -1% | 0 | - | - | 10% of 496 | +215472% |
| pass | 1003 | 971 | -14% | -2% | 800 | -17% | -6% | 0 | - | - | 6% of 973 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 568 | 543 | -23% | -45% | 411 | -36% | -60% | 0 | - | - | 12% of 544 | +71% |
| yes | 940 | 924 | -2% | -0% | 812 | -5% | -1% | 0 | - | - | 5% of 925 | +112238% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 574 | 548 | -21% | -41% | 427 | -36% | -59% | 0 | - | - | 15% of 550 | +69% |
| yes | 934 | 919 | -3% | -0% | 796 | -4% | -1% | 0 | - | - | 3% of 919 | +114494% |
