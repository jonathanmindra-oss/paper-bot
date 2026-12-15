# Coin tracker

Updated 2026-12-15 21:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11498 (each once, at first sight)
- Scam filter: 8260 pass, 3238 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3527 | 3515 | -15% | -2% | 3486 | -25% | -11% | 3406 | -29% | -19% | 18% of 3515 | +26191% |
| soltracker | 6955 | 6926 | -18% | -51% | 6806 | -32% | -61% | 6458 | -37% | -65% | 16% of 6930 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11498 | 11454 | -16% | -34% | 11307 | -29% | -55% | 10880 | -34% | -60% | 18% of 11462 | +8142% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3238 | 3224 | -10% | -19% | 3167 | -38% | -58% | 3013 | -40% | -63% | 23% of 3225 | +28855% |
| pass | 8260 | 8230 | -18% | -37% | 8140 | -26% | -54% | 7867 | -31% | -59% | 16% of 8237 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8143 | 8110 | -19% | -51% | 7980 | -33% | -61% | 7612 | -38% | -65% | 17% of 8115 | +99% |
| yes | 3355 | 3344 | -8% | -1% | 3327 | -20% | -5% | 3268 | -24% | -11% | 21% of 3347 | +27436% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7945 | 7913 | -16% | -47% | 7795 | -31% | -58% | 7448 | -36% | -63% | 18% of 7921 | +99% |
| yes | 3527 | 3515 | -15% | -2% | 3486 | -25% | -11% | 3406 | -29% | -19% | 18% of 3515 | +26191% |
