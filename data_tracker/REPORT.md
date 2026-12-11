# Coin tracker

Updated 2026-12-11 15:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8988 (each once, at first sight)
- Scam filter: 6621 pass, 2367 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3023 | 3014 | -14% | -2% | 2998 | -22% | -7% | 2848 | -25% | -12% | 16% of 3014 | +30441% |
| soltracker | 4927 | 4904 | -17% | -50% | 4832 | -29% | -60% | 4458 | -33% | -64% | 15% of 4907 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8988 | 8952 | -15% | -25% | 8864 | -26% | -51% | 8353 | -30% | -57% | 18% of 8959 | +10359% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2367 | 2356 | -7% | -6% | 2333 | -34% | -47% | 2215 | -34% | -57% | 22% of 2357 | +39128% |
| pass | 6621 | 6596 | -17% | -32% | 6531 | -23% | -51% | 6138 | -28% | -57% | 16% of 6602 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6000 | 5971 | -18% | -49% | 5894 | -30% | -60% | 5481 | -34% | -64% | 17% of 5975 | +101% |
| yes | 2988 | 2981 | -8% | -1% | 2970 | -18% | -4% | 2872 | -22% | -9% | 20% of 2984 | +30723% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5939 | 5912 | -15% | -42% | 5840 | -28% | -57% | 5479 | -33% | -62% | 19% of 5919 | +99% |
| yes | 3023 | 3014 | -14% | -2% | 2998 | -22% | -7% | 2848 | -25% | -12% | 16% of 3014 | +30441% |
