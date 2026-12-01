# Coin tracker

Updated 2026-12-01 07:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1755 (each once, at first sight)
- Scam filter: 1178 pass, 577 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 161 | 151 | -25% | -25% | 134 | -47% | -58% | 35 | -40% | -63% | 29% of 153 | +54% |
| jup_trend | 1055 | 1028 | -5% | -0% | 961 | -8% | -1% | 387 | -4% | +0% | 4% of 1028 | +94840% |
| soltracker | 576 | 561 | -22% | -45% | 485 | -32% | -58% | 115 | -14% | -62% | 12% of 561 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1755 | 1703 | -12% | -1% | 1545 | -18% | -4% | 531 | -8% | -2% | 9% of 1705 | +59016% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 577 | 564 | -4% | -0% | 515 | -12% | -1% | 197 | -2% | -0% | 11% of 564 | +176986% |
| pass | 1178 | 1139 | -15% | -3% | 1030 | -20% | -8% | 334 | -12% | -7% | 7% of 1141 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 702 | 675 | -25% | -49% | 579 | -35% | -60% | 136 | -20% | -63% | 13% of 676 | +66% |
| yes | 1053 | 1028 | -2% | -0% | 966 | -7% | -1% | 395 | -4% | +0% | 5% of 1029 | +94349% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 700 | 675 | -22% | -44% | 584 | -34% | -58% | 144 | -19% | -62% | 16% of 677 | +66% |
| yes | 1055 | 1028 | -5% | -0% | 961 | -8% | -1% | 387 | -4% | +0% | 4% of 1028 | +94840% |
