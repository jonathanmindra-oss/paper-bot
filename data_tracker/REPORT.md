# Coin tracker

Updated 2026-12-12 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9564 (each once, at first sight)
- Scam filter: 7035 pass, 2529 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3163 | 3153 | -14% | -2% | 3136 | -23% | -8% | 3024 | -27% | -14% | 16% of 3153 | +29105% |
| soltracker | 5371 | 5343 | -18% | -50% | 5257 | -30% | -60% | 4925 | -35% | -65% | 15% of 5346 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9564 | 9522 | -15% | -27% | 9420 | -27% | -52% | 8983 | -32% | -58% | 18% of 9529 | +9753% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2529 | 2511 | -8% | -7% | 2474 | -34% | -51% | 2366 | -35% | -59% | 23% of 2512 | +36907% |
| pass | 7035 | 7011 | -18% | -34% | 6946 | -25% | -52% | 6617 | -30% | -58% | 16% of 7017 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6478 | 6447 | -19% | -49% | 6356 | -31% | -60% | 5997 | -36% | -65% | 17% of 6451 | +100% |
| yes | 3086 | 3075 | -8% | -1% | 3064 | -18% | -4% | 2986 | -23% | -9% | 20% of 3078 | +29784% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6375 | 6343 | -16% | -44% | 6258 | -30% | -57% | 5933 | -34% | -62% | 19% of 6350 | +99% |
| yes | 3163 | 3153 | -14% | -2% | 3136 | -23% | -8% | 3024 | -27% | -14% | 16% of 3153 | +29105% |
