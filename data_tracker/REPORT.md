# Coin tracker

Updated 2026-11-30 23:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1469 (each once, at first sight)
- Scam filter: 973 pass, 496 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 131 | 122 | -27% | -25% | 93 | -45% | -51% | 0 | - | - | 28% of 124 | +48% |
| jup_trend | 919 | 904 | -3% | -0% | 779 | -3% | -1% | 0 | - | - | 2% of 904 | +116992% |
| soltracker | 454 | 432 | -19% | -43% | 326 | -33% | -59% | 0 | - | - | 11% of 432 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1469 | 1426 | -9% | -1% | 1183 | -14% | -3% | 0 | - | - | 7% of 1428 | +77063% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 496 | 486 | -1% | -0% | 410 | -10% | -1% | 0 | - | - | 10% of 486 | +222302% |
| pass | 973 | 940 | -13% | -2% | 773 | -17% | -5% | 0 | - | - | 6% of 942 | +28% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 544 | 515 | -22% | -45% | 385 | -35% | -60% | 0 | - | - | 12% of 516 | +73% |
| yes | 925 | 911 | -2% | -0% | 798 | -5% | -1% | 0 | - | - | 4% of 912 | +114207% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 550 | 522 | -20% | -40% | 404 | -36% | -59% | 0 | - | - | 15% of 524 | +70% |
| yes | 919 | 904 | -3% | -0% | 779 | -3% | -1% | 0 | - | - | 2% of 904 | +116992% |
