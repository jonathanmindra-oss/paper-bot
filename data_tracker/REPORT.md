# Coin tracker

Updated 2026-12-08 07:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7046 (each once, at first sight)
- Scam filter: 5147 pass, 1899 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1183 | -39% | -47% | 36% of 1242 | +63% |
| jup_trend | 2553 | 2553 | -12% | -1% | 2528 | -18% | -4% | 2401 | -20% | -8% | 13% of 2553 | +36087% |
| soltracker | 3425 | 3404 | -16% | -48% | 3339 | -29% | -59% | 3079 | -40% | -64% | 15% of 3407 | +112% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7046 | 7021 | -13% | -15% | 6933 | -24% | -42% | 6499 | -31% | -52% | 18% of 7028 | +13217% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1899 | 1889 | -6% | -2% | 1869 | -31% | -27% | 1780 | -32% | -45% | 20% of 1890 | +48810% |
| pass | 5147 | 5132 | -16% | -22% | 5064 | -22% | -46% | 4719 | -31% | -53% | 17% of 5138 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4367 | 4345 | -16% | -46% | 4271 | -30% | -58% | 3935 | -39% | -64% | 17% of 4349 | +102% |
| yes | 2679 | 2676 | -7% | -0% | 2662 | -16% | -3% | 2564 | -20% | -7% | 19% of 2679 | +34270% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4479 | 4454 | -14% | -38% | 4391 | -28% | -55% | 4084 | -38% | -61% | 20% of 4461 | +99% |
| yes | 2553 | 2553 | -12% | -1% | 2528 | -18% | -4% | 2401 | -20% | -8% | 13% of 2553 | +36087% |
