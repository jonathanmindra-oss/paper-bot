# Coin tracker

Updated 2026-12-01 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1948 (each once, at first sight)
- Scam filter: 1314 pass, 634 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 205 | 196 | -25% | -32% | 162 | -46% | -58% | 76 | -50% | -67% | 29% of 198 | +55% |
| jup_trend | 1126 | 1099 | -4% | -0% | 1062 | -8% | -1% | 658 | -5% | +0% | 4% of 1099 | +85823% |
| soltracker | 664 | 648 | -21% | -46% | 588 | -34% | -59% | 232 | -32% | -62% | 12% of 648 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1948 | 1902 | -12% | -2% | 1775 | -19% | -6% | 954 | -14% | -5% | 9% of 1904 | +51377% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 634 | 628 | -5% | -0% | 587 | -14% | -1% | 341 | -11% | -1% | 12% of 628 | +155286% |
| pass | 1314 | 1274 | -15% | -4% | 1188 | -22% | -11% | 613 | -17% | -9% | 8% of 1276 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 817 | 797 | -24% | -49% | 716 | -37% | -60% | 281 | -35% | -63% | 14% of 798 | +73% |
| yes | 1131 | 1105 | -2% | -0% | 1059 | -7% | -1% | 673 | -6% | +0% | 6% of 1106 | +86065% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 822 | 803 | -22% | -44% | 713 | -35% | -58% | 296 | -36% | -63% | 16% of 805 | +71% |
| yes | 1126 | 1099 | -4% | -0% | 1062 | -8% | -1% | 658 | -5% | +0% | 4% of 1099 | +85823% |
