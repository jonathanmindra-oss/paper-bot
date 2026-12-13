# Coin tracker

Updated 2026-12-13 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10145 (each once, at first sight)
- Scam filter: 7413 pass, 2732 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3282 | 3274 | -14% | -2% | 3260 | -24% | -9% | 3163 | -27% | -16% | 17% of 3274 | +28001% |
| soltracker | 5839 | 5812 | -17% | -50% | 5733 | -31% | -60% | 5369 | -36% | -65% | 15% of 5815 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10145 | 10108 | -15% | -30% | 10016 | -28% | -53% | 9558 | -32% | -59% | 18% of 10115 | +9179% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2732 | 2718 | -8% | -10% | 2689 | -36% | -55% | 2528 | -37% | -60% | 23% of 2719 | +33967% |
| pass | 7413 | 7390 | -18% | -35% | 7327 | -25% | -53% | 7030 | -31% | -58% | 17% of 7396 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6971 | 6941 | -19% | -50% | 6862 | -32% | -61% | 6475 | -37% | -65% | 17% of 6945 | +101% |
| yes | 3174 | 3167 | -8% | -1% | 3154 | -19% | -4% | 3083 | -23% | -10% | 21% of 3170 | +28936% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6837 | 6808 | -16% | -45% | 6730 | -30% | -58% | 6369 | -35% | -62% | 19% of 6815 | +100% |
| yes | 3282 | 3274 | -14% | -2% | 3260 | -24% | -9% | 3163 | -27% | -16% | 17% of 3274 | +28001% |
