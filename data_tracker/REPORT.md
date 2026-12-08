# Coin tracker

Updated 2026-12-08 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6953 (each once, at first sight)
- Scam filter: 5079 pass, 1874 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1139 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2533 | 2527 | -11% | -1% | 2480 | -17% | -4% | 2377 | -20% | -8% | 13% of 2527 | +36784% |
| soltracker | 3351 | 3338 | -15% | -48% | 3238 | -28% | -59% | 2994 | -40% | -64% | 15% of 3341 | +114% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6953 | 6931 | -13% | -14% | 6788 | -24% | -42% | 6347 | -32% | -52% | 18% of 6938 | +13498% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1874 | 1869 | -5% | -2% | 1843 | -31% | -27% | 1755 | -33% | -43% | 20% of 1870 | +49497% |
| pass | 5079 | 5062 | -16% | -21% | 4945 | -21% | -45% | 4592 | -31% | -54% | 17% of 5068 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4287 | 4270 | -16% | -46% | 4153 | -29% | -58% | 3822 | -40% | -64% | 17% of 4274 | +103% |
| yes | 2666 | 2661 | -7% | -0% | 2635 | -16% | -3% | 2525 | -20% | -7% | 19% of 2664 | +34621% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4406 | 4390 | -14% | -38% | 4294 | -28% | -55% | 3956 | -39% | -61% | 20% of 4397 | +100% |
| yes | 2533 | 2527 | -11% | -1% | 2480 | -17% | -4% | 2377 | -20% | -8% | 13% of 2527 | +36784% |
