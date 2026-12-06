# Coin tracker

Updated 2026-12-06 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6010 (each once, at first sight)
- Scam filter: 4339 pass, 1671 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1075 | 1062 | -9% | -9% | 1027 | -33% | -32% | 885 | -39% | -47% | 35% of 1066 | +66% |
| jup_trend | 2284 | 2280 | -10% | -1% | 2264 | -16% | -3% | 2163 | -20% | -6% | 11% of 2280 | +40285% |
| soltracker | 2803 | 2784 | -15% | -50% | 2732 | -26% | -60% | 2455 | -38% | -64% | 15% of 2787 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6010 | 5975 | -12% | -11% | 5874 | -23% | -39% | 5370 | -30% | -51% | 17% of 5982 | +15585% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1671 | 1661 | -5% | -2% | 1628 | -29% | -21% | 1485 | -30% | -33% | 19% of 1662 | +56015% |
| pass | 4339 | 4314 | -15% | -18% | 4246 | -20% | -43% | 3885 | -30% | -52% | 16% of 4320 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3571 | 3544 | -15% | -47% | 3461 | -28% | -59% | 3088 | -39% | -64% | 17% of 3548 | +106% |
| yes | 2439 | 2431 | -7% | -0% | 2413 | -14% | -3% | 2282 | -18% | -6% | 16% of 2434 | +37800% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3712 | 3681 | -13% | -40% | 3596 | -27% | -56% | 3193 | -37% | -61% | 20% of 3688 | +104% |
| yes | 2284 | 2280 | -10% | -1% | 2264 | -16% | -3% | 2163 | -20% | -6% | 11% of 2280 | +40285% |
