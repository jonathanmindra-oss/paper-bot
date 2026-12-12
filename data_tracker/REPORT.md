# Coin tracker

Updated 2026-12-12 22:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9759 (each once, at first sight)
- Scam filter: 7157 pass, 2602 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3203 | 3196 | -14% | -2% | 3169 | -23% | -9% | 3070 | -27% | -15% | 17% of 3196 | +28803% |
| soltracker | 5528 | 5494 | -17% | -50% | 5380 | -31% | -60% | 5079 | -35% | -64% | 15% of 5497 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9759 | 9715 | -15% | -28% | 9575 | -28% | -52% | 9180 | -32% | -58% | 18% of 9722 | +9598% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2602 | 2583 | -8% | -8% | 2533 | -35% | -52% | 2411 | -36% | -59% | 23% of 2584 | +36054% |
| pass | 7157 | 7132 | -18% | -34% | 7042 | -25% | -52% | 6769 | -30% | -58% | 17% of 7138 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6650 | 6613 | -18% | -49% | 6487 | -32% | -60% | 6160 | -36% | -65% | 17% of 6617 | +101% |
| yes | 3109 | 3102 | -8% | -1% | 3088 | -19% | -4% | 3020 | -23% | -9% | 21% of 3105 | +29553% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6530 | 6493 | -16% | -44% | 6380 | -30% | -57% | 6084 | -34% | -62% | 19% of 6500 | +100% |
| yes | 3203 | 3196 | -14% | -2% | 3169 | -23% | -9% | 3070 | -27% | -15% | 17% of 3196 | +28803% |
