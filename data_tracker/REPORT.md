# Coin tracker

Updated 2026-12-08 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7022 (each once, at first sight)
- Scam filter: 5132 pass, 1890 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1168 | -39% | -49% | 36% of 1242 | +63% |
| jup_trend | 2550 | 2545 | -11% | -1% | 2514 | -18% | -4% | 2399 | -20% | -8% | 13% of 2545 | +36287% |
| soltracker | 3404 | 3385 | -16% | -48% | 3303 | -29% | -59% | 3055 | -40% | -64% | 15% of 3388 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7022 | 6994 | -13% | -15% | 6884 | -24% | -42% | 6458 | -31% | -52% | 18% of 7001 | +13311% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1890 | 1886 | -5% | -2% | 1861 | -31% | -27% | 1775 | -32% | -45% | 20% of 1887 | +49020% |
| pass | 5132 | 5108 | -16% | -21% | 5023 | -22% | -45% | 4683 | -31% | -53% | 17% of 5114 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4346 | 4324 | -16% | -46% | 4231 | -30% | -58% | 3902 | -39% | -64% | 17% of 4328 | +102% |
| yes | 2676 | 2670 | -7% | -0% | 2653 | -16% | -3% | 2556 | -20% | -7% | 19% of 2673 | +34386% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4458 | 4435 | -14% | -38% | 4356 | -28% | -55% | 4045 | -38% | -61% | 20% of 4442 | +99% |
| yes | 2550 | 2545 | -11% | -1% | 2514 | -18% | -4% | 2399 | -20% | -8% | 13% of 2545 | +36287% |
