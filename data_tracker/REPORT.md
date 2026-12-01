# Coin tracker

Updated 2026-12-01 14:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1985 (each once, at first sight)
- Scam filter: 1344 pass, 641 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 211 | 203 | -25% | -30% | 168 | -46% | -57% | 81 | -51% | -67% | 28% of 205 | +57% |
| jup_trend | 1153 | 1126 | -5% | -0% | 1068 | -8% | -1% | 727 | -3% | +0% | 4% of 1126 | +85341% |
| soltracker | 672 | 664 | -21% | -46% | 596 | -34% | -59% | 258 | -33% | -61% | 12% of 664 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1985 | 1946 | -12% | -2% | 1795 | -20% | -6% | 1054 | -13% | -4% | 9% of 1948 | +50806% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 641 | 634 | -5% | -0% | 593 | -14% | -1% | 379 | -11% | -1% | 12% of 634 | +153716% |
| pass | 1344 | 1312 | -15% | -4% | 1202 | -22% | -11% | 675 | -15% | -8% | 8% of 1314 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 828 | 816 | -24% | -49% | 727 | -38% | -60% | 309 | -36% | -63% | 14% of 817 | +74% |
| yes | 1157 | 1130 | -3% | -0% | 1068 | -7% | -1% | 745 | -4% | +0% | 6% of 1131 | +85339% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 832 | 820 | -22% | -44% | 727 | -36% | -58% | 327 | -37% | -63% | 16% of 822 | +71% |
| yes | 1153 | 1126 | -5% | -0% | 1068 | -8% | -1% | 727 | -3% | +0% | 4% of 1126 | +85341% |
