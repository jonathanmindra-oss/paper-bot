# Coin tracker

Updated 2026-12-12 19:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9634 (each once, at first sight)
- Scam filter: 7087 pass, 2547 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3179 | 3174 | -14% | -2% | 3148 | -23% | -8% | 3036 | -27% | -14% | 17% of 3174 | +28994% |
| soltracker | 5425 | 5400 | -17% | -50% | 5299 | -31% | -60% | 4997 | -35% | -64% | 15% of 5403 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9634 | 9600 | -15% | -28% | 9473 | -27% | -52% | 9067 | -32% | -58% | 18% of 9607 | +9699% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2547 | 2540 | -7% | -7% | 2493 | -35% | -51% | 2389 | -35% | -59% | 23% of 2541 | +36628% |
| pass | 7087 | 7060 | -18% | -34% | 6980 | -25% | -52% | 6678 | -30% | -58% | 17% of 7066 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6539 | 6510 | -18% | -49% | 6403 | -32% | -60% | 6073 | -36% | -65% | 17% of 6514 | +101% |
| yes | 3095 | 3090 | -8% | -1% | 3070 | -18% | -4% | 2994 | -23% | -9% | 21% of 3093 | +29726% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6429 | 6400 | -15% | -44% | 6299 | -30% | -57% | 6005 | -34% | -62% | 19% of 6407 | +100% |
| yes | 3179 | 3174 | -14% | -2% | 3148 | -23% | -8% | 3036 | -27% | -14% | 17% of 3174 | +28994% |
