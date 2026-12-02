# Coin tracker

Updated 2026-12-02 05:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2555 (each once, at first sight)
- Scam filter: 1774 pass, 781 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 309 | 299 | -22% | -30% | 272 | -41% | -53% | 147 | -51% | -68% | 29% of 301 | +60% |
| jup_trend | 1397 | 1385 | -7% | -0% | 1299 | -13% | -2% | 1018 | -9% | -0% | 6% of 1385 | +70168% |
| soltracker | 922 | 915 | -14% | -46% | 828 | -35% | -59% | 556 | -41% | -62% | 12% of 915 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2555 | 2527 | -10% | -3% | 2334 | -23% | -10% | 1685 | -22% | -12% | 11% of 2529 | +39082% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 781 | 770 | -3% | -0% | 722 | -16% | -2% | 559 | -17% | -2% | 13% of 770 | +126259% |
| pass | 1774 | 1757 | -14% | -6% | 1612 | -26% | -18% | 1126 | -25% | -23% | 9% of 1759 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1150 | 1140 | -18% | -49% | 1035 | -38% | -60% | 668 | -44% | -64% | 14% of 1141 | +69% |
| yes | 1405 | 1387 | -4% | -0% | 1299 | -11% | -1% | 1017 | -7% | -0% | 7% of 1388 | +70167% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1158 | 1142 | -14% | -44% | 1035 | -35% | -58% | 667 | -42% | -62% | 16% of 1144 | +68% |
| yes | 1397 | 1385 | -7% | -0% | 1299 | -13% | -2% | 1018 | -9% | -0% | 6% of 1385 | +70168% |
