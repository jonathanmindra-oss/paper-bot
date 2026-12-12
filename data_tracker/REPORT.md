# Coin tracker

Updated 2026-12-12 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9529 (each once, at first sight)
- Scam filter: 7017 pass, 2512 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3153 | 3150 | -14% | -2% | 3128 | -23% | -8% | 3017 | -27% | -14% | 16% of 3150 | +29180% |
| soltracker | 5346 | 5318 | -17% | -50% | 5242 | -30% | -60% | 4905 | -34% | -65% | 15% of 5321 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9529 | 9494 | -15% | -27% | 9399 | -27% | -52% | 8956 | -31% | -58% | 18% of 9501 | +9775% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2512 | 2500 | -8% | -7% | 2468 | -34% | -51% | 2356 | -35% | -59% | 23% of 2501 | +36997% |
| pass | 7017 | 6994 | -18% | -34% | 6931 | -25% | -52% | 6600 | -30% | -58% | 16% of 7000 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6451 | 6422 | -19% | -49% | 6339 | -31% | -60% | 5973 | -36% | -65% | 17% of 6426 | +100% |
| yes | 3078 | 3072 | -8% | -1% | 3060 | -18% | -4% | 2983 | -23% | -9% | 20% of 3075 | +29823% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6350 | 6318 | -16% | -43% | 6245 | -29% | -57% | 5913 | -34% | -62% | 19% of 6325 | +99% |
| yes | 3153 | 3150 | -14% | -2% | 3128 | -23% | -8% | 3017 | -27% | -14% | 16% of 3150 | +29180% |
