# Coin tracker

Updated 2026-12-14 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10785 (each once, at first sight)
- Scam filter: 7808 pass, 2977 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3386 | 3379 | -14% | -2% | 3350 | -24% | -9% | 3291 | -28% | -18% | 17% of 3379 | +27251% |
| soltracker | 6378 | 6342 | -18% | -51% | 6254 | -30% | -60% | 5894 | -37% | -65% | 16% of 6345 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10785 | 10738 | -16% | -32% | 10621 | -28% | -54% | 10205 | -33% | -59% | 18% of 10745 | +8662% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2977 | 2964 | -10% | -15% | 2919 | -36% | -56% | 2753 | -38% | -62% | 23% of 2965 | +31299% |
| pass | 7808 | 7774 | -18% | -36% | 7702 | -25% | -53% | 7452 | -32% | -59% | 16% of 7780 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7530 | 7490 | -20% | -50% | 7395 | -31% | -61% | 7025 | -38% | -65% | 17% of 7494 | +101% |
| yes | 3255 | 3248 | -8% | -1% | 3226 | -19% | -4% | 3180 | -24% | -10% | 21% of 3251 | +28293% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7373 | 7333 | -17% | -46% | 7245 | -30% | -58% | 6888 | -36% | -63% | 19% of 7340 | +100% |
| yes | 3386 | 3379 | -14% | -2% | 3350 | -24% | -9% | 3291 | -28% | -18% | 17% of 3379 | +27251% |
