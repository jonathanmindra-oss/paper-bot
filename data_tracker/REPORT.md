# Coin tracker

Updated 2026-12-02 02:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2454 (each once, at first sight)
- Scam filter: 1705 pass, 749 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 288 | 278 | -20% | -25% | 248 | -40% | -51% | 138 | -51% | -68% | 29% of 280 | +62% |
| jup_trend | 1355 | 1338 | -7% | -0% | 1236 | -12% | -1% | 979 | -8% | -0% | 6% of 1338 | +73743% |
| soltracker | 882 | 857 | -15% | -46% | 775 | -35% | -59% | 518 | -40% | -61% | 12% of 857 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2454 | 2406 | -11% | -2% | 2200 | -22% | -9% | 1600 | -21% | -11% | 10% of 2408 | +41461% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 749 | 740 | -1% | -0% | 695 | -15% | -2% | 534 | -16% | -2% | 13% of 740 | +131163% |
| pass | 1705 | 1666 | -15% | -6% | 1505 | -25% | -15% | 1066 | -23% | -20% | 9% of 1668 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1099 | 1067 | -18% | -48% | 965 | -37% | -60% | 616 | -43% | -63% | 14% of 1068 | +71% |
| yes | 1355 | 1339 | -5% | -0% | 1235 | -10% | -1% | 984 | -7% | -0% | 7% of 1340 | +73802% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1099 | 1068 | -15% | -43% | 964 | -35% | -58% | 621 | -41% | -62% | 15% of 1070 | +70% |
| yes | 1355 | 1338 | -7% | -0% | 1236 | -12% | -1% | 979 | -8% | -0% | 6% of 1338 | +73743% |
