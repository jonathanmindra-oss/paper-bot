# Coin tracker

Updated 2026-12-13 12:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10059 (each once, at first sight)
- Scam filter: 7356 pass, 2703 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3267 | 3266 | -14% | -2% | 3245 | -24% | -9% | 3142 | -27% | -16% | 17% of 3266 | +28130% |
| soltracker | 5765 | 5745 | -18% | -51% | 5677 | -31% | -60% | 5284 | -35% | -65% | 15% of 5748 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10059 | 10034 | -16% | -30% | 9945 | -28% | -53% | 9452 | -32% | -59% | 18% of 10041 | +9244% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2703 | 2698 | -8% | -9% | 2664 | -36% | -55% | 2487 | -36% | -60% | 23% of 2699 | +34285% |
| pass | 7356 | 7336 | -18% | -35% | 7281 | -25% | -53% | 6965 | -31% | -58% | 17% of 7342 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6895 | 6874 | -19% | -50% | 6805 | -32% | -61% | 6386 | -37% | -65% | 17% of 6878 | +101% |
| yes | 3164 | 3160 | -8% | -1% | 3140 | -19% | -4% | 3066 | -23% | -10% | 21% of 3163 | +29065% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6766 | 6742 | -16% | -45% | 6674 | -30% | -58% | 6284 | -35% | -62% | 19% of 6749 | +100% |
| yes | 3267 | 3266 | -14% | -2% | 3245 | -24% | -9% | 3142 | -27% | -16% | 17% of 3266 | +28130% |
