# Coin tracker

Updated 2026-12-12 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9532 (each once, at first sight)
- Scam filter: 7020 pass, 2512 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3156 | 3152 | -14% | -2% | 3130 | -23% | -8% | 3019 | -27% | -14% | 16% of 3152 | +29161% |
| soltracker | 5346 | 5318 | -17% | -50% | 5251 | -30% | -60% | 4912 | -34% | -65% | 15% of 5321 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9532 | 9496 | -15% | -27% | 9409 | -27% | -52% | 8965 | -32% | -58% | 18% of 9503 | +9765% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2512 | 2500 | -8% | -7% | 2470 | -34% | -51% | 2359 | -35% | -59% | 23% of 2501 | +36967% |
| pass | 7020 | 6996 | -18% | -34% | 6939 | -25% | -52% | 6606 | -30% | -58% | 16% of 7002 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6453 | 6422 | -19% | -49% | 6349 | -31% | -60% | 5981 | -36% | -65% | 17% of 6426 | +100% |
| yes | 3079 | 3074 | -8% | -1% | 3060 | -18% | -4% | 2984 | -23% | -9% | 20% of 3077 | +29823% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6350 | 6318 | -16% | -43% | 6253 | -29% | -57% | 5920 | -34% | -62% | 19% of 6325 | +99% |
| yes | 3156 | 3152 | -14% | -2% | 3130 | -23% | -8% | 3019 | -27% | -14% | 16% of 3152 | +29161% |
