# Coin tracker

Updated 2026-12-03 07:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3510 (each once, at first sight)
- Scam filter: 2469 pass, 1041 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 500 | 487 | -3% | -28% | 444 | -44% | -59% | 311 | -46% | -68% | 33% of 491 | +89% |
| jup_trend | 1697 | 1680 | -8% | -0% | 1596 | -12% | -2% | 1413 | -12% | -2% | 9% of 1680 | +57126% |
| soltracker | 1423 | 1406 | -9% | -50% | 1319 | -16% | -59% | 951 | -29% | -62% | 12% of 1406 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3510 | 3464 | -8% | -6% | 3257 | -16% | -23% | 2601 | -21% | -25% | 13% of 3468 | +28055% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1041 | 1026 | +1% | -1% | 971 | -22% | -6% | 792 | -19% | -7% | 15% of 1026 | +93920% |
| pass | 2469 | 2438 | -12% | -10% | 2286 | -14% | -33% | 1809 | -22% | -36% | 12% of 2442 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1785 | 1764 | -11% | -50% | 1650 | -22% | -61% | 1181 | -34% | -64% | 15% of 1765 | +122% |
| yes | 1725 | 1700 | -6% | -0% | 1607 | -10% | -2% | 1420 | -10% | -2% | 11% of 1703 | +56734% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1813 | 1784 | -8% | -46% | 1661 | -21% | -58% | 1188 | -32% | -62% | 17% of 1788 | +121% |
| yes | 1697 | 1680 | -8% | -0% | 1596 | -12% | -2% | 1413 | -12% | -2% | 9% of 1680 | +57126% |
