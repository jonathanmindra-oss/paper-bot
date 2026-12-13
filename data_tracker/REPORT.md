# Coin tracker

Updated 2026-12-13 08:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9977 (each once, at first sight)
- Scam filter: 7303 pass, 2674 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3249 | 3247 | -15% | -2% | 3228 | -24% | -9% | 3121 | -27% | -16% | 17% of 3247 | +28278% |
| soltracker | 5701 | 5686 | -17% | -50% | 5596 | -31% | -60% | 5231 | -35% | -65% | 15% of 5689 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9977 | 9956 | -16% | -30% | 9848 | -28% | -53% | 9382 | -32% | -58% | 18% of 9963 | +9334% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2674 | 2670 | -9% | -9% | 2629 | -36% | -54% | 2463 | -36% | -60% | 23% of 2671 | +34740% |
| pass | 7303 | 7286 | -18% | -35% | 7219 | -25% | -53% | 6919 | -31% | -58% | 17% of 7292 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6831 | 6814 | -19% | -50% | 6722 | -32% | -60% | 6326 | -36% | -65% | 17% of 6818 | +101% |
| yes | 3146 | 3142 | -8% | -1% | 3126 | -19% | -4% | 3056 | -23% | -10% | 21% of 3145 | +29195% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6702 | 6683 | -16% | -45% | 6594 | -30% | -58% | 6235 | -35% | -62% | 19% of 6690 | +100% |
| yes | 3249 | 3247 | -15% | -2% | 3228 | -24% | -9% | 3121 | -27% | -16% | 17% of 3247 | +28278% |
