# Coin tracker

Updated 2026-12-13 05:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9932 (each once, at first sight)
- Scam filter: 7274 pass, 2658 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3243 | 3239 | -15% | -2% | 3205 | -23% | -9% | 3104 | -27% | -16% | 17% of 3239 | +28481% |
| soltracker | 5662 | 5638 | -17% | -50% | 5526 | -31% | -60% | 5177 | -35% | -64% | 16% of 5641 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9932 | 9900 | -15% | -29% | 9755 | -28% | -53% | 9311 | -32% | -58% | 18% of 9907 | +9423% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2658 | 2650 | -8% | -9% | 2601 | -35% | -54% | 2446 | -36% | -60% | 23% of 2651 | +35113% |
| pass | 7274 | 7250 | -18% | -35% | 7154 | -25% | -52% | 6865 | -31% | -58% | 17% of 7256 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6791 | 6766 | -19% | -50% | 6648 | -32% | -60% | 6266 | -36% | -65% | 17% of 6770 | +101% |
| yes | 3141 | 3134 | -8% | -1% | 3107 | -19% | -4% | 3045 | -24% | -10% | 21% of 3137 | +29373% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6663 | 6635 | -16% | -45% | 6524 | -30% | -58% | 6181 | -34% | -62% | 19% of 6642 | +101% |
| yes | 3243 | 3239 | -15% | -2% | 3205 | -23% | -9% | 3104 | -27% | -16% | 17% of 3239 | +28481% |
