# Coin tracker

Updated 2026-12-12 17:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9605 (each once, at first sight)
- Scam filter: 7064 pass, 2541 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3172 | 3169 | -14% | -2% | 3139 | -23% | -8% | 3032 | -27% | -14% | 16% of 3169 | +29077% |
| soltracker | 5403 | 5379 | -17% | -50% | 5284 | -30% | -60% | 4963 | -35% | -64% | 15% of 5382 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9605 | 9574 | -15% | -28% | 9449 | -27% | -52% | 9029 | -32% | -58% | 18% of 9581 | +9724% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2541 | 2533 | -7% | -7% | 2487 | -35% | -51% | 2379 | -35% | -59% | 23% of 2534 | +36716% |
| pass | 7064 | 7041 | -18% | -34% | 6962 | -25% | -52% | 6650 | -30% | -58% | 16% of 7047 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6514 | 6486 | -18% | -49% | 6383 | -32% | -60% | 6038 | -36% | -65% | 17% of 6490 | +101% |
| yes | 3091 | 3088 | -8% | -1% | 3066 | -18% | -4% | 2991 | -23% | -9% | 21% of 3091 | +29765% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6407 | 6379 | -15% | -44% | 6284 | -30% | -57% | 5971 | -34% | -62% | 19% of 6386 | +100% |
| yes | 3172 | 3169 | -14% | -2% | 3139 | -23% | -8% | 3032 | -27% | -14% | 16% of 3169 | +29077% |
