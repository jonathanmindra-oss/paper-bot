# Coin tracker

Updated 2026-12-12 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9264 (each once, at first sight)
- Scam filter: 6828 pass, 2436 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3092 | 3085 | -14% | -2% | 3048 | -22% | -8% | 2952 | -26% | -13% | 16% of 3085 | +29943% |
| soltracker | 5137 | 5112 | -17% | -49% | 5018 | -30% | -60% | 4701 | -34% | -64% | 15% of 5115 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9264 | 9228 | -15% | -26% | 9099 | -27% | -51% | 8691 | -31% | -57% | 18% of 9235 | +10094% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2436 | 2428 | -7% | -6% | 2398 | -34% | -50% | 2288 | -35% | -58% | 23% of 2429 | +38072% |
| pass | 6828 | 6800 | -18% | -32% | 6701 | -24% | -51% | 6403 | -29% | -57% | 16% of 6806 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6224 | 6196 | -18% | -49% | 6097 | -31% | -60% | 5752 | -35% | -65% | 17% of 6200 | +101% |
| yes | 3040 | 3032 | -8% | -1% | 3002 | -18% | -4% | 2939 | -23% | -9% | 20% of 3035 | +30397% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6146 | 6117 | -15% | -43% | 6025 | -29% | -57% | 5713 | -33% | -62% | 19% of 6124 | +100% |
| yes | 3092 | 3085 | -14% | -2% | 3048 | -22% | -8% | 2952 | -26% | -13% | 16% of 3085 | +29943% |
