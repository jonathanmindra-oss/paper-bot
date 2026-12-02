# Coin tracker

Updated 2026-12-02 04:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2533 (each once, at first sight)
- Scam filter: 1762 pass, 771 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 302 | 292 | -22% | -31% | 269 | -41% | -51% | 145 | -50% | -68% | 30% of 294 | +61% |
| jup_trend | 1388 | 1364 | -7% | -0% | 1273 | -12% | -1% | 1003 | -9% | -0% | 6% of 1364 | +71600% |
| soltracker | 915 | 900 | -16% | -46% | 815 | -35% | -59% | 551 | -41% | -62% | 12% of 900 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2533 | 2484 | -11% | -3% | 2293 | -22% | -10% | 1663 | -22% | -12% | 10% of 2486 | +39781% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 771 | 758 | -2% | -0% | 718 | -16% | -2% | 553 | -16% | -2% | 13% of 758 | +126962% |
| pass | 1762 | 1726 | -15% | -6% | 1575 | -25% | -18% | 1110 | -25% | -24% | 9% of 1728 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1141 | 1120 | -19% | -49% | 1016 | -37% | -60% | 660 | -44% | -64% | 14% of 1121 | +70% |
| yes | 1392 | 1364 | -5% | -0% | 1277 | -10% | -1% | 1003 | -7% | -0% | 8% of 1365 | +71376% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1145 | 1120 | -16% | -44% | 1020 | -35% | -58% | 660 | -42% | -62% | 15% of 1122 | +69% |
| yes | 1388 | 1364 | -7% | -0% | 1273 | -12% | -1% | 1003 | -9% | -0% | 6% of 1364 | +71600% |
