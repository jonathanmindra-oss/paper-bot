# Coin tracker

Updated 2026-12-01 08:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1786 (each once, at first sight)
- Scam filter: 1196 pass, 590 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 169 | 159 | -25% | -33% | 138 | -47% | -61% | 42 | -43% | -62% | 30% of 161 | +56% |
| jup_trend | 1066 | 1055 | -4% | -0% | 978 | -8% | -1% | 442 | -4% | +0% | 4% of 1055 | +93192% |
| soltracker | 588 | 576 | -20% | -45% | 500 | -33% | -58% | 132 | -18% | -61% | 12% of 576 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1786 | 1753 | -11% | -1% | 1581 | -18% | -5% | 608 | -9% | -3% | 9% of 1755 | +57673% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 590 | 577 | -3% | -0% | 530 | -13% | -1% | 222 | -3% | -0% | 11% of 577 | +171979% |
| pass | 1196 | 1176 | -15% | -3% | 1051 | -21% | -9% | 386 | -13% | -8% | 7% of 1178 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 719 | 701 | -23% | -47% | 598 | -36% | -60% | 155 | -23% | -62% | 14% of 702 | +66% |
| yes | 1067 | 1052 | -2% | -0% | 983 | -7% | -1% | 453 | -5% | +0% | 5% of 1053 | +92718% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 720 | 698 | -21% | -44% | 603 | -35% | -58% | 166 | -23% | -61% | 16% of 700 | +66% |
| yes | 1066 | 1055 | -4% | -0% | 978 | -8% | -1% | 442 | -4% | +0% | 4% of 1055 | +93192% |
