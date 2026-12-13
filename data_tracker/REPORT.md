# Coin tracker

Updated 2026-12-13 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9941 (each once, at first sight)
- Scam filter: 7281 pass, 2660 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3245 | 3243 | -15% | -2% | 3210 | -23% | -9% | 3107 | -27% | -15% | 17% of 3243 | +28436% |
| soltracker | 5669 | 5659 | -17% | -50% | 5549 | -31% | -60% | 5196 | -35% | -64% | 16% of 5662 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9941 | 9925 | -15% | -29% | 9783 | -28% | -53% | 9333 | -32% | -58% | 18% of 9932 | +9396% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2660 | 2657 | -8% | -9% | 2610 | -36% | -54% | 2450 | -36% | -60% | 23% of 2658 | +34992% |
| pass | 7281 | 7268 | -18% | -35% | 7173 | -25% | -53% | 6883 | -30% | -58% | 17% of 7274 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6798 | 6787 | -19% | -50% | 6672 | -32% | -60% | 6285 | -36% | -65% | 17% of 6791 | +101% |
| yes | 3143 | 3138 | -8% | -1% | 3111 | -19% | -4% | 3048 | -23% | -10% | 21% of 3141 | +29336% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6670 | 6656 | -16% | -45% | 6547 | -30% | -58% | 6200 | -34% | -62% | 19% of 6663 | +101% |
| yes | 3245 | 3243 | -15% | -2% | 3210 | -23% | -9% | 3107 | -27% | -15% | 17% of 3243 | +28436% |
