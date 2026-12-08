# Coin tracker

Updated 2026-12-08 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6994 (each once, at first sight)
- Scam filter: 5108 pass, 1886 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1149 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2545 | 2538 | -11% | -1% | 2500 | -18% | -4% | 2389 | -20% | -8% | 13% of 2538 | +36490% |
| soltracker | 3381 | 3370 | -15% | -48% | 3280 | -29% | -59% | 3027 | -40% | -64% | 15% of 3373 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6994 | 6973 | -13% | -15% | 6849 | -24% | -42% | 6402 | -32% | -52% | 18% of 6980 | +13378% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1886 | 1882 | -5% | -2% | 1851 | -31% | -27% | 1766 | -33% | -44% | 20% of 1883 | +49284% |
| pass | 5108 | 5091 | -16% | -21% | 4998 | -22% | -45% | 4636 | -31% | -54% | 17% of 5097 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4322 | 4306 | -16% | -46% | 4205 | -30% | -58% | 3863 | -40% | -64% | 17% of 4310 | +102% |
| yes | 2672 | 2667 | -7% | -0% | 2644 | -16% | -3% | 2539 | -20% | -7% | 19% of 2670 | +34503% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4435 | 4421 | -14% | -38% | 4335 | -28% | -55% | 3999 | -39% | -61% | 20% of 4428 | +99% |
| yes | 2545 | 2538 | -11% | -1% | 2500 | -18% | -4% | 2389 | -20% | -8% | 13% of 2538 | +36490% |
