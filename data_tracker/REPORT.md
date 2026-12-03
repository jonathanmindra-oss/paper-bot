# Coin tracker

Updated 2026-12-03 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3266 (each once, at first sight)
- Scam filter: 2292 pass, 974 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 451 | 438 | -2% | -29% | 390 | -45% | -62% | 283 | -45% | -67% | 32% of 442 | +91% |
| jup_trend | 1598 | 1590 | -8% | -0% | 1515 | -11% | -2% | 1348 | -12% | -2% | 9% of 1590 | +60177% |
| soltracker | 1319 | 1297 | -11% | -50% | 1192 | -12% | -59% | 873 | -38% | -62% | 12% of 1297 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3266 | 3225 | -9% | -5% | 3005 | -14% | -19% | 2435 | -23% | -23% | 13% of 3229 | +30401% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 974 | 962 | -1% | -1% | 908 | -20% | -4% | 744 | -17% | -5% | 15% of 962 | +100432% |
| pass | 2292 | 2263 | -13% | -9% | 2097 | -12% | -29% | 1691 | -26% | -35% | 12% of 2267 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1653 | 1624 | -12% | -50% | 1480 | -19% | -60% | 1087 | -41% | -64% | 15% of 1625 | +126% |
| yes | 1613 | 1601 | -6% | -0% | 1525 | -10% | -2% | 1348 | -9% | -1% | 11% of 1604 | +59782% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1668 | 1635 | -10% | -46% | 1490 | -18% | -58% | 1087 | -38% | -62% | 16% of 1639 | +125% |
| yes | 1598 | 1590 | -8% | -0% | 1515 | -11% | -2% | 1348 | -12% | -2% | 9% of 1590 | +60177% |
