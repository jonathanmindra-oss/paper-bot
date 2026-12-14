# Coin tracker

Updated 2026-12-14 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10920 (each once, at first sight)
- Scam filter: 7894 pass, 3026 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3413 | 3407 | -14% | -2% | 3371 | -24% | -9% | 3300 | -28% | -18% | 17% of 3407 | +27082% |
| soltracker | 6487 | 6474 | -19% | -51% | 6316 | -31% | -60% | 5996 | -37% | -65% | 16% of 6477 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10920 | 10897 | -16% | -32% | 10704 | -28% | -54% | 10315 | -34% | -60% | 18% of 10904 | +8596% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3026 | 3021 | -11% | -16% | 2948 | -37% | -56% | 2792 | -39% | -63% | 23% of 3022 | +30992% |
| pass | 7894 | 7876 | -18% | -36% | 7756 | -25% | -53% | 7523 | -32% | -59% | 16% of 7882 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7645 | 7628 | -20% | -50% | 7461 | -32% | -61% | 7127 | -38% | -65% | 17% of 7632 | +101% |
| yes | 3275 | 3269 | -8% | -1% | 3243 | -19% | -4% | 3188 | -24% | -10% | 21% of 3272 | +28145% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7481 | 7464 | -17% | -46% | 7307 | -30% | -58% | 6989 | -36% | -63% | 19% of 7471 | +101% |
| yes | 3413 | 3407 | -14% | -2% | 3371 | -24% | -9% | 3300 | -28% | -18% | 17% of 3407 | +27082% |
