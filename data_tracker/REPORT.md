# Coin tracker

Updated 2026-12-12 16:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9568 (each once, at first sight)
- Scam filter: 7038 pass, 2530 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3167 | 3158 | -14% | -2% | 3138 | -23% | -8% | 3027 | -27% | -14% | 16% of 3158 | +29087% |
| soltracker | 5371 | 5343 | -18% | -50% | 5264 | -30% | -60% | 4933 | -35% | -65% | 15% of 5346 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9568 | 9527 | -15% | -27% | 9428 | -27% | -52% | 8994 | -32% | -58% | 18% of 9534 | +9745% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2530 | 2511 | -8% | -7% | 2476 | -35% | -51% | 2368 | -35% | -59% | 23% of 2512 | +36878% |
| pass | 7038 | 7016 | -18% | -34% | 6952 | -25% | -52% | 6626 | -30% | -58% | 16% of 7022 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6479 | 6449 | -19% | -49% | 6363 | -31% | -60% | 6006 | -36% | -65% | 17% of 6453 | +100% |
| yes | 3089 | 3078 | -8% | -1% | 3065 | -18% | -4% | 2988 | -23% | -9% | 20% of 3081 | +29774% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6375 | 6343 | -16% | -44% | 6264 | -29% | -57% | 5941 | -34% | -62% | 19% of 6350 | +99% |
| yes | 3167 | 3158 | -14% | -2% | 3138 | -23% | -8% | 3027 | -27% | -14% | 16% of 3158 | +29087% |
