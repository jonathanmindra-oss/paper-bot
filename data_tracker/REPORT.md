# Coin tracker

Updated 2026-12-02 04:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2536 (each once, at first sight)
- Scam filter: 1763 pass, 773 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 303 | 292 | -22% | -31% | 269 | -41% | -51% | 145 | -50% | -68% | 30% of 294 | +61% |
| jup_trend | 1390 | 1368 | -7% | -0% | 1273 | -12% | -1% | 1004 | -9% | -0% | 6% of 1368 | +71600% |
| soltracker | 915 | 900 | -16% | -46% | 815 | -35% | -59% | 551 | -41% | -62% | 12% of 900 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2536 | 2488 | -11% | -3% | 2293 | -22% | -10% | 1664 | -22% | -12% | 10% of 2490 | +39781% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 773 | 758 | -2% | -0% | 718 | -16% | -2% | 554 | -16% | -2% | 13% of 758 | +126962% |
| pass | 1763 | 1730 | -15% | -6% | 1575 | -25% | -18% | 1110 | -25% | -24% | 9% of 1732 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1141 | 1120 | -19% | -49% | 1016 | -37% | -60% | 660 | -44% | -64% | 14% of 1121 | +70% |
| yes | 1395 | 1368 | -5% | -0% | 1277 | -10% | -1% | 1004 | -7% | -0% | 8% of 1369 | +71376% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1146 | 1120 | -16% | -44% | 1020 | -35% | -58% | 660 | -42% | -62% | 15% of 1122 | +69% |
| yes | 1390 | 1368 | -7% | -0% | 1273 | -12% | -1% | 1004 | -9% | -0% | 6% of 1368 | +71600% |
