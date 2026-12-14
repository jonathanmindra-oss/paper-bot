# Coin tracker

Updated 2026-12-14 23:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10958 (each once, at first sight)
- Scam filter: 7924 pass, 3034 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3423 | 3414 | -14% | -2% | 3381 | -24% | -9% | 3306 | -28% | -18% | 18% of 3414 | +27002% |
| soltracker | 6515 | 6493 | -19% | -51% | 6343 | -31% | -60% | 6023 | -37% | -65% | 16% of 6496 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10958 | 10923 | -16% | -32% | 10741 | -28% | -54% | 10348 | -34% | -60% | 18% of 10930 | +8567% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3034 | 3026 | -11% | -16% | 2964 | -37% | -56% | 2807 | -39% | -63% | 23% of 3027 | +30825% |
| pass | 7924 | 7897 | -18% | -36% | 7777 | -25% | -53% | 7541 | -32% | -59% | 16% of 7903 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7674 | 7650 | -20% | -50% | 7492 | -32% | -61% | 7154 | -38% | -65% | 17% of 7654 | +101% |
| yes | 3284 | 3273 | -8% | -1% | 3249 | -19% | -4% | 3194 | -24% | -10% | 21% of 3276 | +28093% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7509 | 7483 | -17% | -46% | 7334 | -30% | -58% | 7016 | -36% | -63% | 19% of 7490 | +101% |
| yes | 3423 | 3414 | -14% | -2% | 3381 | -24% | -9% | 3306 | -28% | -18% | 18% of 3414 | +27002% |
