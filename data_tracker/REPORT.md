# Coin tracker

Updated 2026-12-16 02:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11655 (each once, at first sight)
- Scam filter: 8367 pass, 3288 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3571 | 3563 | -15% | -2% | 3518 | -25% | -11% | 3436 | -29% | -19% | 18% of 3563 | +25953% |
| soltracker | 7071 | 7059 | -18% | -51% | 6928 | -30% | -61% | 6582 | -37% | -65% | 16% of 7064 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11655 | 11631 | -16% | -34% | 11459 | -28% | -55% | 11034 | -34% | -60% | 18% of 11640 | +8038% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3288 | 3284 | -10% | -20% | 3225 | -38% | -58% | 3063 | -40% | -63% | 23% of 3286 | +28340% |
| pass | 8367 | 8347 | -19% | -38% | 8234 | -24% | -54% | 7971 | -32% | -59% | 16% of 8354 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8267 | 8251 | -19% | -51% | 8113 | -31% | -61% | 7742 | -38% | -65% | 17% of 8257 | +103% |
| yes | 3388 | 3380 | -9% | -1% | 3346 | -20% | -5% | 3292 | -24% | -11% | 21% of 3383 | +27280% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8058 | 8042 | -16% | -47% | 7915 | -29% | -58% | 7572 | -36% | -63% | 18% of 8051 | +103% |
| yes | 3571 | 3563 | -15% | -2% | 3518 | -25% | -11% | 3436 | -29% | -19% | 18% of 3563 | +25953% |
