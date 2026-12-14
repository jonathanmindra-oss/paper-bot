# Coin tracker

Updated 2026-12-14 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10468 (each once, at first sight)
- Scam filter: 7617 pass, 2851 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3323 | 3318 | -14% | -2% | 3306 | -24% | -9% | 3245 | -28% | -18% | 17% of 3318 | +27612% |
| soltracker | 6122 | 6117 | -18% | -51% | 6023 | -32% | -60% | 5667 | -36% | -65% | 16% of 6120 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10468 | 10454 | -16% | -31% | 10348 | -29% | -54% | 9935 | -33% | -59% | 18% of 10461 | +8888% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2851 | 2850 | -9% | -13% | 2807 | -37% | -56% | 2659 | -38% | -62% | 23% of 2851 | +32545% |
| pass | 7617 | 7604 | -18% | -36% | 7541 | -26% | -53% | 7276 | -31% | -59% | 16% of 7610 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7255 | 7249 | -19% | -51% | 7154 | -33% | -61% | 6795 | -37% | -65% | 17% of 7253 | +101% |
| yes | 3213 | 3205 | -8% | -1% | 3194 | -19% | -4% | 3140 | -24% | -10% | 21% of 3208 | +28575% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7119 | 7110 | -16% | -46% | 7016 | -31% | -58% | 6664 | -35% | -63% | 19% of 7117 | +100% |
| yes | 3323 | 3318 | -14% | -2% | 3306 | -24% | -9% | 3245 | -28% | -18% | 17% of 3318 | +27612% |
