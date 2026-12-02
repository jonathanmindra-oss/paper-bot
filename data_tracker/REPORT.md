# Coin tracker

Updated 2026-12-02 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2454 (each once, at first sight)
- Scam filter: 1705 pass, 749 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 288 | 278 | -20% | -25% | 248 | -40% | -51% | 138 | -51% | -68% | 29% of 280 | +62% |
| jup_trend | 1355 | 1336 | -7% | -0% | 1235 | -12% | -1% | 978 | -8% | -0% | 6% of 1336 | +73803% |
| soltracker | 882 | 857 | -15% | -46% | 775 | -35% | -59% | 500 | -39% | -61% | 12% of 857 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2454 | 2404 | -11% | -2% | 2199 | -22% | -9% | 1581 | -20% | -10% | 10% of 2406 | +41480% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 749 | 739 | -1% | -0% | 695 | -15% | -2% | 530 | -15% | -2% | 13% of 739 | +131163% |
| pass | 1705 | 1665 | -15% | -6% | 1504 | -25% | -15% | 1051 | -23% | -19% | 9% of 1667 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1099 | 1067 | -18% | -48% | 965 | -37% | -60% | 598 | -42% | -63% | 14% of 1068 | +71% |
| yes | 1355 | 1337 | -4% | -0% | 1234 | -10% | -1% | 983 | -7% | -0% | 7% of 1338 | +73862% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1099 | 1068 | -15% | -43% | 964 | -35% | -58% | 603 | -41% | -62% | 15% of 1070 | +70% |
| yes | 1355 | 1336 | -7% | -0% | 1235 | -12% | -1% | 978 | -8% | -0% | 6% of 1336 | +73803% |
