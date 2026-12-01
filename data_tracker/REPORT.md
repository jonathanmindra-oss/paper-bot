# Coin tracker

Updated 2026-12-01 08:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1794 (each once, at first sight)
- Scam filter: 1203 pass, 591 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 169 | 159 | -25% | -33% | 138 | -47% | -61% | 42 | -43% | -62% | 30% of 161 | +56% |
| jup_trend | 1066 | 1058 | -4% | -0% | 979 | -8% | -1% | 444 | -4% | +0% | 4% of 1058 | +93097% |
| soltracker | 596 | 582 | -20% | -45% | 518 | -33% | -59% | 132 | -18% | -61% | 12% of 582 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1794 | 1762 | -11% | -1% | 1600 | -18% | -5% | 610 | -9% | -3% | 9% of 1764 | +56990% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 591 | 580 | -3% | -0% | 534 | -13% | -1% | 222 | -3% | -0% | 11% of 580 | +170693% |
| pass | 1203 | 1182 | -15% | -3% | 1066 | -21% | -9% | 388 | -13% | -8% | 7% of 1184 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 727 | 707 | -23% | -47% | 616 | -36% | -60% | 155 | -23% | -62% | 14% of 708 | +68% |
| yes | 1067 | 1055 | -2% | -0% | 984 | -7% | -1% | 455 | -5% | +0% | 5% of 1056 | +92624% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 728 | 704 | -21% | -44% | 621 | -35% | -58% | 166 | -23% | -61% | 16% of 706 | +68% |
| yes | 1066 | 1058 | -4% | -0% | 979 | -8% | -1% | 444 | -4% | +0% | 4% of 1058 | +93097% |
