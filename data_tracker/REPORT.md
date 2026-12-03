# Coin tracker

Updated 2026-12-03 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3394 (each once, at first sight)
- Scam filter: 2386 pass, 1008 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 484 | 471 | -2% | -28% | 428 | -44% | -57% | 309 | -46% | -68% | 32% of 475 | +91% |
| jup_trend | 1633 | 1616 | -8% | -0% | 1575 | -11% | -2% | 1397 | -12% | -2% | 9% of 1616 | +57887% |
| soltracker | 1383 | 1366 | -8% | -49% | 1270 | -15% | -60% | 922 | -38% | -62% | 12% of 1366 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3394 | 3348 | -8% | -6% | 3175 | -15% | -21% | 2555 | -24% | -24% | 13% of 3352 | +28778% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1008 | 991 | +2% | -1% | 949 | -21% | -5% | 781 | -18% | -6% | 15% of 991 | +96097% |
| pass | 2386 | 2357 | -12% | -10% | 2226 | -13% | -31% | 1774 | -26% | -35% | 12% of 2361 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1738 | 1715 | -10% | -50% | 1585 | -21% | -61% | 1150 | -41% | -64% | 15% of 1716 | +125% |
| yes | 1656 | 1633 | -6% | -0% | 1590 | -10% | -2% | 1405 | -10% | -2% | 11% of 1636 | +57341% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1761 | 1732 | -7% | -46% | 1600 | -19% | -58% | 1158 | -38% | -62% | 17% of 1736 | +124% |
| yes | 1633 | 1616 | -8% | -0% | 1575 | -11% | -2% | 1397 | -12% | -2% | 9% of 1616 | +57887% |
