# Coin tracker

Updated 2026-12-03 03:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3327 (each once, at first sight)
- Scam filter: 2343 pass, 984 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 465 | 454 | -3% | -28% | 402 | -45% | -61% | 292 | -46% | -68% | 32% of 458 | +89% |
| jup_trend | 1611 | 1600 | -8% | -0% | 1540 | -11% | -2% | 1368 | -12% | -2% | 9% of 1600 | +59202% |
| soltracker | 1356 | 1333 | -11% | -50% | 1224 | -13% | -59% | 900 | -37% | -62% | 12% of 1333 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3327 | 3285 | -9% | -5% | 3073 | -14% | -20% | 2488 | -23% | -24% | 13% of 3289 | +29730% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 984 | 978 | +0% | -1% | 925 | -21% | -5% | 758 | -17% | -6% | 15% of 978 | +98588% |
| pass | 2343 | 2307 | -13% | -10% | 2148 | -12% | -30% | 1730 | -26% | -35% | 12% of 2311 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1699 | 1670 | -12% | -50% | 1522 | -20% | -61% | 1120 | -41% | -64% | 14% of 1671 | +124% |
| yes | 1628 | 1615 | -6% | -0% | 1551 | -9% | -2% | 1368 | -9% | -2% | 11% of 1618 | +58782% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1716 | 1685 | -10% | -46% | 1533 | -18% | -58% | 1120 | -38% | -61% | 16% of 1689 | +123% |
| yes | 1611 | 1600 | -8% | -0% | 1540 | -11% | -2% | 1368 | -12% | -2% | 9% of 1600 | +59202% |
