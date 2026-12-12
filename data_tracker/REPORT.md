# Coin tracker

Updated 2026-12-12 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9423 (each once, at first sight)
- Scam filter: 6950 pass, 2473 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3133 | 3126 | -14% | -2% | 3100 | -23% | -8% | 2995 | -27% | -14% | 16% of 3126 | +29443% |
| soltracker | 5259 | 5241 | -17% | -50% | 5150 | -30% | -60% | 4832 | -34% | -64% | 15% of 5244 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9423 | 9396 | -15% | -27% | 9280 | -27% | -52% | 8861 | -31% | -58% | 18% of 9403 | +9899% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2473 | 2468 | -7% | -6% | 2437 | -34% | -50% | 2332 | -35% | -59% | 23% of 2469 | +37465% |
| pass | 6950 | 6928 | -18% | -33% | 6843 | -24% | -52% | 6529 | -30% | -58% | 16% of 6934 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6359 | 6337 | -19% | -49% | 6239 | -31% | -60% | 5894 | -35% | -65% | 17% of 6341 | +100% |
| yes | 3064 | 3059 | -8% | -1% | 3041 | -18% | -4% | 2967 | -23% | -9% | 20% of 3062 | +30009% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6264 | 6244 | -16% | -43% | 6154 | -29% | -57% | 5840 | -34% | -62% | 19% of 6251 | +99% |
| yes | 3133 | 3126 | -14% | -2% | 3100 | -23% | -8% | 2995 | -27% | -14% | 16% of 3126 | +29443% |
