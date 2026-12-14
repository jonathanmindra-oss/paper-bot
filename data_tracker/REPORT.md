# Coin tracker

Updated 2026-12-14 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10786 (each once, at first sight)
- Scam filter: 7809 pass, 2977 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3387 | 3381 | -14% | -2% | 3350 | -24% | -9% | 3292 | -29% | -18% | 17% of 3381 | +27251% |
| soltracker | 6378 | 6360 | -18% | -51% | 6254 | -30% | -60% | 5908 | -37% | -65% | 16% of 6363 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10786 | 10758 | -16% | -32% | 10621 | -28% | -54% | 10220 | -33% | -59% | 18% of 10765 | +8662% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2977 | 2971 | -10% | -15% | 2919 | -36% | -56% | 2761 | -38% | -63% | 23% of 2972 | +31299% |
| pass | 7809 | 7787 | -18% | -36% | 7702 | -25% | -53% | 7459 | -32% | -59% | 16% of 7793 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7530 | 7509 | -20% | -50% | 7395 | -31% | -61% | 7039 | -38% | -65% | 17% of 7513 | +101% |
| yes | 3256 | 3249 | -8% | -1% | 3226 | -19% | -4% | 3181 | -24% | -10% | 21% of 3252 | +28293% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7373 | 7351 | -17% | -46% | 7245 | -30% | -58% | 6902 | -36% | -63% | 19% of 7358 | +100% |
| yes | 3387 | 3381 | -14% | -2% | 3350 | -24% | -9% | 3292 | -29% | -18% | 17% of 3381 | +27251% |
