# Coin tracker

Updated 2026-12-08 10:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7092 (each once, at first sight)
- Scam filter: 5187 pass, 1905 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1223 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2564 | 2562 | -12% | -1% | 2545 | -18% | -4% | 2413 | -20% | -8% | 13% of 2562 | +35846% |
| soltracker | 3460 | 3453 | -16% | -48% | 3379 | -29% | -59% | 3100 | -40% | -64% | 15% of 3456 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7092 | 7079 | -13% | -15% | 6988 | -25% | -43% | 6571 | -31% | -52% | 18% of 7086 | +13114% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1905 | 1903 | -6% | -3% | 1885 | -31% | -28% | 1794 | -32% | -45% | 20% of 1904 | +48396% |
| pass | 5187 | 5176 | -16% | -22% | 5103 | -22% | -46% | 4777 | -31% | -53% | 17% of 5182 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4406 | 4397 | -17% | -46% | 4319 | -30% | -58% | 3985 | -39% | -64% | 17% of 4401 | +101% |
| yes | 2686 | 2682 | -7% | -0% | 2669 | -16% | -3% | 2586 | -20% | -7% | 19% of 2685 | +34180% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4514 | 4503 | -14% | -38% | 4429 | -28% | -55% | 4144 | -38% | -61% | 20% of 4510 | +98% |
| yes | 2564 | 2562 | -12% | -1% | 2545 | -18% | -4% | 2413 | -20% | -8% | 13% of 2562 | +35846% |
