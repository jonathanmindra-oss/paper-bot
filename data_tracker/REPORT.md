# Coin tracker

Updated 2026-12-02 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2467 (each once, at first sight)
- Scam filter: 1714 pass, 753 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 290 | 282 | -20% | -26% | 254 | -41% | -51% | 138 | -51% | -68% | 30% of 284 | +61% |
| jup_trend | 1357 | 1346 | -7% | -0% | 1243 | -12% | -1% | 987 | -8% | -0% | 6% of 1346 | +73328% |
| soltracker | 892 | 873 | -16% | -46% | 783 | -34% | -58% | 518 | -40% | -61% | 12% of 873 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2467 | 2432 | -11% | -2% | 2220 | -22% | -9% | 1608 | -21% | -11% | 10% of 2434 | +41088% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 753 | 744 | -1% | -0% | 700 | -15% | -2% | 538 | -16% | -2% | 13% of 744 | +130226% |
| pass | 1714 | 1688 | -15% | -6% | 1520 | -25% | -16% | 1070 | -23% | -20% | 9% of 1690 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1110 | 1085 | -19% | -48% | 976 | -37% | -60% | 618 | -43% | -63% | 14% of 1086 | +72% |
| yes | 1357 | 1347 | -5% | -0% | 1244 | -10% | -1% | 990 | -7% | -0% | 7% of 1348 | +73268% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1110 | 1086 | -16% | -43% | 977 | -34% | -57% | 621 | -41% | -62% | 16% of 1088 | +71% |
| yes | 1357 | 1346 | -7% | -0% | 1243 | -12% | -1% | 987 | -8% | -0% | 6% of 1346 | +73328% |
