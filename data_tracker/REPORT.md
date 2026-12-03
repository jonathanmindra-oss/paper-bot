# Coin tracker

Updated 2026-12-03 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3288 (each once, at first sight)
- Scam filter: 2310 pass, 978 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 457 | 441 | -2% | -29% | 392 | -45% | -62% | 286 | -45% | -68% | 32% of 445 | +91% |
| jup_trend | 1600 | 1594 | -8% | -0% | 1526 | -11% | -2% | 1355 | -12% | -2% | 9% of 1594 | +59743% |
| soltracker | 1333 | 1319 | -12% | -50% | 1205 | -12% | -59% | 882 | -38% | -62% | 12% of 1319 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3288 | 3252 | -9% | -5% | 3031 | -15% | -19% | 2452 | -23% | -23% | 12% of 3256 | +30140% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 978 | 969 | -1% | -1% | 913 | -21% | -4% | 749 | -17% | -5% | 15% of 969 | +99883% |
| pass | 2310 | 2283 | -13% | -10% | 2118 | -12% | -29% | 1703 | -26% | -35% | 12% of 2287 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1671 | 1647 | -13% | -50% | 1497 | -19% | -60% | 1098 | -41% | -64% | 14% of 1648 | +125% |
| yes | 1617 | 1605 | -6% | -0% | 1534 | -10% | -2% | 1354 | -9% | -1% | 11% of 1608 | +59432% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1688 | 1658 | -11% | -46% | 1505 | -18% | -58% | 1097 | -38% | -62% | 16% of 1662 | +124% |
| yes | 1600 | 1594 | -8% | -0% | 1526 | -11% | -2% | 1355 | -12% | -2% | 9% of 1594 | +59743% |
