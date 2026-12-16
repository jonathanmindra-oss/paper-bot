# Coin tracker

Updated 2026-12-16 03:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11679 (each once, at first sight)
- Scam filter: 8378 pass, 3301 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3573 | 3570 | -15% | -3% | 3527 | -25% | -11% | 3439 | -29% | -19% | 18% of 3570 | +25887% |
| soltracker | 7093 | 7066 | -18% | -51% | 6953 | -29% | -61% | 6604 | -37% | -65% | 16% of 7071 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11679 | 11645 | -16% | -35% | 11492 | -28% | -55% | 11059 | -34% | -60% | 18% of 11654 | +8015% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3301 | 3286 | -10% | -19% | 3237 | -38% | -58% | 3073 | -40% | -63% | 23% of 3288 | +28236% |
| pass | 8378 | 8359 | -19% | -38% | 8255 | -24% | -54% | 7986 | -32% | -59% | 16% of 8366 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8290 | 8260 | -19% | -51% | 8140 | -31% | -61% | 7764 | -38% | -65% | 17% of 8266 | +104% |
| yes | 3389 | 3385 | -9% | -1% | 3352 | -20% | -5% | 3295 | -24% | -11% | 21% of 3388 | +27232% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8080 | 8049 | -16% | -47% | 7939 | -29% | -58% | 7594 | -36% | -63% | 19% of 8058 | +104% |
| yes | 3573 | 3570 | -15% | -3% | 3527 | -25% | -11% | 3439 | -29% | -19% | 18% of 3570 | +25887% |
