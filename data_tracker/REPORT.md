# Coin tracker

Updated 2026-12-01 00:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1524 (each once, at first sight)
- Scam filter: 1016 pass, 508 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 133 | 129 | -27% | -25% | 100 | -45% | -51% | 0 | - | - | 27% of 131 | +46% |
| jup_trend | 949 | 921 | -4% | -0% | 806 | -4% | -1% | 0 | - | - | 3% of 921 | +113073% |
| soltracker | 477 | 454 | -19% | -43% | 347 | -34% | -59% | 0 | - | - | 11% of 454 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1524 | 1469 | -10% | -1% | 1235 | -15% | -3% | 0 | - | - | 8% of 1471 | +73819% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 508 | 498 | -2% | -0% | 430 | -11% | -1% | 0 | - | - | 10% of 498 | +211965% |
| pass | 1016 | 971 | -14% | -2% | 805 | -17% | -6% | 0 | - | - | 6% of 973 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 569 | 543 | -23% | -45% | 413 | -36% | -60% | 0 | - | - | 12% of 544 | +71% |
| yes | 955 | 926 | -2% | -0% | 822 | -5% | -1% | 0 | - | - | 5% of 927 | +110873% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 575 | 548 | -21% | -41% | 429 | -36% | -59% | 0 | - | - | 15% of 550 | +69% |
| yes | 949 | 921 | -4% | -0% | 806 | -4% | -1% | 0 | - | - | 3% of 921 | +113073% |
