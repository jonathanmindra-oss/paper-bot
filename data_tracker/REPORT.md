# Coin tracker

Updated 2026-12-02 02:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2466 (each once, at first sight)
- Scam filter: 1713 pass, 753 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 289 | 279 | -20% | -25% | 251 | -40% | -51% | 138 | -51% | -68% | 29% of 281 | +62% |
| jup_trend | 1357 | 1341 | -7% | -0% | 1242 | -12% | -1% | 985 | -8% | -0% | 6% of 1341 | +73387% |
| soltracker | 892 | 873 | -16% | -46% | 783 | -34% | -58% | 518 | -40% | -61% | 12% of 873 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2466 | 2425 | -11% | -2% | 2216 | -22% | -9% | 1606 | -21% | -10% | 10% of 2427 | +41162% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 753 | 744 | -1% | -0% | 698 | -15% | -2% | 537 | -15% | -2% | 13% of 744 | +130599% |
| pass | 1713 | 1681 | -15% | -6% | 1518 | -25% | -16% | 1069 | -23% | -20% | 9% of 1683 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1109 | 1082 | -19% | -48% | 974 | -37% | -60% | 617 | -43% | -63% | 14% of 1083 | +72% |
| yes | 1357 | 1343 | -5% | -0% | 1242 | -10% | -1% | 989 | -7% | -0% | 7% of 1344 | +73386% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1109 | 1084 | -16% | -43% | 974 | -34% | -57% | 621 | -41% | -62% | 15% of 1086 | +71% |
| yes | 1357 | 1341 | -7% | -0% | 1242 | -12% | -1% | 985 | -8% | -0% | 6% of 1341 | +73387% |
