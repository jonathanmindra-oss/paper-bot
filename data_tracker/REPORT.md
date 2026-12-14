# Coin tracker

Updated 2026-12-14 22:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10917 (each once, at first sight)
- Scam filter: 7891 pass, 3026 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3410 | 3405 | -14% | -2% | 3369 | -24% | -9% | 3299 | -28% | -18% | 18% of 3405 | +27098% |
| soltracker | 6487 | 6457 | -19% | -51% | 6316 | -31% | -60% | 5982 | -37% | -65% | 15% of 6460 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10917 | 10878 | -16% | -32% | 10702 | -28% | -54% | 10300 | -34% | -59% | 18% of 10885 | +8598% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3026 | 3013 | -11% | -16% | 2948 | -37% | -56% | 2785 | -38% | -63% | 23% of 3014 | +30992% |
| pass | 7891 | 7865 | -18% | -36% | 7754 | -25% | -53% | 7515 | -32% | -59% | 16% of 7871 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7642 | 7611 | -20% | -50% | 7461 | -32% | -61% | 7113 | -38% | -65% | 17% of 7615 | +101% |
| yes | 3275 | 3267 | -8% | -1% | 3241 | -19% | -4% | 3187 | -24% | -10% | 21% of 3270 | +28162% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7481 | 7447 | -17% | -46% | 7307 | -30% | -58% | 6975 | -36% | -63% | 19% of 7454 | +101% |
| yes | 3410 | 3405 | -14% | -2% | 3369 | -24% | -9% | 3299 | -28% | -18% | 18% of 3405 | +27098% |
