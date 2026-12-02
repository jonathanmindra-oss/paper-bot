# Coin tracker

Updated 2026-12-02 01:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2434 (each once, at first sight)
- Scam filter: 1690 pass, 744 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 284 | 276 | -20% | -25% | 246 | -42% | -51% | 137 | -51% | -68% | 29% of 278 | +58% |
| jup_trend | 1346 | 1333 | -7% | -0% | 1228 | -11% | -1% | 968 | -8% | -0% | 6% of 1333 | +74223% |
| soltracker | 873 | 845 | -15% | -46% | 764 | -34% | -59% | 495 | -39% | -61% | 11% of 845 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2434 | 2388 | -11% | -2% | 2179 | -22% | -9% | 1565 | -20% | -10% | 10% of 2390 | +41859% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 744 | 734 | -1% | -0% | 691 | -16% | -2% | 524 | -15% | -2% | 12% of 734 | +131921% |
| pass | 1690 | 1654 | -15% | -6% | 1488 | -24% | -15% | 1041 | -23% | -19% | 9% of 1656 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1086 | 1053 | -18% | -48% | 951 | -37% | -60% | 591 | -42% | -63% | 14% of 1054 | +70% |
| yes | 1348 | 1335 | -4% | -0% | 1228 | -9% | -1% | 974 | -7% | -0% | 7% of 1336 | +74222% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1088 | 1055 | -15% | -43% | 951 | -35% | -58% | 597 | -40% | -62% | 15% of 1057 | +69% |
| yes | 1346 | 1333 | -7% | -0% | 1228 | -11% | -1% | 968 | -8% | -0% | 6% of 1333 | +74223% |
