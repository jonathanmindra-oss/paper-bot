# Coin tracker

Updated 2026-12-03 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3309 (each once, at first sight)
- Scam filter: 2330 pass, 979 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 463 | 450 | -2% | -28% | 400 | -45% | -61% | 292 | -46% | -68% | 32% of 454 | +89% |
| jup_trend | 1608 | 1599 | -8% | -0% | 1539 | -11% | -2% | 1363 | -12% | -2% | 9% of 1599 | +59240% |
| soltracker | 1343 | 1328 | -11% | -50% | 1224 | -13% | -59% | 900 | -37% | -62% | 12% of 1328 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3309 | 3275 | -9% | -5% | 3070 | -14% | -20% | 2483 | -23% | -24% | 13% of 3279 | +29759% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 979 | 976 | +1% | -1% | 925 | -21% | -5% | 758 | -17% | -6% | 15% of 976 | +98588% |
| pass | 2330 | 2299 | -13% | -10% | 2145 | -12% | -30% | 1725 | -26% | -35% | 12% of 2303 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1685 | 1664 | -12% | -50% | 1520 | -20% | -61% | 1120 | -41% | -64% | 14% of 1665 | +124% |
| yes | 1624 | 1611 | -6% | -0% | 1550 | -9% | -2% | 1363 | -9% | -2% | 11% of 1614 | +58819% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1701 | 1676 | -10% | -46% | 1531 | -18% | -58% | 1120 | -38% | -61% | 16% of 1680 | +123% |
| yes | 1608 | 1599 | -8% | -0% | 1539 | -11% | -2% | 1363 | -12% | -2% | 9% of 1599 | +59240% |
