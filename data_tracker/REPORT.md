# Coin tracker

Updated 2026-12-12 15:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9548 (each once, at first sight)
- Scam filter: 7028 pass, 2520 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3159 | 3153 | -14% | -2% | 3133 | -23% | -8% | 3023 | -27% | -14% | 16% of 3153 | +29133% |
| soltracker | 5359 | 5331 | -17% | -50% | 5257 | -30% | -60% | 4925 | -35% | -65% | 15% of 5334 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9548 | 9510 | -15% | -27% | 9417 | -27% | -52% | 8982 | -32% | -58% | 18% of 9517 | +9756% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2520 | 2503 | -8% | -7% | 2472 | -34% | -51% | 2366 | -35% | -59% | 23% of 2504 | +36937% |
| pass | 7028 | 7007 | -18% | -34% | 6945 | -25% | -52% | 6616 | -30% | -58% | 16% of 7013 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6466 | 6435 | -19% | -49% | 6356 | -31% | -60% | 5997 | -36% | -65% | 17% of 6439 | +100% |
| yes | 3082 | 3075 | -8% | -1% | 3061 | -18% | -4% | 2985 | -23% | -9% | 20% of 3078 | +29813% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6363 | 6331 | -16% | -43% | 6258 | -30% | -57% | 5933 | -34% | -62% | 19% of 6338 | +99% |
| yes | 3159 | 3153 | -14% | -2% | 3133 | -23% | -8% | 3023 | -27% | -14% | 16% of 3153 | +29133% |
