# Coin tracker

Updated 2026-12-16 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11666 (each once, at first sight)
- Scam filter: 8372 pass, 3294 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3572 | 3565 | -15% | -2% | 3521 | -25% | -11% | 3436 | -29% | -19% | 18% of 3565 | +25931% |
| soltracker | 7081 | 7059 | -18% | -51% | 6941 | -29% | -61% | 6595 | -37% | -65% | 16% of 7064 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11666 | 11633 | -16% | -34% | 11475 | -28% | -55% | 11047 | -34% | -60% | 18% of 11642 | +8027% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3294 | 3284 | -10% | -20% | 3232 | -38% | -58% | 3066 | -40% | -63% | 23% of 3286 | +28279% |
| pass | 8372 | 8349 | -19% | -38% | 8243 | -24% | -54% | 7981 | -32% | -59% | 16% of 8356 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8277 | 8251 | -19% | -51% | 8126 | -31% | -61% | 7755 | -38% | -65% | 17% of 8257 | +104% |
| yes | 3389 | 3382 | -9% | -1% | 3349 | -20% | -5% | 3292 | -24% | -11% | 21% of 3385 | +27256% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8068 | 8042 | -16% | -47% | 7928 | -29% | -58% | 7585 | -36% | -63% | 19% of 8051 | +103% |
| yes | 3572 | 3565 | -15% | -2% | 3521 | -25% | -11% | 3436 | -29% | -19% | 18% of 3565 | +25931% |
