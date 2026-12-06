# Coin tracker

Updated 2026-12-06 12:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5939 (each once, at first sight)
- Scam filter: 4292 pass, 1647 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1056 | 1042 | -8% | -9% | 1014 | -33% | -32% | 873 | -39% | -46% | 35% of 1046 | +66% |
| jup_trend | 2268 | 2267 | -10% | -1% | 2255 | -16% | -3% | 2134 | -20% | -6% | 11% of 2267 | +40445% |
| soltracker | 2765 | 2750 | -15% | -50% | 2696 | -26% | -59% | 2404 | -39% | -64% | 15% of 2753 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5939 | 5909 | -12% | -11% | 5818 | -22% | -38% | 5279 | -30% | -51% | 17% of 5916 | +15734% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1647 | 1639 | -5% | -2% | 1610 | -29% | -19% | 1454 | -30% | -33% | 19% of 1640 | +56639% |
| pass | 4292 | 4270 | -15% | -18% | 4208 | -20% | -42% | 3825 | -30% | -52% | 16% of 4276 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3516 | 3491 | -16% | -47% | 3418 | -28% | -59% | 3026 | -40% | -64% | 17% of 3495 | +106% |
| yes | 2423 | 2418 | -7% | -0% | 2400 | -14% | -3% | 2253 | -18% | -6% | 16% of 2421 | +38004% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3657 | 3628 | -13% | -40% | 3549 | -26% | -56% | 3131 | -38% | -61% | 20% of 3635 | +104% |
| yes | 2268 | 2267 | -10% | -1% | 2255 | -16% | -3% | 2134 | -20% | -6% | 11% of 2267 | +40445% |
