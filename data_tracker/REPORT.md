# Coin tracker

Updated 2026-12-13 03:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9897 (each once, at first sight)
- Scam filter: 7249 pass, 2648 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3237 | 3229 | -15% | -2% | 3195 | -23% | -9% | 3099 | -27% | -15% | 17% of 3229 | +28569% |
| soltracker | 5633 | 5611 | -17% | -50% | 5480 | -31% | -60% | 5150 | -35% | -64% | 15% of 5614 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9897 | 9864 | -15% | -29% | 9700 | -28% | -53% | 9279 | -32% | -58% | 18% of 9871 | +9476% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2648 | 2637 | -8% | -9% | 2577 | -35% | -53% | 2437 | -36% | -60% | 23% of 2638 | +35439% |
| pass | 7249 | 7227 | -18% | -35% | 7123 | -25% | -52% | 6842 | -31% | -58% | 17% of 7233 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6760 | 6737 | -19% | -50% | 6598 | -32% | -60% | 6239 | -36% | -65% | 17% of 6741 | +102% |
| yes | 3137 | 3127 | -8% | -1% | 3102 | -19% | -4% | 3040 | -24% | -10% | 21% of 3130 | +29420% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6634 | 6609 | -16% | -44% | 6479 | -30% | -58% | 6154 | -35% | -62% | 19% of 6616 | +101% |
| yes | 3237 | 3229 | -15% | -2% | 3195 | -23% | -9% | 3099 | -27% | -15% | 17% of 3229 | +28569% |
