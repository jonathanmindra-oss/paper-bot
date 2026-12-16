# Coin tracker

Updated 2026-12-16 04:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11690 (each once, at first sight)
- Scam filter: 8386 pass, 3304 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3575 | 3572 | -15% | -3% | 3529 | -25% | -11% | 3439 | -29% | -19% | 18% of 3572 | +25872% |
| soltracker | 7102 | 7075 | -18% | -51% | 6953 | -29% | -61% | 6604 | -37% | -65% | 16% of 7081 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11690 | 11656 | -16% | -35% | 11494 | -28% | -55% | 11059 | -34% | -60% | 18% of 11666 | +8014% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3304 | 3291 | -10% | -19% | 3237 | -38% | -58% | 3073 | -40% | -63% | 23% of 3294 | +28236% |
| pass | 8386 | 8365 | -19% | -38% | 8257 | -24% | -54% | 7986 | -32% | -59% | 16% of 8372 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8300 | 8270 | -19% | -51% | 8140 | -31% | -61% | 7764 | -38% | -65% | 17% of 8277 | +104% |
| yes | 3390 | 3386 | -9% | -1% | 3354 | -20% | -5% | 3295 | -24% | -11% | 21% of 3389 | +27215% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8089 | 8058 | -16% | -47% | 7939 | -29% | -58% | 7594 | -36% | -63% | 19% of 8068 | +104% |
| yes | 3575 | 3572 | -15% | -3% | 3529 | -25% | -11% | 3439 | -29% | -19% | 18% of 3572 | +25872% |
