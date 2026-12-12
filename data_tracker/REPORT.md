# Coin tracker

Updated 2026-12-12 19:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9648 (each once, at first sight)
- Scam filter: 7098 pass, 2550 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3182 | 3175 | -14% | -2% | 3149 | -23% | -8% | 3039 | -27% | -14% | 17% of 3175 | +28985% |
| soltracker | 5437 | 5411 | -17% | -50% | 5299 | -31% | -60% | 4997 | -35% | -64% | 15% of 5414 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9648 | 9612 | -15% | -28% | 9474 | -27% | -52% | 9070 | -32% | -58% | 18% of 9619 | +9698% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2550 | 2543 | -7% | -7% | 2493 | -35% | -51% | 2389 | -35% | -59% | 23% of 2544 | +36628% |
| pass | 7098 | 7069 | -18% | -34% | 6981 | -25% | -52% | 6681 | -30% | -58% | 17% of 7075 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6552 | 6522 | -18% | -49% | 6403 | -32% | -60% | 6074 | -36% | -65% | 17% of 6526 | +101% |
| yes | 3096 | 3090 | -8% | -1% | 3071 | -18% | -4% | 2996 | -23% | -9% | 21% of 3093 | +29716% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6440 | 6411 | -15% | -44% | 6299 | -30% | -57% | 6005 | -34% | -62% | 19% of 6418 | +100% |
| yes | 3182 | 3175 | -14% | -2% | 3149 | -23% | -8% | 3039 | -27% | -14% | 17% of 3175 | +28985% |
