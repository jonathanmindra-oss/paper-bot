# Coin tracker

Updated 2026-12-01 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2033 (each once, at first sight)
- Scam filter: 1379 pass, 654 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 219 | 210 | -26% | -29% | 178 | -46% | -57% | 90 | -52% | -68% | 29% of 212 | +56% |
| jup_trend | 1166 | 1155 | -5% | -0% | 1079 | -8% | -1% | 752 | -3% | +0% | 5% of 1155 | +84471% |
| soltracker | 704 | 684 | -22% | -47% | 602 | -34% | -59% | 279 | -34% | -61% | 12% of 684 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2033 | 1997 | -12% | -2% | 1822 | -20% | -6% | 1108 | -14% | -5% | 9% of 1999 | +50053% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 654 | 643 | -5% | -0% | 604 | -15% | -1% | 392 | -11% | -1% | 12% of 643 | +150917% |
| pass | 1379 | 1354 | -16% | -4% | 1218 | -22% | -11% | 716 | -16% | -8% | 8% of 1356 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 863 | 840 | -25% | -49% | 737 | -38% | -60% | 335 | -37% | -62% | 14% of 841 | +73% |
| yes | 1170 | 1157 | -3% | -0% | 1085 | -7% | -1% | 773 | -5% | +0% | 6% of 1158 | +84003% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 867 | 842 | -22% | -44% | 743 | -36% | -59% | 356 | -38% | -62% | 16% of 844 | +71% |
| yes | 1166 | 1155 | -5% | -0% | 1079 | -8% | -1% | 752 | -3% | +0% | 5% of 1155 | +84471% |
