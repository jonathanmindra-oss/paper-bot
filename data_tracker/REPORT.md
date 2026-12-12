# Coin tracker

Updated 2026-12-12 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9723 (each once, at first sight)
- Scam filter: 7139 pass, 2584 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3197 | 3190 | -15% | -2% | 3159 | -23% | -8% | 3059 | -27% | -14% | 17% of 3190 | +28894% |
| soltracker | 5497 | 5462 | -17% | -50% | 5357 | -31% | -60% | 5050 | -35% | -64% | 15% of 5465 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9723 | 9677 | -15% | -28% | 9542 | -28% | -52% | 9141 | -32% | -58% | 18% of 9684 | +9630% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2584 | 2567 | -7% | -7% | 2519 | -35% | -52% | 2403 | -36% | -59% | 23% of 2568 | +36252% |
| pass | 7139 | 7110 | -18% | -34% | 7023 | -25% | -52% | 6738 | -30% | -58% | 17% of 7116 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6617 | 6579 | -18% | -49% | 6463 | -32% | -60% | 6130 | -36% | -65% | 17% of 6583 | +100% |
| yes | 3106 | 3098 | -8% | -1% | 3079 | -19% | -4% | 3011 | -23% | -9% | 21% of 3101 | +29640% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6500 | 6461 | -15% | -44% | 6357 | -30% | -57% | 6056 | -34% | -62% | 19% of 6468 | +99% |
| yes | 3197 | 3190 | -15% | -2% | 3159 | -23% | -8% | 3059 | -27% | -14% | 17% of 3190 | +28894% |
