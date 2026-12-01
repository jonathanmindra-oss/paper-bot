# Coin tracker

Updated 2026-12-01 15:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2036 (each once, at first sight)
- Scam filter: 1381 pass, 655 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 219 | 210 | -26% | -29% | 180 | -47% | -58% | 91 | -52% | -68% | 29% of 212 | +56% |
| jup_trend | 1169 | 1157 | -5% | -0% | 1079 | -8% | -1% | 756 | -3% | +0% | 5% of 1157 | +84471% |
| soltracker | 704 | 684 | -22% | -47% | 613 | -34% | -59% | 292 | -34% | -61% | 12% of 684 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2036 | 1999 | -12% | -2% | 1833 | -20% | -6% | 1126 | -15% | -5% | 9% of 2001 | +49753% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 655 | 644 | -5% | -0% | 607 | -15% | -1% | 397 | -11% | -1% | 12% of 644 | +150171% |
| pass | 1381 | 1355 | -16% | -4% | 1226 | -22% | -11% | 729 | -16% | -9% | 8% of 1357 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 864 | 840 | -25% | -49% | 748 | -38% | -60% | 349 | -37% | -62% | 14% of 841 | +73% |
| yes | 1172 | 1159 | -3% | -0% | 1085 | -7% | -1% | 777 | -5% | +0% | 6% of 1160 | +84003% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 867 | 842 | -22% | -44% | 754 | -36% | -59% | 370 | -38% | -62% | 16% of 844 | +70% |
| yes | 1169 | 1157 | -5% | -0% | 1079 | -8% | -1% | 756 | -3% | +0% | 5% of 1157 | +84471% |
