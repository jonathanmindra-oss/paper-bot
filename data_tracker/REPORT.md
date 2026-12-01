# Coin tracker

Updated 2026-12-01 15:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2008 (each once, at first sight)
- Scam filter: 1362 pass, 646 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 215 | 205 | -25% | -30% | 169 | -46% | -57% | 85 | -51% | -66% | 29% of 207 | +56% |
| jup_trend | 1161 | 1138 | -5% | -0% | 1075 | -8% | -1% | 734 | -3% | +0% | 4% of 1138 | +84785% |
| soltracker | 684 | 664 | -21% | -46% | 601 | -34% | -59% | 273 | -34% | -61% | 12% of 664 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2008 | 1959 | -12% | -2% | 1808 | -20% | -6% | 1079 | -14% | -5% | 9% of 1961 | +50440% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 646 | 637 | -5% | -0% | 596 | -14% | -1% | 386 | -12% | -1% | 12% of 637 | +152943% |
| pass | 1362 | 1322 | -15% | -4% | 1212 | -22% | -11% | 693 | -15% | -8% | 8% of 1324 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 842 | 817 | -24% | -49% | 732 | -38% | -61% | 327 | -37% | -62% | 14% of 818 | +73% |
| yes | 1166 | 1142 | -3% | -0% | 1076 | -7% | -1% | 752 | -4% | +0% | 6% of 1143 | +84705% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 847 | 821 | -22% | -44% | 733 | -36% | -59% | 345 | -37% | -62% | 16% of 823 | +71% |
| yes | 1161 | 1138 | -5% | -0% | 1075 | -8% | -1% | 734 | -3% | +0% | 4% of 1138 | +84785% |
