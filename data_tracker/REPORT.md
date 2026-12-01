# Coin tracker

Updated 2026-12-01 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1516 (each once, at first sight)
- Scam filter: 1010 pass, 506 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 132 | 129 | -27% | -25% | 100 | -45% | -51% | 0 | - | - | 27% of 131 | +46% |
| jup_trend | 942 | 920 | -3% | -0% | 803 | -4% | -1% | 0 | - | - | 3% of 920 | +113496% |
| soltracker | 477 | 454 | -19% | -43% | 347 | -34% | -59% | 0 | - | - | 11% of 454 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1516 | 1468 | -10% | -1% | 1232 | -15% | -3% | 0 | - | - | 7% of 1470 | +73999% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 506 | 497 | -2% | -0% | 429 | -11% | -1% | 0 | - | - | 10% of 497 | +212459% |
| pass | 1010 | 971 | -14% | -2% | 803 | -17% | -6% | 0 | - | - | 6% of 973 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 568 | 543 | -23% | -45% | 413 | -36% | -60% | 0 | - | - | 12% of 544 | +71% |
| yes | 948 | 925 | -2% | -0% | 819 | -5% | -1% | 0 | - | - | 5% of 926 | +111279% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 574 | 548 | -21% | -41% | 429 | -36% | -59% | 0 | - | - | 15% of 550 | +69% |
| yes | 942 | 920 | -3% | -0% | 803 | -4% | -1% | 0 | - | - | 3% of 920 | +113496% |
