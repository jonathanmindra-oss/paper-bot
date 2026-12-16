# Coin tracker

Updated 2026-12-16 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11700 (each once, at first sight)
- Scam filter: 8392 pass, 3308 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3578 | 3574 | -15% | -3% | 3537 | -25% | -11% | 3442 | -29% | -19% | 18% of 3574 | +25814% |
| soltracker | 7109 | 7087 | -18% | -51% | 6982 | -30% | -61% | 6619 | -37% | -65% | 16% of 7093 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11700 | 11670 | -16% | -35% | 11530 | -28% | -55% | 11077 | -34% | -60% | 18% of 11680 | +7989% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3308 | 3298 | -10% | -20% | 3248 | -38% | -58% | 3081 | -40% | -64% | 23% of 3301 | +28141% |
| pass | 8392 | 8372 | -19% | -38% | 8282 | -24% | -54% | 7996 | -32% | -59% | 16% of 8379 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8308 | 8283 | -19% | -51% | 8171 | -31% | -61% | 7778 | -38% | -65% | 17% of 8290 | +104% |
| yes | 3392 | 3387 | -9% | -1% | 3359 | -20% | -5% | 3299 | -24% | -11% | 21% of 3390 | +27175% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8096 | 8070 | -17% | -47% | 7967 | -29% | -58% | 7609 | -36% | -63% | 19% of 8080 | +104% |
| yes | 3578 | 3574 | -15% | -3% | 3537 | -25% | -11% | 3442 | -29% | -19% | 18% of 3574 | +25814% |
