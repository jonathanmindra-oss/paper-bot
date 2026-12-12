# Coin tracker

Updated 2026-12-12 13:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9501 (each once, at first sight)
- Scam filter: 7000 pass, 2501 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3150 | 3146 | -14% | -2% | 3120 | -23% | -8% | 3010 | -27% | -14% | 16% of 3146 | +29254% |
| soltracker | 5321 | 5298 | -17% | -50% | 5222 | -30% | -60% | 4885 | -34% | -64% | 15% of 5301 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9501 | 9470 | -15% | -27% | 9372 | -27% | -52% | 8929 | -31% | -58% | 18% of 9477 | +9803% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2501 | 2492 | -8% | -7% | 2460 | -34% | -51% | 2350 | -35% | -59% | 23% of 2493 | +37117% |
| pass | 7000 | 6978 | -18% | -33% | 6912 | -25% | -52% | 6579 | -30% | -58% | 16% of 6984 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6426 | 6402 | -19% | -49% | 6317 | -31% | -60% | 5950 | -36% | -65% | 17% of 6406 | +100% |
| yes | 3075 | 3068 | -8% | -1% | 3055 | -18% | -4% | 2979 | -23% | -9% | 20% of 3071 | +29872% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6325 | 6298 | -16% | -43% | 6226 | -29% | -57% | 5893 | -34% | -62% | 19% of 6305 | +99% |
| yes | 3150 | 3146 | -14% | -2% | 3120 | -23% | -8% | 3010 | -27% | -14% | 16% of 3146 | +29254% |
