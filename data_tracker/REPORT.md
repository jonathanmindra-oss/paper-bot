# Coin tracker

Updated 2026-11-30 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1491 (each once, at first sight)
- Scam filter: 990 pass, 501 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 131 | 129 | -27% | -25% | 96 | -46% | -51% | 0 | - | - | 27% of 131 | +47% |
| jup_trend | 929 | 915 | -3% | -0% | 792 | -4% | -1% | 0 | - | - | 3% of 915 | +115072% |
| soltracker | 466 | 442 | -19% | -43% | 338 | -34% | -59% | 0 | - | - | 11% of 442 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1491 | 1451 | -10% | -1% | 1211 | -15% | -3% | 0 | - | - | 7% of 1453 | +75281% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 501 | 492 | -1% | -0% | 419 | -11% | -1% | 0 | - | - | 10% of 492 | +217528% |
| pass | 990 | 959 | -14% | -2% | 792 | -17% | -6% | 0 | - | - | 6% of 961 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 557 | 530 | -23% | -45% | 402 | -36% | -60% | 0 | - | - | 12% of 531 | +70% |
| yes | 934 | 921 | -2% | -0% | 809 | -5% | -1% | 0 | - | - | 5% of 922 | +112654% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 562 | 536 | -20% | -40% | 419 | -37% | -59% | 0 | - | - | 15% of 538 | +68% |
| yes | 929 | 915 | -3% | -0% | 792 | -4% | -1% | 0 | - | - | 3% of 915 | +115072% |
