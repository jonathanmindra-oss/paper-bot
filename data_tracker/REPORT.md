# Coin tracker

Updated 2026-12-01 18:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2150 (each once, at first sight)
- Scam filter: 1466 pass, 684 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 238 | 229 | -23% | -25% | 196 | -47% | -57% | 102 | -51% | -68% | 29% of 231 | +54% |
| jup_trend | 1217 | 1198 | -6% | -0% | 1102 | -9% | -1% | 814 | -4% | +0% | 5% of 1198 | +82708% |
| soltracker | 754 | 740 | -23% | -46% | 648 | -36% | -59% | 356 | -35% | -61% | 12% of 740 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2150 | 2108 | -13% | -2% | 1905 | -21% | -7% | 1254 | -16% | -6% | 10% of 2110 | +47874% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 684 | 673 | -5% | -0% | 629 | -15% | -1% | 438 | -12% | -1% | 12% of 673 | +144920% |
| pass | 1466 | 1435 | -16% | -5% | 1276 | -24% | -12% | 816 | -19% | -12% | 8% of 1437 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 931 | 909 | -25% | -47% | 798 | -39% | -61% | 422 | -38% | -63% | 14% of 910 | +71% |
| yes | 1219 | 1199 | -4% | -0% | 1107 | -8% | -1% | 832 | -5% | +0% | 6% of 1200 | +82334% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 933 | 910 | -22% | -43% | 803 | -37% | -59% | 440 | -38% | -62% | 15% of 912 | +68% |
| yes | 1217 | 1198 | -6% | -0% | 1102 | -9% | -1% | 814 | -4% | +0% | 5% of 1198 | +82708% |
