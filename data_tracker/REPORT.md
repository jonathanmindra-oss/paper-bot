# Coin tracker

Updated 2026-12-03 07:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3490 (each once, at first sight)
- Scam filter: 2455 pass, 1035 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 497 | 484 | -3% | -28% | 441 | -44% | -60% | 311 | -46% | -68% | 33% of 488 | +89% |
| jup_trend | 1691 | 1665 | -8% | -0% | 1592 | -11% | -2% | 1411 | -12% | -2% | 8% of 1665 | +57269% |
| soltracker | 1412 | 1395 | -9% | -50% | 1308 | -16% | -60% | 941 | -38% | -62% | 12% of 1395 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3490 | 3437 | -8% | -6% | 3239 | -16% | -23% | 2589 | -24% | -24% | 13% of 3441 | +28210% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1035 | 1017 | +1% | -1% | 965 | -22% | -6% | 789 | -18% | -6% | 15% of 1017 | +94504% |
| pass | 2455 | 2420 | -12% | -10% | 2274 | -13% | -33% | 1800 | -26% | -36% | 12% of 2424 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1774 | 1752 | -10% | -50% | 1635 | -22% | -61% | 1170 | -41% | -64% | 15% of 1753 | +123% |
| yes | 1716 | 1685 | -6% | -0% | 1604 | -10% | -2% | 1419 | -10% | -2% | 11% of 1688 | +56840% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1799 | 1772 | -8% | -46% | 1647 | -20% | -59% | 1178 | -38% | -62% | 17% of 1776 | +122% |
| yes | 1691 | 1665 | -8% | -0% | 1592 | -11% | -2% | 1411 | -12% | -2% | 8% of 1665 | +57269% |
