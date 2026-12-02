# Coin tracker

Updated 2026-12-02 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2465 (each once, at first sight)
- Scam filter: 1712 pass, 753 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 289 | 279 | -20% | -25% | 249 | -40% | -51% | 138 | -51% | -68% | 29% of 281 | +63% |
| jup_trend | 1356 | 1341 | -7% | -0% | 1241 | -12% | -1% | 981 | -8% | -0% | 6% of 1341 | +73446% |
| soltracker | 892 | 873 | -16% | -46% | 783 | -34% | -58% | 518 | -40% | -61% | 12% of 873 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2465 | 2425 | -11% | -2% | 2214 | -21% | -9% | 1602 | -21% | -10% | 10% of 2427 | +41200% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 753 | 744 | -1% | -0% | 698 | -15% | -2% | 536 | -15% | -2% | 13% of 744 | +130599% |
| pass | 1712 | 1681 | -15% | -6% | 1516 | -24% | -16% | 1066 | -23% | -20% | 9% of 1683 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1109 | 1082 | -19% | -48% | 973 | -37% | -60% | 616 | -43% | -63% | 14% of 1083 | +72% |
| yes | 1356 | 1343 | -5% | -0% | 1241 | -10% | -1% | 986 | -7% | -0% | 7% of 1344 | +73445% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1109 | 1084 | -16% | -43% | 973 | -34% | -57% | 621 | -41% | -62% | 15% of 1086 | +71% |
| yes | 1356 | 1341 | -7% | -0% | 1241 | -12% | -1% | 981 | -8% | -0% | 6% of 1341 | +73446% |
