# Coin tracker

Updated 2026-12-03 02:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3292 (each once, at first sight)
- Scam filter: 2314 pass, 978 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 460 | 445 | -2% | -29% | 392 | -45% | -62% | 288 | -45% | -68% | 32% of 449 | +91% |
| jup_trend | 1602 | 1597 | -8% | -0% | 1527 | -11% | -2% | 1357 | -12% | -2% | 9% of 1597 | +59704% |
| soltracker | 1333 | 1319 | -12% | -50% | 1205 | -12% | -59% | 892 | -38% | -62% | 12% of 1319 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3292 | 3259 | -9% | -5% | 3032 | -15% | -19% | 2465 | -23% | -24% | 13% of 3263 | +30130% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 978 | 972 | -1% | -1% | 913 | -21% | -4% | 753 | -17% | -5% | 15% of 972 | +99883% |
| pass | 2314 | 2287 | -13% | -10% | 2119 | -12% | -29% | 1712 | -26% | -35% | 12% of 2291 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1672 | 1651 | -13% | -50% | 1498 | -19% | -60% | 1109 | -41% | -64% | 14% of 1652 | +125% |
| yes | 1620 | 1608 | -6% | -0% | 1534 | -10% | -2% | 1356 | -9% | -1% | 11% of 1611 | +59432% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1690 | 1662 | -11% | -46% | 1505 | -18% | -58% | 1108 | -38% | -62% | 16% of 1666 | +124% |
| yes | 1602 | 1597 | -8% | -0% | 1527 | -11% | -2% | 1357 | -12% | -2% | 9% of 1597 | +59704% |
