# Coin tracker

Updated 2026-12-02 04:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2538 (each once, at first sight)
- Scam filter: 1763 pass, 775 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 303 | 292 | -22% | -31% | 269 | -41% | -51% | 145 | -50% | -68% | 30% of 294 | +61% |
| jup_trend | 1392 | 1370 | -7% | -0% | 1275 | -12% | -1% | 1005 | -8% | -0% | 6% of 1370 | +71488% |
| soltracker | 915 | 908 | -14% | -46% | 820 | -35% | -59% | 551 | -41% | -62% | 12% of 908 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2538 | 2498 | -10% | -3% | 2300 | -22% | -10% | 1665 | -22% | -12% | 10% of 2500 | +39660% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 775 | 762 | -2% | -0% | 720 | -16% | -2% | 554 | -16% | -2% | 13% of 762 | +126609% |
| pass | 1763 | 1736 | -14% | -6% | 1580 | -25% | -18% | 1111 | -25% | -24% | 9% of 1738 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1141 | 1128 | -18% | -49% | 1021 | -37% | -60% | 660 | -44% | -64% | 14% of 1129 | +70% |
| yes | 1397 | 1370 | -5% | -0% | 1279 | -10% | -1% | 1005 | -7% | -0% | 8% of 1371 | +71264% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1146 | 1128 | -14% | -44% | 1025 | -35% | -58% | 660 | -42% | -62% | 15% of 1130 | +69% |
| yes | 1392 | 1370 | -7% | -0% | 1275 | -12% | -1% | 1005 | -8% | -0% | 6% of 1370 | +71488% |
