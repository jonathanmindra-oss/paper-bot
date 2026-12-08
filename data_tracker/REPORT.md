# Coin tracker

Updated 2026-12-08 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7003 (each once, at first sight)
- Scam filter: 5116 pass, 1887 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1162 | -40% | -49% | 36% of 1242 | +63% |
| jup_trend | 2547 | 2542 | -11% | -1% | 2507 | -18% | -4% | 2396 | -20% | -8% | 13% of 2542 | +36389% |
| soltracker | 3388 | 3378 | -16% | -48% | 3289 | -29% | -59% | 3045 | -40% | -64% | 15% of 3381 | +113% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7003 | 6984 | -13% | -15% | 6864 | -24% | -42% | 6440 | -31% | -52% | 18% of 6991 | +13350% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1887 | 1885 | -5% | -2% | 1855 | -31% | -27% | 1772 | -32% | -44% | 20% of 1886 | +49178% |
| pass | 5116 | 5099 | -16% | -21% | 5009 | -22% | -45% | 4668 | -31% | -54% | 17% of 5105 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4330 | 4316 | -16% | -46% | 4216 | -29% | -58% | 3889 | -39% | -64% | 17% of 4320 | +102% |
| yes | 2673 | 2668 | -7% | -0% | 2648 | -16% | -3% | 2551 | -20% | -7% | 19% of 2671 | +34451% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4442 | 4428 | -14% | -38% | 4343 | -28% | -55% | 4030 | -38% | -61% | 20% of 4435 | +99% |
| yes | 2547 | 2542 | -11% | -1% | 2507 | -18% | -4% | 2396 | -20% | -8% | 13% of 2542 | +36389% |
