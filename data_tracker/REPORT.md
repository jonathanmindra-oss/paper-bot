# Coin tracker

Updated 2026-12-03 07:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3513 (each once, at first sight)
- Scam filter: 2470 pass, 1043 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 500 | 488 | -3% | -29% | 445 | -44% | -60% | 312 | -47% | -68% | 33% of 492 | +89% |
| jup_trend | 1700 | 1683 | -8% | -0% | 1597 | -11% | -2% | 1415 | -12% | -2% | 9% of 1683 | +57090% |
| soltracker | 1423 | 1406 | -9% | -50% | 1319 | -16% | -59% | 951 | -29% | -62% | 12% of 1406 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3513 | 3468 | -8% | -6% | 3259 | -16% | -23% | 2604 | -21% | -25% | 13% of 3472 | +28037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1043 | 1026 | +1% | -1% | 972 | -22% | -6% | 793 | -19% | -6% | 15% of 1026 | +93823% |
| pass | 2470 | 2442 | -12% | -10% | 2287 | -14% | -33% | 1811 | -22% | -36% | 12% of 2446 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1785 | 1765 | -11% | -50% | 1651 | -22% | -61% | 1182 | -34% | -64% | 15% of 1766 | +122% |
| yes | 1728 | 1703 | -6% | -0% | 1608 | -10% | -2% | 1422 | -10% | -2% | 11% of 1706 | +56699% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1813 | 1785 | -9% | -46% | 1662 | -21% | -58% | 1189 | -32% | -62% | 17% of 1789 | +121% |
| yes | 1700 | 1683 | -8% | -0% | 1597 | -11% | -2% | 1415 | -12% | -2% | 9% of 1683 | +57090% |
