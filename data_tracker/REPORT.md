# Coin tracker

Updated 2026-12-01 07:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1785 (each once, at first sight)
- Scam filter: 1195 pass, 590 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 169 | 159 | -25% | -33% | 138 | -47% | -61% | 42 | -43% | -62% | 30% of 161 | +56% |
| jup_trend | 1065 | 1055 | -4% | -0% | 971 | -8% | -1% | 435 | -4% | +0% | 4% of 1055 | +93864% |
| soltracker | 588 | 576 | -20% | -45% | 500 | -33% | -58% | 132 | -18% | -61% | 12% of 576 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1785 | 1753 | -11% | -1% | 1574 | -18% | -5% | 601 | -9% | -2% | 9% of 1755 | +57930% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 590 | 577 | -3% | -0% | 525 | -13% | -1% | 222 | -3% | -0% | 11% of 577 | +173616% |
| pass | 1195 | 1176 | -15% | -3% | 1049 | -21% | -9% | 379 | -13% | -8% | 7% of 1178 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 719 | 701 | -23% | -47% | 597 | -36% | -60% | 155 | -23% | -62% | 14% of 702 | +67% |
| yes | 1066 | 1052 | -2% | -0% | 977 | -7% | -1% | 446 | -5% | +0% | 5% of 1053 | +93287% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 720 | 698 | -21% | -44% | 603 | -35% | -58% | 166 | -23% | -61% | 16% of 700 | +66% |
| yes | 1065 | 1055 | -4% | -0% | 971 | -8% | -1% | 435 | -4% | +0% | 4% of 1055 | +93864% |
