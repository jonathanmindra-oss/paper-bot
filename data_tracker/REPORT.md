# Coin tracker

Updated 2026-12-16 02:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11654 (each once, at first sight)
- Scam filter: 8366 pass, 3288 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3570 | 3558 | -15% | -2% | 3513 | -25% | -11% | 3435 | -29% | -19% | 18% of 3558 | +25990% |
| soltracker | 7071 | 7045 | -18% | -51% | 6928 | -30% | -61% | 6582 | -37% | -65% | 16% of 7050 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11654 | 11612 | -16% | -34% | 11454 | -28% | -55% | 11033 | -34% | -60% | 18% of 11621 | +8041% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3288 | 3277 | -10% | -20% | 3222 | -38% | -58% | 3063 | -40% | -63% | 23% of 3279 | +28366% |
| pass | 8366 | 8335 | -18% | -38% | 8232 | -24% | -54% | 7970 | -32% | -59% | 16% of 8342 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8266 | 8236 | -19% | -51% | 8112 | -31% | -61% | 7742 | -38% | -65% | 17% of 8242 | +103% |
| yes | 3388 | 3376 | -9% | -1% | 3342 | -20% | -5% | 3291 | -24% | -11% | 21% of 3379 | +27313% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8058 | 8028 | -16% | -47% | 7915 | -29% | -58% | 7572 | -36% | -63% | 18% of 8037 | +103% |
| yes | 3570 | 3558 | -15% | -2% | 3513 | -25% | -11% | 3435 | -29% | -19% | 18% of 3558 | +25990% |
