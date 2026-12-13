# Coin tracker

Updated 2026-12-13 10:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10032 (each once, at first sight)
- Scam filter: 7338 pass, 2694 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3263 | 3258 | -15% | -2% | 3241 | -24% | -9% | 3138 | -27% | -16% | 17% of 3258 | +28165% |
| soltracker | 5742 | 5721 | -17% | -51% | 5650 | -31% | -60% | 5264 | -35% | -65% | 15% of 5724 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10032 | 10002 | -16% | -30% | 9914 | -28% | -53% | 9428 | -32% | -58% | 18% of 10009 | +9273% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2694 | 2683 | -8% | -9% | 2654 | -36% | -55% | 2476 | -36% | -60% | 23% of 2684 | +34413% |
| pass | 7338 | 7319 | -18% | -35% | 7260 | -25% | -53% | 6952 | -31% | -58% | 17% of 7325 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6872 | 6850 | -19% | -50% | 6778 | -32% | -61% | 6363 | -36% | -65% | 17% of 6854 | +101% |
| yes | 3160 | 3152 | -8% | -1% | 3136 | -19% | -4% | 3065 | -23% | -10% | 21% of 3155 | +29102% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6743 | 6718 | -16% | -45% | 6647 | -30% | -58% | 6264 | -35% | -62% | 19% of 6725 | +100% |
| yes | 3263 | 3258 | -15% | -2% | 3241 | -24% | -9% | 3138 | -27% | -16% | 17% of 3258 | +28165% |
