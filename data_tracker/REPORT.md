# Coin tracker

Updated 2026-12-13 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9951 (each once, at first sight)
- Scam filter: 7286 pass, 2665 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3245 | 3244 | -15% | -2% | 3215 | -23% | -9% | 3108 | -27% | -16% | 17% of 3244 | +28392% |
| soltracker | 5679 | 5659 | -17% | -50% | 5564 | -31% | -60% | 5203 | -35% | -64% | 16% of 5662 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9951 | 9926 | -15% | -29% | 9803 | -28% | -53% | 9341 | -32% | -58% | 18% of 9933 | +9377% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2665 | 2657 | -8% | -9% | 2616 | -36% | -54% | 2452 | -36% | -60% | 23% of 2658 | +34912% |
| pass | 7286 | 7269 | -18% | -35% | 7187 | -25% | -53% | 6889 | -30% | -58% | 17% of 7275 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6808 | 6787 | -19% | -50% | 6688 | -32% | -60% | 6293 | -36% | -65% | 17% of 6791 | +101% |
| yes | 3143 | 3139 | -8% | -1% | 3115 | -19% | -4% | 3048 | -23% | -10% | 21% of 3142 | +29298% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6680 | 6656 | -16% | -45% | 6562 | -30% | -58% | 6207 | -34% | -62% | 19% of 6663 | +101% |
| yes | 3245 | 3244 | -15% | -2% | 3215 | -23% | -9% | 3108 | -27% | -16% | 17% of 3244 | +28392% |
