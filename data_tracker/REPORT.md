# Coin tracker

Updated 2026-12-13 10:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10024 (each once, at first sight)
- Scam filter: 7333 pass, 2691 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3262 | 3258 | -15% | -2% | 3241 | -24% | -9% | 3138 | -27% | -16% | 17% of 3258 | +28165% |
| soltracker | 5735 | 5714 | -17% | -51% | 5639 | -31% | -60% | 5264 | -35% | -65% | 15% of 5717 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10024 | 9995 | -16% | -30% | 9903 | -28% | -53% | 9428 | -32% | -58% | 18% of 10002 | +9283% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2691 | 2682 | -8% | -9% | 2650 | -36% | -54% | 2476 | -36% | -60% | 23% of 2683 | +34465% |
| pass | 7333 | 7313 | -18% | -35% | 7253 | -25% | -53% | 6952 | -31% | -58% | 17% of 7319 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6865 | 6843 | -19% | -50% | 6767 | -32% | -61% | 6363 | -36% | -65% | 17% of 6847 | +101% |
| yes | 3159 | 3152 | -8% | -1% | 3136 | -19% | -4% | 3065 | -23% | -10% | 21% of 3155 | +29102% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6736 | 6711 | -16% | -45% | 6636 | -30% | -58% | 6264 | -35% | -62% | 19% of 6718 | +100% |
| yes | 3262 | 3258 | -15% | -2% | 3241 | -24% | -9% | 3138 | -27% | -16% | 17% of 3258 | +28165% |
