# Coin tracker

Updated 2026-12-08 10:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7091 (each once, at first sight)
- Scam filter: 5186 pass, 1905 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1221 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2563 | 2561 | -12% | -1% | 2542 | -18% | -4% | 2411 | -20% | -8% | 13% of 2561 | +35888% |
| soltracker | 3460 | 3443 | -16% | -48% | 3379 | -29% | -59% | 3100 | -40% | -64% | 15% of 3446 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7091 | 7068 | -13% | -15% | 6985 | -25% | -43% | 6567 | -31% | -52% | 18% of 7075 | +13119% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1905 | 1901 | -6% | -3% | 1885 | -31% | -28% | 1790 | -32% | -46% | 20% of 1902 | +48396% |
| pass | 5186 | 5167 | -16% | -22% | 5100 | -22% | -46% | 4777 | -31% | -53% | 17% of 5173 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4406 | 4386 | -17% | -46% | 4317 | -30% | -58% | 3985 | -39% | -64% | 17% of 4390 | +101% |
| yes | 2685 | 2682 | -7% | -0% | 2668 | -16% | -3% | 2582 | -20% | -7% | 19% of 2685 | +34193% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4514 | 4493 | -14% | -38% | 4429 | -28% | -55% | 4142 | -38% | -61% | 20% of 4500 | +98% |
| yes | 2563 | 2561 | -12% | -1% | 2542 | -18% | -4% | 2411 | -20% | -8% | 13% of 2561 | +35888% |
