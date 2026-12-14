# Coin tracker

Updated 2026-12-14 23:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10957 (each once, at first sight)
- Scam filter: 7923 pass, 3034 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3422 | 3412 | -14% | -2% | 3380 | -24% | -9% | 3306 | -28% | -18% | 18% of 3412 | +27010% |
| soltracker | 6515 | 6484 | -19% | -51% | 6343 | -31% | -60% | 6023 | -37% | -65% | 16% of 6487 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10957 | 10912 | -16% | -32% | 10740 | -28% | -54% | 10348 | -34% | -60% | 18% of 10919 | +8568% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3034 | 3025 | -11% | -16% | 2964 | -37% | -56% | 2807 | -39% | -63% | 23% of 3026 | +30825% |
| pass | 7923 | 7887 | -18% | -36% | 7776 | -25% | -53% | 7541 | -32% | -59% | 16% of 7893 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7673 | 7640 | -20% | -50% | 7492 | -32% | -61% | 7154 | -38% | -65% | 17% of 7644 | +101% |
| yes | 3284 | 3272 | -8% | -1% | 3248 | -19% | -4% | 3194 | -24% | -10% | 21% of 3275 | +28101% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7509 | 7474 | -17% | -46% | 7334 | -30% | -58% | 7016 | -36% | -63% | 19% of 7481 | +101% |
| yes | 3422 | 3412 | -14% | -2% | 3380 | -24% | -9% | 3306 | -28% | -18% | 18% of 3412 | +27010% |
