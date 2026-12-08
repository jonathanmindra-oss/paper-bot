# Coin tracker

Updated 2026-12-08 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7207 (each once, at first sight)
- Scam filter: 5276 pass, 1931 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2588 | 2582 | -12% | -1% | 2562 | -18% | -4% | 2447 | -21% | -8% | 14% of 2582 | +35608% |
| soltracker | 3552 | 3526 | -16% | -48% | 3454 | -29% | -59% | 3154 | -39% | -64% | 15% of 3529 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7207 | 7171 | -13% | -15% | 7080 | -25% | -43% | 6672 | -31% | -52% | 18% of 7178 | +12944% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1931 | 1926 | -6% | -3% | 1903 | -32% | -29% | 1822 | -32% | -46% | 21% of 1927 | +47940% |
| pass | 5276 | 5245 | -16% | -23% | 5177 | -22% | -46% | 4850 | -31% | -53% | 17% of 5251 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4505 | 4477 | -17% | -46% | 4398 | -30% | -58% | 4061 | -39% | -64% | 17% of 4481 | +100% |
| yes | 2702 | 2694 | -7% | -0% | 2682 | -16% | -3% | 2611 | -20% | -7% | 19% of 2697 | +34015% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4605 | 4575 | -14% | -38% | 4504 | -29% | -55% | 4211 | -38% | -61% | 20% of 4582 | +98% |
| yes | 2588 | 2582 | -12% | -1% | 2562 | -18% | -4% | 2447 | -21% | -8% | 14% of 2582 | +35608% |
