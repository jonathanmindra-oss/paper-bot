# Coin tracker

Updated 2026-12-08 13:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7135 (each once, at first sight)
- Scam filter: 5221 pass, 1914 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2569 | 2566 | -12% | -1% | 2553 | -18% | -4% | 2423 | -20% | -8% | 13% of 2566 | +35734% |
| soltracker | 3498 | 3471 | -16% | -48% | 3412 | -29% | -59% | 3104 | -40% | -64% | 15% of 3474 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7135 | 7101 | -13% | -15% | 7029 | -25% | -43% | 6599 | -31% | -52% | 18% of 7108 | +13037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1914 | 1905 | -6% | -3% | 1894 | -32% | -29% | 1803 | -33% | -46% | 21% of 1906 | +48167% |
| pass | 5221 | 5196 | -16% | -22% | 5135 | -22% | -46% | 4796 | -31% | -53% | 17% of 5202 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4446 | 4417 | -17% | -46% | 4353 | -30% | -58% | 4006 | -39% | -64% | 17% of 4421 | +101% |
| yes | 2689 | 2684 | -7% | -0% | 2676 | -16% | -3% | 2593 | -20% | -7% | 19% of 2687 | +34091% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4552 | 4521 | -14% | -38% | 4462 | -28% | -55% | 4162 | -38% | -61% | 20% of 4528 | +98% |
| yes | 2569 | 2566 | -12% | -1% | 2553 | -18% | -4% | 2423 | -20% | -8% | 13% of 2566 | +35734% |
