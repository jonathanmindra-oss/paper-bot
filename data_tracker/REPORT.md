# Coin tracker

Updated 2026-12-03 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3312 (each once, at first sight)
- Scam filter: 2331 pass, 981 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 464 | 452 | -3% | -28% | 402 | -45% | -61% | 292 | -46% | -68% | 32% of 456 | +89% |
| jup_trend | 1610 | 1599 | -8% | -0% | 1539 | -11% | -2% | 1364 | -12% | -2% | 9% of 1599 | +59240% |
| soltracker | 1343 | 1328 | -11% | -50% | 1224 | -13% | -59% | 900 | -37% | -62% | 12% of 1328 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3312 | 3277 | -9% | -5% | 3072 | -14% | -20% | 2484 | -23% | -24% | 13% of 3281 | +29739% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 981 | 976 | +1% | -1% | 925 | -21% | -5% | 758 | -17% | -6% | 15% of 976 | +98588% |
| pass | 2331 | 2301 | -13% | -10% | 2147 | -12% | -30% | 1726 | -26% | -35% | 12% of 2305 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1685 | 1665 | -12% | -50% | 1522 | -20% | -61% | 1120 | -41% | -64% | 14% of 1666 | +124% |
| yes | 1627 | 1612 | -6% | -0% | 1550 | -9% | -2% | 1364 | -9% | -2% | 11% of 1615 | +58819% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1702 | 1678 | -10% | -46% | 1533 | -18% | -58% | 1120 | -38% | -61% | 16% of 1682 | +123% |
| yes | 1610 | 1599 | -8% | -0% | 1539 | -11% | -2% | 1364 | -12% | -2% | 9% of 1599 | +59240% |
