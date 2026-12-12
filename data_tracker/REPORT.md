# Coin tracker

Updated 2026-12-12 13:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9479 (each once, at first sight)
- Scam filter: 6985 pass, 2494 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3148 | 3142 | -14% | -2% | 3114 | -22% | -8% | 3008 | -27% | -14% | 16% of 3142 | +29311% |
| soltracker | 5301 | 5283 | -17% | -50% | 5214 | -30% | -60% | 4874 | -34% | -65% | 15% of 5286 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9479 | 9451 | -15% | -27% | 9358 | -27% | -52% | 8916 | -31% | -58% | 18% of 9458 | +9817% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2494 | 2487 | -8% | -7% | 2457 | -34% | -51% | 2348 | -35% | -59% | 23% of 2488 | +37162% |
| pass | 6985 | 6964 | -18% | -33% | 6901 | -25% | -52% | 6568 | -30% | -58% | 16% of 6970 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6406 | 6385 | -19% | -49% | 6305 | -31% | -60% | 5939 | -35% | -65% | 17% of 6389 | +100% |
| yes | 3073 | 3066 | -8% | -1% | 3053 | -18% | -4% | 2977 | -23% | -9% | 20% of 3069 | +29891% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6305 | 6283 | -16% | -43% | 6218 | -29% | -57% | 5882 | -34% | -62% | 19% of 6290 | +99% |
| yes | 3148 | 3142 | -14% | -2% | 3114 | -22% | -8% | 3008 | -27% | -14% | 16% of 3142 | +29311% |
