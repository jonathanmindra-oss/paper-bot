# Coin tracker

Updated 2026-12-12 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9449 (each once, at first sight)
- Scam filter: 6964 pass, 2485 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3139 | 3138 | -14% | -2% | 3106 | -22% | -8% | 3006 | -27% | -14% | 16% of 3138 | +29386% |
| soltracker | 5280 | 5263 | -17% | -50% | 5183 | -30% | -60% | 4851 | -34% | -65% | 15% of 5266 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9449 | 9427 | -15% | -27% | 9319 | -27% | -52% | 8891 | -31% | -58% | 18% of 9434 | +9858% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2485 | 2476 | -7% | -7% | 2447 | -34% | -50% | 2341 | -35% | -59% | 23% of 2477 | +37312% |
| pass | 6964 | 6951 | -18% | -33% | 6872 | -24% | -52% | 6550 | -30% | -58% | 16% of 6957 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6380 | 6362 | -18% | -49% | 6272 | -31% | -60% | 5916 | -36% | -65% | 17% of 6366 | +100% |
| yes | 3069 | 3065 | -8% | -1% | 3047 | -18% | -4% | 2975 | -23% | -9% | 20% of 3068 | +29950% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6284 | 6263 | -16% | -43% | 6187 | -29% | -57% | 5859 | -34% | -62% | 19% of 6270 | +99% |
| yes | 3139 | 3138 | -14% | -2% | 3106 | -22% | -8% | 3006 | -27% | -14% | 16% of 3138 | +29386% |
