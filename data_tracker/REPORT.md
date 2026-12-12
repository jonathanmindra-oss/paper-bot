# Coin tracker

Updated 2026-12-12 12:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9471 (each once, at first sight)
- Scam filter: 6981 pass, 2490 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3146 | 3139 | -14% | -2% | 3109 | -22% | -8% | 3006 | -27% | -14% | 16% of 3139 | +29358% |
| soltracker | 5295 | 5277 | -17% | -50% | 5203 | -30% | -60% | 4865 | -34% | -65% | 15% of 5280 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9471 | 9442 | -15% | -27% | 9342 | -27% | -52% | 8905 | -31% | -58% | 18% of 9449 | +9834% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2490 | 2484 | -8% | -7% | 2452 | -34% | -51% | 2347 | -35% | -59% | 23% of 2485 | +37238% |
| pass | 6981 | 6958 | -18% | -33% | 6890 | -24% | -52% | 6558 | -30% | -58% | 16% of 6964 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6400 | 6376 | -19% | -49% | 6294 | -31% | -60% | 5930 | -35% | -65% | 17% of 6380 | +100% |
| yes | 3071 | 3066 | -8% | -1% | 3048 | -18% | -4% | 2975 | -23% | -9% | 20% of 3069 | +29940% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6299 | 6277 | -16% | -43% | 6207 | -29% | -57% | 5873 | -34% | -62% | 19% of 6284 | +99% |
| yes | 3146 | 3139 | -14% | -2% | 3109 | -22% | -8% | 3006 | -27% | -14% | 16% of 3139 | +29358% |
