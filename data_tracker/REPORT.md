# Coin tracker

Updated 2026-12-08 09:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7086 (each once, at first sight)
- Scam filter: 5182 pass, 1904 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1211 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2562 | 2561 | -12% | -1% | 2538 | -18% | -4% | 2407 | -20% | -8% | 13% of 2561 | +35945% |
| soltracker | 3456 | 3439 | -16% | -48% | 3371 | -29% | -59% | 3098 | -40% | -64% | 15% of 3442 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7086 | 7064 | -13% | -15% | 6974 | -25% | -43% | 6551 | -31% | -52% | 18% of 7071 | +13140% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1904 | 1901 | -6% | -3% | 1882 | -31% | -27% | 1788 | -32% | -45% | 20% of 1902 | +48474% |
| pass | 5182 | 5163 | -16% | -22% | 5092 | -22% | -46% | 4763 | -31% | -53% | 17% of 5169 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4401 | 4382 | -17% | -46% | 4307 | -30% | -58% | 3975 | -39% | -64% | 17% of 4386 | +101% |
| yes | 2685 | 2682 | -7% | -0% | 2667 | -16% | -3% | 2576 | -20% | -7% | 19% of 2685 | +34206% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4510 | 4489 | -14% | -38% | 4422 | -28% | -55% | 4130 | -38% | -61% | 20% of 4496 | +98% |
| yes | 2562 | 2561 | -12% | -1% | 2538 | -18% | -4% | 2407 | -20% | -8% | 13% of 2561 | +35945% |
