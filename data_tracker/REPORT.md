# Coin tracker

Updated 2026-12-01 03:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1632 (each once, at first sight)
- Scam filter: 1091 pass, 541 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 142 | 138 | -25% | -34% | 116 | -47% | -58% | 0 | - | - | 31% of 140 | +47% |
| jup_trend | 989 | 979 | -4% | -0% | 893 | -6% | -1% | 0 | - | - | 4% of 979 | +102059% |
| soltracker | 536 | 518 | -20% | -45% | 404 | -35% | -59% | 0 | - | - | 12% of 518 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1632 | 1600 | -11% | -1% | 1389 | -17% | -3% | 0 | - | - | 8% of 1602 | +65639% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 541 | 534 | -3% | -0% | 475 | -12% | -1% | 0 | - | - | 11% of 534 | +191886% |
| pass | 1091 | 1066 | -15% | -3% | 914 | -19% | -6% | 0 | - | - | 7% of 1068 | +29% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 638 | 616 | -24% | -48% | 484 | -37% | -60% | 0 | - | - | 13% of 617 | +69% |
| yes | 994 | 984 | -2% | -0% | 905 | -6% | -1% | 0 | - | - | 5% of 985 | +100706% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 643 | 621 | -21% | -44% | 496 | -37% | -58% | 0 | - | - | 16% of 623 | +67% |
| yes | 989 | 979 | -4% | -0% | 893 | -6% | -1% | 0 | - | - | 4% of 979 | +102059% |
