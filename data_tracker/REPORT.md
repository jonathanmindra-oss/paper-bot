# Coin tracker

Updated 2026-12-13 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9920 (each once, at first sight)
- Scam filter: 7265 pass, 2655 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3241 | 3238 | -15% | -2% | 3202 | -23% | -9% | 3103 | -27% | -15% | 17% of 3238 | +28507% |
| soltracker | 5652 | 5630 | -17% | -50% | 5526 | -31% | -60% | 5168 | -35% | -64% | 15% of 5633 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9920 | 9891 | -15% | -29% | 9752 | -28% | -53% | 9301 | -32% | -58% | 18% of 9898 | +9426% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2655 | 2647 | -8% | -9% | 2601 | -35% | -54% | 2443 | -36% | -60% | 23% of 2648 | +35113% |
| pass | 7265 | 7244 | -18% | -35% | 7151 | -25% | -53% | 6858 | -31% | -58% | 17% of 7250 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6781 | 6757 | -19% | -50% | 6647 | -32% | -60% | 6257 | -36% | -65% | 17% of 6761 | +101% |
| yes | 3139 | 3134 | -8% | -1% | 3105 | -19% | -4% | 3044 | -24% | -10% | 21% of 3137 | +29392% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6653 | 6627 | -16% | -44% | 6524 | -30% | -58% | 6172 | -34% | -62% | 19% of 6634 | +101% |
| yes | 3241 | 3238 | -15% | -2% | 3202 | -23% | -9% | 3103 | -27% | -15% | 17% of 3238 | +28507% |
