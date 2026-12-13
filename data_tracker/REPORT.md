# Coin tracker

Updated 2026-12-13 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9986 (each once, at first sight)
- Scam filter: 7307 pass, 2679 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3250 | 3247 | -15% | -2% | 3228 | -24% | -9% | 3124 | -27% | -16% | 17% of 3247 | +28278% |
| soltracker | 5709 | 5693 | -18% | -50% | 5612 | -31% | -60% | 5231 | -35% | -65% | 15% of 5696 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9986 | 9963 | -16% | -30% | 9864 | -28% | -53% | 9385 | -32% | -58% | 18% of 9970 | +9319% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2679 | 2671 | -9% | -9% | 2637 | -36% | -54% | 2463 | -36% | -60% | 23% of 2672 | +34635% |
| pass | 7307 | 7292 | -18% | -35% | 7227 | -25% | -53% | 6922 | -31% | -58% | 17% of 7298 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6839 | 6821 | -19% | -50% | 6738 | -32% | -61% | 6327 | -36% | -65% | 17% of 6825 | +101% |
| yes | 3147 | 3142 | -8% | -1% | 3126 | -19% | -4% | 3058 | -23% | -10% | 21% of 3145 | +29195% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6710 | 6690 | -16% | -45% | 6610 | -30% | -58% | 6235 | -35% | -62% | 19% of 6697 | +100% |
| yes | 3250 | 3247 | -15% | -2% | 3228 | -24% | -9% | 3124 | -27% | -16% | 17% of 3247 | +28278% |
