# Coin tracker

Updated 2026-12-02 04:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2542 (each once, at first sight)
- Scam filter: 1765 pass, 777 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 303 | 294 | -21% | -29% | 270 | -41% | -52% | 146 | -51% | -68% | 29% of 296 | +61% |
| jup_trend | 1393 | 1376 | -7% | -0% | 1279 | -12% | -1% | 1008 | -8% | -0% | 6% of 1376 | +71265% |
| soltracker | 918 | 908 | -14% | -46% | 820 | -35% | -59% | 551 | -41% | -62% | 12% of 908 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2542 | 2506 | -10% | -3% | 2304 | -22% | -10% | 1669 | -22% | -12% | 10% of 2508 | +39591% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 777 | 764 | -2% | -0% | 720 | -16% | -2% | 555 | -16% | -2% | 13% of 764 | +126609% |
| pass | 1765 | 1742 | -14% | -6% | 1584 | -25% | -18% | 1114 | -25% | -24% | 9% of 1744 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1144 | 1129 | -18% | -49% | 1022 | -37% | -60% | 661 | -44% | -64% | 14% of 1130 | +70% |
| yes | 1398 | 1377 | -4% | -0% | 1282 | -10% | -1% | 1008 | -7% | -0% | 7% of 1378 | +71097% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1149 | 1130 | -14% | -44% | 1025 | -35% | -58% | 661 | -42% | -62% | 15% of 1132 | +69% |
| yes | 1393 | 1376 | -7% | -0% | 1279 | -12% | -1% | 1008 | -8% | -0% | 6% of 1376 | +71265% |
