# Coin tracker

Updated 2026-12-12 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9442 (each once, at first sight)
- Scam filter: 6961 pass, 2481 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3139 | 3136 | -14% | -2% | 3104 | -23% | -8% | 3004 | -27% | -14% | 16% of 3136 | +29405% |
| soltracker | 5273 | 5256 | -17% | -50% | 5177 | -30% | -60% | 4846 | -34% | -64% | 15% of 5259 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9442 | 9419 | -15% | -27% | 9311 | -27% | -52% | 8884 | -31% | -58% | 18% of 9426 | +9866% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2481 | 2474 | -7% | -7% | 2446 | -34% | -50% | 2340 | -35% | -59% | 23% of 2475 | +37327% |
| pass | 6961 | 6945 | -18% | -33% | 6865 | -25% | -52% | 6544 | -30% | -58% | 16% of 6951 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6373 | 6355 | -18% | -49% | 6266 | -31% | -60% | 5910 | -36% | -65% | 17% of 6359 | +100% |
| yes | 3069 | 3064 | -8% | -1% | 3045 | -19% | -4% | 2974 | -23% | -9% | 20% of 3067 | +29969% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6277 | 6257 | -16% | -43% | 6181 | -29% | -57% | 5854 | -34% | -62% | 19% of 6264 | +99% |
| yes | 3139 | 3136 | -14% | -2% | 3104 | -23% | -8% | 3004 | -27% | -14% | 16% of 3136 | +29405% |
