# Coin tracker

Updated 2026-12-12 17:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9581 (each once, at first sight)
- Scam filter: 7047 pass, 2534 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3169 | 3163 | -14% | -2% | 3139 | -23% | -8% | 3028 | -27% | -14% | 16% of 3163 | +29077% |
| soltracker | 5382 | 5368 | -17% | -50% | 5271 | -30% | -60% | 4952 | -35% | -65% | 15% of 5371 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9581 | 9557 | -15% | -27% | 9436 | -27% | -52% | 9014 | -32% | -58% | 18% of 9564 | +9737% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2534 | 2528 | -7% | -7% | 2480 | -35% | -51% | 2377 | -35% | -59% | 23% of 2529 | +36818% |
| pass | 7047 | 7029 | -18% | -34% | 6956 | -25% | -52% | 6637 | -30% | -58% | 16% of 7035 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6490 | 6474 | -18% | -49% | 6370 | -31% | -60% | 6025 | -36% | -65% | 17% of 6478 | +100% |
| yes | 3091 | 3083 | -8% | -1% | 3066 | -18% | -4% | 2989 | -23% | -9% | 20% of 3086 | +29765% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6386 | 6368 | -15% | -44% | 6271 | -30% | -57% | 5960 | -34% | -62% | 19% of 6375 | +99% |
| yes | 3169 | 3163 | -14% | -2% | 3139 | -23% | -8% | 3028 | -27% | -14% | 16% of 3163 | +29077% |
