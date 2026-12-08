# Coin tracker

Updated 2026-12-08 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6956 (each once, at first sight)
- Scam filter: 5082 pass, 1874 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1140 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2536 | 2530 | -11% | -1% | 2483 | -17% | -4% | 2379 | -20% | -8% | 13% of 2530 | +36740% |
| soltracker | 3351 | 3345 | -15% | -48% | 3248 | -28% | -59% | 3004 | -40% | -64% | 15% of 3348 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6956 | 6940 | -13% | -15% | 6801 | -24% | -42% | 6360 | -32% | -53% | 18% of 6947 | +13473% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1874 | 1872 | -5% | -2% | 1847 | -31% | -27% | 1758 | -33% | -43% | 20% of 1873 | +49390% |
| pass | 5082 | 5068 | -16% | -21% | 4954 | -21% | -45% | 4602 | -31% | -54% | 17% of 5074 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4288 | 4278 | -16% | -46% | 4165 | -29% | -58% | 3834 | -40% | -64% | 17% of 4282 | +103% |
| yes | 2668 | 2662 | -7% | -0% | 2636 | -16% | -3% | 2526 | -20% | -7% | 19% of 2665 | +34608% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4406 | 4396 | -14% | -38% | 4304 | -28% | -55% | 3967 | -39% | -61% | 20% of 4403 | +100% |
| yes | 2536 | 2530 | -11% | -1% | 2483 | -17% | -4% | 2379 | -20% | -8% | 13% of 2530 | +36740% |
