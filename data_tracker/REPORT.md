# Coin tracker

Updated 2026-12-01 14:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1999 (each once, at first sight)
- Scam filter: 1356 pass, 643 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 212 | 203 | -25% | -30% | 168 | -46% | -57% | 81 | -51% | -67% | 28% of 205 | +57% |
| jup_trend | 1155 | 1129 | -5% | -0% | 1068 | -8% | -1% | 727 | -3% | +0% | 4% of 1129 | +85341% |
| soltracker | 684 | 664 | -21% | -46% | 601 | -34% | -59% | 258 | -33% | -61% | 12% of 664 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1999 | 1949 | -12% | -2% | 1800 | -20% | -6% | 1054 | -13% | -4% | 9% of 1951 | +50665% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 643 | 635 | -5% | -0% | 594 | -14% | -1% | 379 | -11% | -1% | 12% of 635 | +153458% |
| pass | 1356 | 1314 | -15% | -4% | 1206 | -22% | -11% | 675 | -15% | -8% | 8% of 1316 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 841 | 816 | -24% | -49% | 732 | -38% | -61% | 309 | -36% | -63% | 14% of 817 | +73% |
| yes | 1158 | 1133 | -3% | -0% | 1068 | -7% | -1% | 745 | -4% | +0% | 6% of 1134 | +85339% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 844 | 820 | -22% | -44% | 732 | -36% | -59% | 327 | -37% | -63% | 16% of 822 | +71% |
| yes | 1155 | 1129 | -5% | -0% | 1068 | -8% | -1% | 727 | -3% | +0% | 4% of 1129 | +85341% |
