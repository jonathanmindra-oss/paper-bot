# Coin tracker

Updated 2026-12-12 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9668 (each once, at first sight)
- Scam filter: 7108 pass, 2560 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3185 | 3181 | -14% | -2% | 3152 | -23% | -8% | 3048 | -27% | -14% | 17% of 3181 | +28958% |
| soltracker | 5454 | 5422 | -17% | -50% | 5319 | -31% | -60% | 5018 | -35% | -64% | 15% of 5425 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9668 | 9629 | -15% | -28% | 9497 | -27% | -52% | 9099 | -32% | -58% | 18% of 9636 | +9675% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2560 | 2546 | -7% | -7% | 2500 | -35% | -52% | 2398 | -36% | -59% | 23% of 2547 | +36526% |
| pass | 7108 | 7083 | -18% | -34% | 6997 | -25% | -52% | 6701 | -30% | -58% | 17% of 7089 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6571 | 6536 | -18% | -49% | 6423 | -32% | -60% | 6097 | -36% | -65% | 17% of 6540 | +100% |
| yes | 3097 | 3093 | -8% | -1% | 3074 | -19% | -4% | 3002 | -23% | -9% | 21% of 3096 | +29688% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6457 | 6422 | -15% | -44% | 6319 | -30% | -57% | 6025 | -34% | -62% | 19% of 6429 | +99% |
| yes | 3185 | 3181 | -14% | -2% | 3152 | -23% | -8% | 3048 | -27% | -14% | 17% of 3181 | +28958% |
