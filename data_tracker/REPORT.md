# Coin tracker

Updated 2026-12-01 03:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1626 (each once, at first sight)
- Scam filter: 1086 pass, 540 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 142 | 138 | -25% | -34% | 116 | -47% | -58% | 0 | - | - | 31% of 140 | +47% |
| jup_trend | 989 | 978 | -5% | -0% | 891 | -6% | -1% | 0 | - | - | 4% of 978 | +102288% |
| soltracker | 530 | 500 | -21% | -44% | 404 | -35% | -59% | 0 | - | - | 12% of 500 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1626 | 1581 | -11% | -1% | 1387 | -17% | -3% | 0 | - | - | 8% of 1583 | +65733% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 540 | 530 | -2% | -0% | 474 | -12% | -1% | 0 | - | - | 11% of 530 | +192290% |
| pass | 1086 | 1051 | -15% | -3% | 913 | -19% | -6% | 0 | - | - | 7% of 1053 | +29% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 632 | 598 | -25% | -47% | 484 | -37% | -60% | 0 | - | - | 13% of 599 | +69% |
| yes | 994 | 983 | -2% | -0% | 903 | -6% | -1% | 0 | - | - | 5% of 984 | +100929% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 637 | 603 | -22% | -43% | 496 | -37% | -58% | 0 | - | - | 16% of 605 | +67% |
| yes | 989 | 978 | -5% | -0% | 891 | -6% | -1% | 0 | - | - | 4% of 978 | +102288% |
