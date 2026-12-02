# Coin tracker

Updated 2026-12-02 05:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2556 (each once, at first sight)
- Scam filter: 1775 pass, 781 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 310 | 300 | -22% | -29% | 272 | -41% | -53% | 149 | -51% | -68% | 29% of 302 | +60% |
| jup_trend | 1397 | 1387 | -7% | -0% | 1299 | -13% | -2% | 1021 | -9% | -0% | 6% of 1387 | +70168% |
| soltracker | 922 | 915 | -14% | -46% | 828 | -35% | -59% | 556 | -41% | -62% | 12% of 915 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2556 | 2530 | -10% | -3% | 2334 | -23% | -10% | 1689 | -22% | -12% | 11% of 2532 | +39082% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 781 | 771 | -3% | -0% | 722 | -16% | -2% | 560 | -17% | -2% | 13% of 771 | +126259% |
| pass | 1775 | 1759 | -14% | -6% | 1612 | -26% | -18% | 1129 | -25% | -24% | 9% of 1761 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1150 | 1140 | -18% | -49% | 1035 | -38% | -60% | 669 | -44% | -64% | 14% of 1141 | +69% |
| yes | 1406 | 1390 | -5% | -0% | 1299 | -11% | -1% | 1020 | -7% | -0% | 7% of 1391 | +70167% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1159 | 1143 | -14% | -44% | 1035 | -35% | -58% | 668 | -42% | -62% | 16% of 1145 | +68% |
| yes | 1397 | 1387 | -7% | -0% | 1299 | -13% | -2% | 1021 | -9% | -0% | 6% of 1387 | +70168% |
