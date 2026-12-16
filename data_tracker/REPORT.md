# Coin tracker

Updated 2026-12-16 03:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11679 (each once, at first sight)
- Scam filter: 8378 pass, 3301 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3573 | 3569 | -15% | -3% | 3525 | -25% | -11% | 3437 | -29% | -19% | 18% of 3569 | +25901% |
| soltracker | 7093 | 7066 | -18% | -51% | 6941 | -29% | -61% | 6595 | -37% | -65% | 16% of 7071 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11679 | 11644 | -16% | -34% | 11479 | -28% | -55% | 11048 | -34% | -60% | 18% of 11653 | +8024% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3301 | 3286 | -10% | -19% | 3233 | -38% | -58% | 3066 | -40% | -63% | 23% of 3288 | +28270% |
| pass | 8378 | 8358 | -19% | -38% | 8246 | -24% | -54% | 7982 | -32% | -59% | 16% of 8365 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8290 | 8259 | -19% | -51% | 8128 | -31% | -61% | 7755 | -38% | -65% | 17% of 8265 | +104% |
| yes | 3389 | 3385 | -9% | -1% | 3351 | -20% | -5% | 3293 | -24% | -11% | 21% of 3388 | +27240% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8080 | 8049 | -16% | -47% | 7928 | -29% | -58% | 7585 | -36% | -63% | 19% of 8058 | +103% |
| yes | 3573 | 3569 | -15% | -3% | 3525 | -25% | -11% | 3437 | -29% | -19% | 18% of 3569 | +25901% |
