# Coin tracker

Updated 2026-12-15 20:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11460 (each once, at first sight)
- Scam filter: 8237 pass, 3223 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3513 | 3503 | -15% | -2% | 3478 | -25% | -10% | 3398 | -29% | -19% | 18% of 3503 | +26251% |
| soltracker | 6930 | 6902 | -18% | -51% | 6786 | -32% | -61% | 6421 | -37% | -65% | 16% of 6906 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11460 | 11420 | -16% | -34% | 11279 | -29% | -55% | 10836 | -34% | -60% | 18% of 11428 | +8162% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3223 | 3217 | -10% | -19% | 3152 | -38% | -58% | 2997 | -40% | -63% | 23% of 3218 | +28992% |
| pass | 8237 | 8203 | -18% | -37% | 8127 | -26% | -54% | 7839 | -31% | -59% | 16% of 8210 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8115 | 8081 | -19% | -51% | 7958 | -33% | -61% | 7574 | -38% | -65% | 17% of 8086 | +100% |
| yes | 3345 | 3339 | -8% | -1% | 3321 | -20% | -5% | 3262 | -24% | -11% | 21% of 3342 | +27485% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7921 | 7891 | -16% | -47% | 7775 | -31% | -58% | 7412 | -36% | -63% | 18% of 7899 | +99% |
| yes | 3513 | 3503 | -15% | -2% | 3478 | -25% | -10% | 3398 | -29% | -19% | 18% of 3503 | +26251% |
