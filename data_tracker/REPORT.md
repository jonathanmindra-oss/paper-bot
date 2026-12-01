# Coin tracker

Updated 2026-12-01 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1795 (each once, at first sight)
- Scam filter: 1204 pass, 591 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 169 | 161 | -26% | -34% | 138 | -47% | -61% | 42 | -43% | -62% | 29% of 163 | +56% |
| jup_trend | 1067 | 1059 | -4% | -0% | 981 | -8% | -1% | 455 | -4% | +0% | 4% of 1059 | +92907% |
| soltracker | 596 | 582 | -20% | -45% | 518 | -33% | -59% | 132 | -18% | -61% | 12% of 582 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1795 | 1765 | -11% | -1% | 1602 | -18% | -5% | 621 | -9% | -2% | 9% of 1767 | +56919% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 591 | 582 | -3% | -0% | 536 | -13% | -1% | 225 | -3% | -0% | 11% of 582 | +170056% |
| pass | 1204 | 1183 | -15% | -3% | 1066 | -21% | -9% | 396 | -13% | -7% | 8% of 1185 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 727 | 709 | -24% | -49% | 616 | -36% | -60% | 156 | -23% | -63% | 14% of 710 | +68% |
| yes | 1068 | 1056 | -2% | -0% | 986 | -7% | -1% | 465 | -4% | +0% | 5% of 1057 | +92436% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 728 | 706 | -21% | -44% | 621 | -35% | -58% | 166 | -23% | -61% | 16% of 708 | +68% |
| yes | 1067 | 1059 | -4% | -0% | 981 | -8% | -1% | 455 | -4% | +0% | 4% of 1059 | +92907% |
