# Coin tracker

Updated 2026-12-13 12:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10072 (each once, at first sight)
- Scam filter: 7367 pass, 2705 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3270 | 3267 | -14% | -2% | 3247 | -24% | -9% | 3146 | -27% | -16% | 17% of 3267 | +28113% |
| soltracker | 5775 | 5752 | -18% | -50% | 5687 | -31% | -60% | 5299 | -35% | -65% | 15% of 5755 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10072 | 10042 | -16% | -30% | 9957 | -28% | -53% | 9471 | -32% | -59% | 18% of 10049 | +9233% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2705 | 2698 | -8% | -9% | 2670 | -36% | -55% | 2492 | -36% | -60% | 23% of 2699 | +34208% |
| pass | 7367 | 7344 | -18% | -35% | 7287 | -25% | -53% | 6979 | -31% | -58% | 17% of 7350 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6905 | 6881 | -19% | -50% | 6815 | -32% | -61% | 6403 | -37% | -65% | 17% of 6885 | +101% |
| yes | 3167 | 3161 | -8% | -1% | 3142 | -19% | -4% | 3068 | -23% | -10% | 21% of 3164 | +29047% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6776 | 6749 | -16% | -45% | 6684 | -30% | -58% | 6299 | -35% | -62% | 19% of 6756 | +100% |
| yes | 3270 | 3267 | -14% | -2% | 3247 | -24% | -9% | 3146 | -27% | -16% | 17% of 3267 | +28113% |
