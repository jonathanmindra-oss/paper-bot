# Coin tracker

Updated 2026-12-01 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2002 (each once, at first sight)
- Scam filter: 1358 pass, 644 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 213 | 203 | -25% | -30% | 169 | -46% | -57% | 82 | -51% | -68% | 28% of 205 | +56% |
| jup_trend | 1157 | 1134 | -5% | -0% | 1074 | -8% | -1% | 729 | -3% | +0% | 4% of 1134 | +84864% |
| soltracker | 684 | 664 | -21% | -46% | 601 | -34% | -59% | 273 | -34% | -61% | 12% of 664 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2002 | 1954 | -12% | -2% | 1807 | -20% | -6% | 1072 | -14% | -5% | 9% of 1956 | +50468% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 644 | 637 | -5% | -0% | 596 | -14% | -1% | 385 | -12% | -1% | 12% of 637 | +152943% |
| pass | 1358 | 1317 | -15% | -4% | 1211 | -22% | -11% | 687 | -15% | -8% | 8% of 1319 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 842 | 816 | -24% | -49% | 732 | -38% | -61% | 325 | -37% | -62% | 14% of 817 | +73% |
| yes | 1160 | 1138 | -3% | -0% | 1075 | -7% | -1% | 747 | -4% | +0% | 6% of 1139 | +84784% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 845 | 820 | -22% | -44% | 733 | -36% | -59% | 343 | -37% | -62% | 16% of 822 | +71% |
| yes | 1157 | 1134 | -5% | -0% | 1074 | -8% | -1% | 729 | -3% | +0% | 4% of 1134 | +84864% |
