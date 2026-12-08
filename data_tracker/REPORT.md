# Coin tracker

Updated 2026-12-08 09:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7075 (each once, at first sight)
- Scam filter: 5173 pass, 1902 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1208 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2561 | 2560 | -12% | -1% | 2536 | -18% | -4% | 2407 | -20% | -8% | 13% of 2560 | +35973% |
| soltracker | 3446 | 3428 | -16% | -48% | 3356 | -29% | -59% | 3098 | -40% | -64% | 15% of 3431 | +111% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7075 | 7052 | -13% | -15% | 6957 | -24% | -42% | 6548 | -31% | -52% | 18% of 7059 | +13172% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1902 | 1900 | -6% | -3% | 1874 | -31% | -27% | 1788 | -32% | -45% | 20% of 1901 | +48680% |
| pass | 5173 | 5152 | -16% | -22% | 5083 | -22% | -46% | 4760 | -31% | -53% | 17% of 5158 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4390 | 4371 | -17% | -46% | 4292 | -30% | -58% | 3974 | -39% | -64% | 17% of 4375 | +101% |
| yes | 2685 | 2681 | -7% | -0% | 2665 | -16% | -3% | 2574 | -20% | -7% | 19% of 2684 | +34232% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4500 | 4478 | -14% | -38% | 4407 | -28% | -55% | 4127 | -38% | -61% | 20% of 4485 | +99% |
| yes | 2561 | 2560 | -12% | -1% | 2536 | -18% | -4% | 2407 | -20% | -8% | 13% of 2560 | +35973% |
