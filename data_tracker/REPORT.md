# Coin tracker

Updated 2026-12-02 04:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2532 (each once, at first sight)
- Scam filter: 1761 pass, 771 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 302 | 292 | -22% | -31% | 269 | -41% | -51% | 145 | -50% | -68% | 30% of 294 | +61% |
| jup_trend | 1387 | 1364 | -7% | -0% | 1269 | -12% | -1% | 1001 | -8% | -0% | 6% of 1364 | +71826% |
| soltracker | 915 | 900 | -16% | -46% | 815 | -35% | -59% | 545 | -41% | -62% | 12% of 900 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2532 | 2484 | -11% | -3% | 2289 | -22% | -10% | 1656 | -22% | -11% | 10% of 2486 | +39850% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 771 | 758 | -2% | -0% | 717 | -16% | -2% | 550 | -16% | -2% | 13% of 758 | +127139% |
| pass | 1761 | 1726 | -15% | -6% | 1572 | -25% | -18% | 1106 | -24% | -23% | 9% of 1728 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1141 | 1120 | -19% | -49% | 1015 | -37% | -60% | 654 | -44% | -63% | 14% of 1121 | +70% |
| yes | 1391 | 1364 | -5% | -0% | 1274 | -10% | -1% | 1002 | -7% | -0% | 8% of 1365 | +71544% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1145 | 1120 | -16% | -44% | 1020 | -35% | -58% | 655 | -42% | -62% | 15% of 1122 | +69% |
| yes | 1387 | 1364 | -7% | -0% | 1269 | -12% | -1% | 1001 | -8% | -0% | 6% of 1364 | +71826% |
