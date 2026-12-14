# Coin tracker

Updated 2026-12-14 22:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10919 (each once, at first sight)
- Scam filter: 7893 pass, 3026 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3412 | 3406 | -14% | -2% | 3370 | -24% | -9% | 3299 | -28% | -18% | 17% of 3406 | +27090% |
| soltracker | 6487 | 6457 | -19% | -51% | 6316 | -31% | -60% | 5996 | -37% | -65% | 15% of 6460 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10919 | 10879 | -16% | -32% | 10703 | -28% | -54% | 10314 | -34% | -60% | 18% of 10886 | +8597% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3026 | 3013 | -11% | -16% | 2948 | -37% | -56% | 2792 | -39% | -63% | 23% of 3014 | +30992% |
| pass | 7893 | 7866 | -18% | -36% | 7755 | -25% | -53% | 7522 | -32% | -59% | 16% of 7872 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7644 | 7611 | -20% | -50% | 7461 | -32% | -61% | 7127 | -38% | -65% | 17% of 7615 | +101% |
| yes | 3275 | 3268 | -8% | -1% | 3242 | -19% | -4% | 3187 | -24% | -10% | 21% of 3271 | +28153% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7481 | 7447 | -17% | -46% | 7307 | -30% | -58% | 6989 | -36% | -63% | 19% of 7454 | +101% |
| yes | 3412 | 3406 | -14% | -2% | 3370 | -24% | -9% | 3299 | -28% | -18% | 17% of 3406 | +27090% |
