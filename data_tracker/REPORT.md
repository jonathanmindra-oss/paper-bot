# Coin tracker

Updated 2026-12-08 04:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6990 (each once, at first sight)
- Scam filter: 5104 pass, 1886 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1147 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2541 | 2536 | -11% | -1% | 2498 | -18% | -4% | 2388 | -20% | -8% | 13% of 2536 | +36519% |
| soltracker | 3381 | 3355 | -15% | -48% | 3267 | -29% | -59% | 3027 | -40% | -64% | 15% of 3358 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6990 | 6956 | -13% | -15% | 6834 | -24% | -42% | 6399 | -32% | -53% | 18% of 6963 | +13408% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1886 | 1874 | -5% | -2% | 1851 | -31% | -27% | 1766 | -33% | -44% | 20% of 1875 | +49284% |
| pass | 5104 | 5082 | -16% | -21% | 4983 | -22% | -45% | 4633 | -31% | -54% | 17% of 5088 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4320 | 4291 | -16% | -46% | 4191 | -29% | -58% | 3862 | -40% | -64% | 17% of 4295 | +102% |
| yes | 2670 | 2665 | -7% | -0% | 2643 | -16% | -3% | 2537 | -20% | -7% | 19% of 2668 | +34516% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4435 | 4406 | -14% | -38% | 4322 | -28% | -55% | 3997 | -39% | -61% | 20% of 4413 | +99% |
| yes | 2541 | 2536 | -11% | -1% | 2498 | -18% | -4% | 2388 | -20% | -8% | 13% of 2536 | +36519% |
