# Coin tracker

Updated 2026-12-12 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9491 (each once, at first sight)
- Scam filter: 6993 pass, 2498 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3149 | 3142 | -14% | -2% | 3117 | -23% | -8% | 3009 | -27% | -14% | 16% of 3142 | +29282% |
| soltracker | 5312 | 5292 | -17% | -50% | 5222 | -30% | -60% | 4885 | -34% | -64% | 15% of 5295 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9491 | 9460 | -15% | -27% | 9369 | -27% | -52% | 8928 | -31% | -58% | 18% of 9467 | +9806% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2498 | 2489 | -8% | -7% | 2460 | -34% | -51% | 2350 | -35% | -59% | 23% of 2490 | +37117% |
| pass | 6993 | 6971 | -18% | -33% | 6909 | -25% | -52% | 6578 | -30% | -58% | 16% of 6977 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6417 | 6394 | -19% | -49% | 6315 | -31% | -60% | 5950 | -36% | -65% | 17% of 6398 | +100% |
| yes | 3074 | 3066 | -8% | -1% | 3054 | -18% | -4% | 2978 | -23% | -9% | 20% of 3069 | +29881% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6316 | 6292 | -16% | -43% | 6226 | -29% | -57% | 5893 | -34% | -62% | 19% of 6299 | +99% |
| yes | 3149 | 3142 | -14% | -2% | 3117 | -23% | -8% | 3009 | -27% | -14% | 16% of 3142 | +29282% |
