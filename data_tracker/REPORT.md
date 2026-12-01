# Coin tracker

Updated 2026-12-01 01:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1578 (each once, at first sight)
- Scam filter: 1051 pass, 527 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 140 | 133 | -28% | -33% | 111 | -47% | -55% | 0 | - | - | 30% of 135 | +48% |
| jup_trend | 973 | 958 | -4% | -0% | 861 | -5% | -1% | 0 | - | - | 4% of 958 | +105851% |
| soltracker | 500 | 485 | -20% | -44% | 382 | -35% | -58% | 0 | - | - | 12% of 485 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1578 | 1541 | -11% | -1% | 1332 | -16% | -3% | 0 | - | - | 8% of 1543 | +68445% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 527 | 514 | -2% | -0% | 459 | -12% | -1% | 0 | - | - | 11% of 514 | +198573% |
| pass | 1051 | 1027 | -15% | -2% | 873 | -19% | -6% | 0 | - | - | 7% of 1029 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 598 | 578 | -24% | -46% | 454 | -36% | -59% | 0 | - | - | 13% of 579 | +68% |
| yes | 980 | 963 | -3% | -0% | 878 | -6% | -1% | 0 | - | - | 5% of 964 | +103802% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 605 | 583 | -22% | -42% | 471 | -37% | -58% | 0 | - | - | 16% of 585 | +66% |
| yes | 973 | 958 | -4% | -0% | 861 | -5% | -1% | 0 | - | - | 4% of 958 | +105851% |
