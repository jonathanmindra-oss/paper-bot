# Coin tracker

Updated 2026-12-14 04:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10463 (each once, at first sight)
- Scam filter: 7612 pass, 2851 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3320 | 3316 | -14% | -2% | 3301 | -24% | -9% | 3242 | -28% | -18% | 17% of 3316 | +27654% |
| soltracker | 6120 | 6111 | -18% | -51% | 5996 | -32% | -60% | 5650 | -36% | -65% | 16% of 6114 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10463 | 10446 | -16% | -31% | 10316 | -29% | -54% | 9915 | -33% | -59% | 18% of 10453 | +8915% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2851 | 2848 | -9% | -13% | 2792 | -37% | -56% | 2654 | -37% | -62% | 23% of 2849 | +32719% |
| pass | 7612 | 7598 | -18% | -36% | 7524 | -26% | -53% | 7261 | -31% | -59% | 16% of 7604 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7253 | 7243 | -19% | -51% | 7127 | -33% | -61% | 6778 | -37% | -65% | 17% of 7247 | +101% |
| yes | 3210 | 3203 | -8% | -1% | 3189 | -19% | -4% | 3137 | -24% | -10% | 21% of 3206 | +28620% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7117 | 7104 | -16% | -46% | 6989 | -31% | -58% | 6647 | -35% | -63% | 19% of 7111 | +100% |
| yes | 3320 | 3316 | -14% | -2% | 3301 | -24% | -9% | 3242 | -28% | -18% | 17% of 3316 | +27654% |
