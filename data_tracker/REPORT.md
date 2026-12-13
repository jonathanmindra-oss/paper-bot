# Coin tracker

Updated 2026-12-13 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9934 (each once, at first sight)
- Scam filter: 7276 pass, 2658 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3245 | 3241 | -15% | -2% | 3209 | -23% | -9% | 3106 | -27% | -16% | 17% of 3241 | +28445% |
| soltracker | 5662 | 5649 | -17% | -50% | 5535 | -31% | -60% | 5183 | -35% | -64% | 15% of 5652 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9934 | 9913 | -15% | -29% | 9768 | -28% | -53% | 9319 | -32% | -58% | 18% of 9920 | +9410% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2658 | 2654 | -8% | -9% | 2605 | -35% | -54% | 2447 | -36% | -60% | 23% of 2655 | +35059% |
| pass | 7276 | 7259 | -18% | -35% | 7163 | -25% | -53% | 6872 | -30% | -58% | 17% of 7265 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6791 | 6777 | -19% | -50% | 6657 | -32% | -60% | 6272 | -36% | -65% | 17% of 6781 | +101% |
| yes | 3143 | 3136 | -8% | -1% | 3111 | -19% | -4% | 3047 | -23% | -10% | 21% of 3139 | +29336% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6663 | 6646 | -16% | -45% | 6533 | -30% | -58% | 6187 | -34% | -62% | 19% of 6653 | +101% |
| yes | 3245 | 3241 | -15% | -2% | 3209 | -23% | -9% | 3106 | -27% | -16% | 17% of 3241 | +28445% |
