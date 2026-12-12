# Coin tracker

Updated 2026-12-12 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9789 (each once, at first sight)
- Scam filter: 7178 pass, 2611 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3210 | 3203 | -14% | -2% | 3172 | -23% | -9% | 3079 | -27% | -15% | 17% of 3203 | +28776% |
| soltracker | 5551 | 5525 | -17% | -50% | 5401 | -31% | -60% | 5101 | -35% | -64% | 15% of 5528 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9789 | 9752 | -15% | -28% | 9599 | -28% | -52% | 9211 | -32% | -58% | 18% of 9759 | +9574% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2611 | 2601 | -8% | -8% | 2540 | -35% | -53% | 2423 | -36% | -60% | 23% of 2602 | +35954% |
| pass | 7178 | 7151 | -18% | -34% | 7059 | -25% | -52% | 6788 | -31% | -58% | 17% of 7157 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6675 | 6646 | -18% | -49% | 6511 | -32% | -60% | 6183 | -36% | -65% | 17% of 6650 | +102% |
| yes | 3114 | 3106 | -8% | -1% | 3088 | -19% | -4% | 3028 | -23% | -9% | 21% of 3109 | +29553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6553 | 6523 | -15% | -44% | 6401 | -30% | -57% | 6106 | -35% | -62% | 19% of 6530 | +101% |
| yes | 3210 | 3203 | -14% | -2% | 3172 | -23% | -9% | 3079 | -27% | -15% | 17% of 3203 | +28776% |
