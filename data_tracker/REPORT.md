# Coin tracker

Updated 2026-12-13 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9921 (each once, at first sight)
- Scam filter: 7266 pass, 2655 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3242 | 3239 | -15% | -2% | 3203 | -23% | -9% | 3104 | -27% | -16% | 17% of 3239 | +28498% |
| soltracker | 5652 | 5630 | -17% | -50% | 5526 | -31% | -60% | 5168 | -35% | -64% | 15% of 5633 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9921 | 9892 | -15% | -29% | 9753 | -28% | -53% | 9302 | -32% | -58% | 18% of 9899 | +9425% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2655 | 2647 | -8% | -9% | 2601 | -35% | -54% | 2444 | -36% | -60% | 23% of 2648 | +35113% |
| pass | 7266 | 7245 | -18% | -35% | 7152 | -25% | -53% | 6858 | -31% | -58% | 17% of 7251 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6781 | 6758 | -19% | -50% | 6647 | -32% | -60% | 6257 | -36% | -65% | 17% of 6762 | +101% |
| yes | 3140 | 3134 | -8% | -1% | 3106 | -19% | -4% | 3045 | -24% | -10% | 21% of 3137 | +29383% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6653 | 6627 | -16% | -44% | 6524 | -30% | -58% | 6172 | -34% | -62% | 19% of 6634 | +101% |
| yes | 3242 | 3239 | -15% | -2% | 3203 | -23% | -9% | 3104 | -27% | -16% | 17% of 3239 | +28498% |
