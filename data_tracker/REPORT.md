# Coin tracker

Updated 2026-12-13 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9871 (each once, at first sight)
- Scam filter: 7233 pass, 2638 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3229 | 3224 | -15% | -2% | 3186 | -23% | -9% | 3095 | -27% | -15% | 17% of 3224 | +28650% |
| soltracker | 5614 | 5582 | -17% | -50% | 5463 | -31% | -60% | 5135 | -35% | -64% | 15% of 5585 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9871 | 9830 | -15% | -29% | 9674 | -28% | -53% | 9261 | -32% | -58% | 18% of 9837 | +9501% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2638 | 2621 | -8% | -8% | 2566 | -35% | -53% | 2435 | -36% | -60% | 23% of 2622 | +35591% |
| pass | 7233 | 7209 | -18% | -34% | 7108 | -25% | -52% | 6826 | -31% | -58% | 17% of 7215 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6741 | 6707 | -18% | -49% | 6579 | -32% | -60% | 6223 | -36% | -65% | 17% of 6711 | +102% |
| yes | 3130 | 3123 | -8% | -1% | 3095 | -19% | -4% | 3038 | -23% | -10% | 21% of 3126 | +29487% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6616 | 6580 | -16% | -44% | 6462 | -30% | -58% | 6140 | -35% | -62% | 19% of 6587 | +101% |
| yes | 3229 | 3224 | -15% | -2% | 3186 | -23% | -9% | 3095 | -27% | -15% | 17% of 3224 | +28650% |
