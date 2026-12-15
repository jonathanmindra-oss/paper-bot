# Coin tracker

Updated 2026-12-15 10:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11197 (each once, at first sight)
- Scam filter: 8076 pass, 3121 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3468 | 3465 | -14% | -2% | 3442 | -25% | -10% | 3340 | -29% | -18% | 18% of 3465 | +26525% |
| soltracker | 6710 | 6691 | -19% | -51% | 6619 | -32% | -61% | 6232 | -36% | -65% | 16% of 6695 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11197 | 11171 | -17% | -33% | 11077 | -29% | -54% | 10589 | -33% | -60% | 18% of 11179 | +8309% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3121 | 3114 | -11% | -17% | 3081 | -37% | -57% | 2907 | -39% | -63% | 23% of 3115 | +29658% |
| pass | 8076 | 8057 | -19% | -37% | 7996 | -25% | -54% | 7682 | -31% | -59% | 16% of 8064 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7878 | 7856 | -20% | -51% | 7778 | -33% | -61% | 7371 | -37% | -65% | 17% of 7861 | +100% |
| yes | 3319 | 3315 | -8% | -1% | 3299 | -20% | -5% | 3218 | -24% | -11% | 21% of 3318 | +27668% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7703 | 7680 | -17% | -46% | 7609 | -31% | -58% | 7223 | -35% | -63% | 19% of 7688 | +100% |
| yes | 3468 | 3465 | -14% | -2% | 3442 | -25% | -10% | 3340 | -29% | -18% | 18% of 3465 | +26525% |
