# Coin tracker

Updated 2026-12-01 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2020 (each once, at first sight)
- Scam filter: 1369 pass, 651 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 215 | 207 | -25% | -28% | 175 | -47% | -57% | 87 | -51% | -67% | 29% of 209 | +56% |
| jup_trend | 1163 | 1145 | -5% | -0% | 1077 | -8% | -1% | 739 | -3% | +0% | 5% of 1145 | +84628% |
| soltracker | 695 | 672 | -22% | -47% | 602 | -34% | -59% | 279 | -34% | -61% | 12% of 672 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2020 | 1974 | -12% | -2% | 1817 | -20% | -6% | 1092 | -14% | -5% | 9% of 1976 | +50191% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 651 | 638 | -5% | -0% | 602 | -15% | -1% | 389 | -12% | -1% | 12% of 638 | +151419% |
| pass | 1369 | 1336 | -15% | -4% | 1215 | -22% | -11% | 703 | -16% | -8% | 8% of 1338 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 853 | 826 | -25% | -49% | 734 | -38% | -61% | 334 | -37% | -62% | 14% of 827 | +73% |
| yes | 1167 | 1148 | -3% | -0% | 1083 | -7% | -1% | 758 | -4% | +0% | 6% of 1149 | +84158% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 857 | 829 | -22% | -44% | 740 | -36% | -59% | 353 | -37% | -62% | 16% of 831 | +71% |
| yes | 1163 | 1145 | -5% | -0% | 1077 | -8% | -1% | 739 | -3% | +0% | 5% of 1145 | +84628% |
