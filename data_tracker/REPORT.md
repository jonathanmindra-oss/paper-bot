# Coin tracker

Updated 2026-12-14 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10466 (each once, at first sight)
- Scam filter: 7615 pass, 2851 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3321 | 3318 | -14% | -2% | 3304 | -24% | -9% | 3244 | -28% | -18% | 17% of 3318 | +27629% |
| soltracker | 6122 | 6117 | -18% | -51% | 6009 | -32% | -61% | 5660 | -36% | -65% | 16% of 6120 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10466 | 10454 | -16% | -31% | 10332 | -29% | -54% | 9927 | -33% | -59% | 18% of 10461 | +8901% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2851 | 2850 | -9% | -13% | 2798 | -37% | -56% | 2657 | -37% | -62% | 23% of 2851 | +32649% |
| pass | 7615 | 7604 | -18% | -36% | 7534 | -26% | -53% | 7270 | -31% | -59% | 16% of 7610 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7255 | 7249 | -19% | -51% | 7140 | -33% | -61% | 6788 | -37% | -65% | 17% of 7253 | +101% |
| yes | 3211 | 3205 | -8% | -1% | 3192 | -19% | -4% | 3139 | -24% | -10% | 21% of 3208 | +28593% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7119 | 7110 | -16% | -46% | 7002 | -31% | -58% | 6657 | -35% | -63% | 19% of 7117 | +100% |
| yes | 3321 | 3318 | -14% | -2% | 3304 | -24% | -9% | 3244 | -28% | -18% | 17% of 3318 | +27629% |
