# Coin tracker

Updated 2026-12-08 05:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7014 (each once, at first sight)
- Scam filter: 5126 pass, 1888 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1168 | -39% | -49% | 36% of 1242 | +63% |
| jup_trend | 2548 | 2545 | -11% | -1% | 2514 | -18% | -4% | 2398 | -20% | -8% | 13% of 2545 | +36287% |
| soltracker | 3398 | 3378 | -16% | -48% | 3303 | -29% | -59% | 3045 | -40% | -64% | 15% of 3381 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7014 | 6987 | -13% | -15% | 6884 | -24% | -42% | 6448 | -31% | -52% | 18% of 6994 | +13311% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1888 | 1885 | -5% | -2% | 1861 | -31% | -27% | 1772 | -32% | -44% | 20% of 1886 | +49020% |
| pass | 5126 | 5102 | -16% | -21% | 5023 | -22% | -45% | 4676 | -31% | -53% | 17% of 5108 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4340 | 4318 | -16% | -46% | 4231 | -30% | -58% | 3892 | -39% | -64% | 17% of 4322 | +102% |
| yes | 2674 | 2669 | -7% | -0% | 2653 | -16% | -3% | 2556 | -20% | -7% | 19% of 2672 | +34386% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4452 | 4428 | -14% | -38% | 4356 | -28% | -55% | 4036 | -38% | -61% | 20% of 4435 | +99% |
| yes | 2548 | 2545 | -11% | -1% | 2514 | -18% | -4% | 2398 | -20% | -8% | 13% of 2545 | +36287% |
