# Coin tracker

Updated 2026-12-08 10:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7087 (each once, at first sight)
- Scam filter: 5183 pass, 1904 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1220 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2563 | 2561 | -12% | -1% | 2540 | -18% | -4% | 2410 | -20% | -8% | 13% of 2561 | +35916% |
| soltracker | 3456 | 3443 | -16% | -48% | 3371 | -29% | -59% | 3099 | -40% | -64% | 15% of 3446 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7087 | 7068 | -13% | -15% | 6976 | -25% | -43% | 6564 | -31% | -52% | 18% of 7075 | +13136% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1904 | 1901 | -6% | -3% | 1882 | -31% | -27% | 1789 | -32% | -45% | 20% of 1902 | +48474% |
| pass | 5183 | 5167 | -16% | -22% | 5094 | -22% | -46% | 4775 | -31% | -53% | 17% of 5173 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4402 | 4386 | -17% | -46% | 4309 | -30% | -58% | 3983 | -39% | -64% | 17% of 4390 | +101% |
| yes | 2685 | 2682 | -7% | -0% | 2667 | -16% | -3% | 2581 | -20% | -7% | 19% of 2685 | +34206% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4510 | 4493 | -14% | -38% | 4422 | -28% | -55% | 4140 | -38% | -61% | 20% of 4500 | +98% |
| yes | 2563 | 2561 | -12% | -1% | 2540 | -18% | -4% | 2410 | -20% | -8% | 13% of 2561 | +35916% |
