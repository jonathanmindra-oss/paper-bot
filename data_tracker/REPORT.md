# Coin tracker

Updated 2026-12-01 14:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1983 (each once, at first sight)
- Scam filter: 1343 pass, 640 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 210 | 203 | -25% | -30% | 168 | -46% | -57% | 81 | -51% | -67% | 28% of 205 | +57% |
| jup_trend | 1152 | 1125 | -5% | -0% | 1068 | -8% | -1% | 720 | -3% | +0% | 4% of 1125 | +85341% |
| soltracker | 672 | 657 | -21% | -47% | 596 | -34% | -59% | 258 | -33% | -61% | 12% of 657 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1983 | 1938 | -12% | -2% | 1795 | -20% | -6% | 1047 | -14% | -4% | 9% of 1940 | +50806% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 640 | 634 | -5% | -0% | 593 | -14% | -1% | 376 | -11% | -1% | 12% of 634 | +153716% |
| pass | 1343 | 1304 | -15% | -4% | 1202 | -22% | -11% | 671 | -15% | -8% | 8% of 1306 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 828 | 809 | -24% | -49% | 727 | -38% | -60% | 309 | -36% | -63% | 14% of 810 | +74% |
| yes | 1155 | 1129 | -3% | -0% | 1068 | -7% | -1% | 738 | -4% | +0% | 6% of 1130 | +85339% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 831 | 813 | -22% | -44% | 727 | -36% | -58% | 327 | -37% | -63% | 16% of 815 | +71% |
| yes | 1152 | 1125 | -5% | -0% | 1068 | -8% | -1% | 720 | -3% | +0% | 4% of 1125 | +85341% |
