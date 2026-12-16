# Coin tracker

Updated 2026-12-16 13:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11859 (each once, at first sight)
- Scam filter: 8492 pass, 3367 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3600 | 3596 | -15% | -3% | 3581 | -25% | -12% | 3473 | -29% | -20% | 18% of 3596 | +25498% |
| soltracker | 7247 | 7223 | -18% | -51% | 7141 | -29% | -61% | 6756 | -37% | -65% | 16% of 7229 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11859 | 11827 | -16% | -35% | 11731 | -27% | -55% | 11244 | -34% | -60% | 18% of 11837 | +7854% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3367 | 3354 | -10% | -21% | 3317 | -38% | -58% | 3142 | -40% | -64% | 23% of 3357 | +27558% |
| pass | 8492 | 8473 | -19% | -38% | 8414 | -23% | -54% | 8102 | -32% | -59% | 16% of 8480 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8450 | 8425 | -19% | -51% | 8339 | -30% | -61% | 7925 | -38% | -65% | 17% of 8432 | +104% |
| yes | 3409 | 3402 | -9% | -1% | 3392 | -20% | -5% | 3319 | -25% | -11% | 21% of 3405 | +26912% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8233 | 8205 | -17% | -47% | 8124 | -28% | -58% | 7745 | -36% | -63% | 19% of 8215 | +104% |
| yes | 3600 | 3596 | -15% | -3% | 3581 | -25% | -12% | 3473 | -29% | -20% | 18% of 3596 | +25498% |
