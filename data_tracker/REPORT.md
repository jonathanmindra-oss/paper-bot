# Coin tracker

Updated 2026-12-08 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7227 (each once, at first sight)
- Scam filter: 5292 pass, 1935 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2596 | 2587 | -12% | -1% | 2564 | -18% | -4% | 2453 | -21% | -8% | 14% of 2587 | +35581% |
| soltracker | 3564 | 3549 | -16% | -48% | 3458 | -29% | -59% | 3163 | -39% | -64% | 15% of 3552 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7227 | 7199 | -13% | -16% | 7086 | -25% | -43% | 6687 | -31% | -52% | 18% of 7206 | +12933% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1935 | 1930 | -6% | -3% | 1904 | -32% | -29% | 1823 | -32% | -47% | 21% of 1931 | +47915% |
| pass | 5292 | 5269 | -16% | -23% | 5182 | -22% | -46% | 4864 | -31% | -53% | 17% of 5275 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4520 | 4501 | -17% | -46% | 4403 | -30% | -58% | 4071 | -39% | -64% | 17% of 4505 | +100% |
| yes | 2707 | 2698 | -7% | -0% | 2683 | -16% | -3% | 2616 | -20% | -7% | 19% of 2701 | +34002% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4617 | 4598 | -14% | -38% | 4508 | -29% | -55% | 4220 | -38% | -61% | 20% of 4605 | +98% |
| yes | 2596 | 2587 | -12% | -1% | 2564 | -18% | -4% | 2453 | -21% | -8% | 14% of 2587 | +35581% |
