# Coin tracker

Updated 2026-12-03 06:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3481 (each once, at first sight)
- Scam filter: 2452 pass, 1029 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 493 | 481 | -3% | -28% | 440 | -44% | -59% | 310 | -46% | -68% | 32% of 485 | +89% |
| jup_trend | 1686 | 1647 | -8% | -0% | 1591 | -11% | -2% | 1408 | -12% | -2% | 9% of 1647 | +57305% |
| soltracker | 1412 | 1395 | -9% | -50% | 1308 | -16% | -60% | 936 | -38% | -62% | 12% of 1395 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3481 | 3416 | -8% | -6% | 3238 | -16% | -23% | 2580 | -24% | -24% | 13% of 3420 | +28219% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1029 | 1012 | +1% | -1% | 965 | -22% | -6% | 788 | -18% | -6% | 15% of 1012 | +94504% |
| pass | 2452 | 2404 | -12% | -10% | 2273 | -13% | -33% | 1792 | -27% | -35% | 12% of 2408 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1772 | 1750 | -10% | -50% | 1635 | -22% | -61% | 1165 | -41% | -64% | 15% of 1751 | +123% |
| yes | 1709 | 1666 | -6% | -0% | 1603 | -10% | -2% | 1415 | -10% | -2% | 11% of 1669 | +56876% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1795 | 1769 | -8% | -46% | 1647 | -20% | -59% | 1172 | -39% | -62% | 17% of 1773 | +122% |
| yes | 1686 | 1647 | -8% | -0% | 1591 | -11% | -2% | 1408 | -12% | -2% | 9% of 1647 | +57305% |
