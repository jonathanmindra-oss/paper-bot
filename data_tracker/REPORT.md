# Coin tracker

Updated 2026-12-01 13:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1924 (each once, at first sight)
- Scam filter: 1292 pass, 632 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 203 | 191 | -25% | -33% | 159 | -46% | -60% | 73 | -51% | -68% | 29% of 193 | +56% |
| jup_trend | 1110 | 1093 | -4% | -0% | 1055 | -9% | -1% | 644 | -5% | +0% | 4% of 1093 | +86392% |
| soltracker | 657 | 644 | -21% | -46% | 576 | -34% | -59% | 223 | -31% | -62% | 12% of 644 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1924 | 1887 | -11% | -2% | 1753 | -19% | -6% | 928 | -14% | -4% | 9% of 1889 | +52022% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 632 | 623 | -4% | -0% | 577 | -14% | -1% | 334 | -10% | -1% | 12% of 623 | +157976% |
| pass | 1292 | 1264 | -15% | -4% | 1176 | -22% | -11% | 594 | -16% | -9% | 8% of 1266 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 809 | 789 | -24% | -49% | 701 | -37% | -60% | 270 | -35% | -63% | 14% of 790 | +74% |
| yes | 1115 | 1098 | -2% | -0% | 1052 | -7% | -1% | 658 | -6% | +0% | 6% of 1099 | +86637% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 814 | 794 | -21% | -44% | 698 | -35% | -59% | 284 | -35% | -63% | 16% of 796 | +72% |
| yes | 1110 | 1093 | -4% | -0% | 1055 | -9% | -1% | 644 | -5% | +0% | 4% of 1093 | +86392% |
