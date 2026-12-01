# Coin tracker

Updated 2026-12-01 12:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1913 (each once, at first sight)
- Scam filter: 1283 pass, 630 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 199 | 191 | -25% | -33% | 159 | -46% | -60% | 72 | -52% | -68% | 29% of 193 | +56% |
| jup_trend | 1107 | 1092 | -4% | -0% | 1055 | -9% | -1% | 640 | -5% | +0% | 4% of 1092 | +86392% |
| soltracker | 648 | 633 | -20% | -45% | 576 | -34% | -59% | 223 | -31% | -62% | 12% of 633 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1913 | 1875 | -11% | -2% | 1753 | -19% | -6% | 923 | -14% | -5% | 9% of 1877 | +52022% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 630 | 617 | -4% | -0% | 577 | -14% | -1% | 333 | -10% | -1% | 12% of 617 | +157976% |
| pass | 1283 | 1258 | -15% | -4% | 1176 | -22% | -11% | 590 | -16% | -9% | 8% of 1260 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 800 | 778 | -24% | -49% | 701 | -37% | -60% | 270 | -35% | -63% | 14% of 779 | +74% |
| yes | 1113 | 1097 | -2% | -0% | 1052 | -7% | -1% | 653 | -6% | +0% | 6% of 1098 | +86637% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 806 | 783 | -21% | -44% | 698 | -35% | -59% | 283 | -36% | -63% | 16% of 785 | +72% |
| yes | 1107 | 1092 | -4% | -0% | 1055 | -9% | -1% | 640 | -5% | +0% | 4% of 1092 | +86392% |
