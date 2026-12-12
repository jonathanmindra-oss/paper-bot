# Coin tracker

Updated 2026-12-12 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9391 (each once, at first sight)
- Scam filter: 6927 pass, 2464 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3124 | 3117 | -14% | -2% | 3095 | -23% | -8% | 2986 | -27% | -14% | 16% of 3117 | +29490% |
| soltracker | 5233 | 5213 | -17% | -49% | 5135 | -30% | -60% | 4809 | -34% | -64% | 15% of 5216 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9391 | 9360 | -15% | -27% | 9261 | -27% | -52% | 8829 | -31% | -58% | 18% of 9367 | +9919% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2464 | 2458 | -7% | -6% | 2435 | -34% | -50% | 2324 | -35% | -58% | 23% of 2459 | +37495% |
| pass | 6927 | 6902 | -18% | -33% | 6826 | -24% | -52% | 6505 | -30% | -58% | 16% of 6908 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6330 | 6306 | -18% | -49% | 6223 | -31% | -60% | 5871 | -35% | -65% | 17% of 6310 | +100% |
| yes | 3061 | 3054 | -8% | -1% | 3038 | -18% | -4% | 2958 | -23% | -9% | 20% of 3057 | +30038% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6241 | 6217 | -16% | -43% | 6140 | -29% | -57% | 5817 | -34% | -62% | 19% of 6224 | +99% |
| yes | 3124 | 3117 | -14% | -2% | 3095 | -23% | -8% | 2986 | -27% | -14% | 16% of 3117 | +29490% |
