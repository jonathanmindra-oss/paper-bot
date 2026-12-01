# Coin tracker

Updated 2026-12-01 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1633 (each once, at first sight)
- Scam filter: 1092 pass, 541 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 142 | 138 | -25% | -34% | 118 | -47% | -58% | 0 | - | - | 31% of 140 | +50% |
| jup_trend | 990 | 983 | -4% | -0% | 896 | -6% | -1% | 0 | - | - | 4% of 983 | +101718% |
| soltracker | 536 | 518 | -20% | -45% | 420 | -36% | -59% | 0 | - | - | 12% of 518 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1633 | 1604 | -11% | -1% | 1406 | -17% | -3% | 0 | - | - | 8% of 1606 | +64846% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 541 | 536 | -3% | -0% | 482 | -13% | -1% | 0 | - | - | 11% of 536 | +189099% |
| pass | 1092 | 1068 | -15% | -3% | 924 | -20% | -7% | 0 | - | - | 7% of 1070 | +30% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 638 | 616 | -24% | -48% | 500 | -38% | -60% | 0 | - | - | 13% of 617 | +68% |
| yes | 995 | 988 | -2% | -0% | 906 | -6% | -1% | 0 | - | - | 5% of 989 | +100595% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 643 | 621 | -21% | -44% | 510 | -37% | -58% | 0 | - | - | 16% of 623 | +66% |
| yes | 990 | 983 | -4% | -0% | 896 | -6% | -1% | 0 | - | - | 4% of 983 | +101718% |
