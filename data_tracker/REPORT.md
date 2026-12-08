# Coin tracker

Updated 2026-12-08 04:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6982 (each once, at first sight)
- Scam filter: 5099 pass, 1883 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1146 | -40% | -50% | 36% of 1242 | +63% |
| jup_trend | 2540 | 2535 | -11% | -1% | 2495 | -18% | -4% | 2388 | -20% | -8% | 13% of 2535 | +36563% |
| soltracker | 3373 | 3348 | -15% | -48% | 3267 | -29% | -59% | 3024 | -40% | -64% | 15% of 3351 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6982 | 6948 | -13% | -15% | 6831 | -24% | -42% | 6395 | -32% | -53% | 18% of 6955 | +13414% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1883 | 1873 | -5% | -2% | 1851 | -31% | -27% | 1766 | -33% | -44% | 20% of 1874 | +49284% |
| pass | 5099 | 5075 | -16% | -21% | 4980 | -22% | -45% | 4629 | -31% | -54% | 17% of 5081 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4312 | 4284 | -16% | -46% | 4191 | -29% | -58% | 3859 | -40% | -64% | 17% of 4288 | +102% |
| yes | 2670 | 2664 | -7% | -0% | 2640 | -16% | -3% | 2536 | -20% | -7% | 19% of 2667 | +34555% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4428 | 4399 | -14% | -38% | 4322 | -28% | -55% | 3993 | -39% | -61% | 20% of 4406 | +99% |
| yes | 2540 | 2535 | -11% | -1% | 2495 | -18% | -4% | 2388 | -20% | -8% | 13% of 2535 | +36563% |
