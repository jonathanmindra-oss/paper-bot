# Coin tracker

Updated 2026-12-01 14:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1981 (each once, at first sight)
- Scam filter: 1342 pass, 639 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 210 | 203 | -25% | -30% | 167 | -46% | -56% | 81 | -51% | -67% | 28% of 205 | +56% |
| jup_trend | 1150 | 1124 | -5% | -0% | 1068 | -8% | -1% | 713 | -3% | +0% | 4% of 1124 | +85341% |
| soltracker | 672 | 657 | -21% | -47% | 596 | -34% | -59% | 258 | -33% | -61% | 12% of 657 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1981 | 1937 | -12% | -2% | 1794 | -19% | -6% | 1040 | -14% | -5% | 9% of 1939 | +50834% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 639 | 634 | -5% | -0% | 592 | -14% | -1% | 375 | -11% | -1% | 12% of 634 | +153976% |
| pass | 1342 | 1303 | -15% | -4% | 1202 | -22% | -11% | 665 | -15% | -8% | 8% of 1305 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 828 | 809 | -24% | -49% | 726 | -37% | -60% | 309 | -36% | -63% | 14% of 810 | +74% |
| yes | 1153 | 1128 | -3% | -0% | 1068 | -7% | -1% | 731 | -4% | +0% | 6% of 1129 | +85339% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 831 | 813 | -22% | -44% | 726 | -36% | -58% | 327 | -37% | -63% | 16% of 815 | +71% |
| yes | 1150 | 1124 | -5% | -0% | 1068 | -8% | -1% | 713 | -3% | +0% | 4% of 1124 | +85341% |
