# Coin tracker

Updated 2026-12-03 05:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3419 (each once, at first sight)
- Scam filter: 2407 pass, 1012 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 485 | 473 | -2% | -28% | 430 | -44% | -57% | 310 | -46% | -68% | 32% of 477 | +90% |
| jup_trend | 1646 | 1616 | -8% | -0% | 1579 | -11% | -2% | 1398 | -12% | -2% | 9% of 1616 | +57740% |
| soltracker | 1395 | 1376 | -8% | -49% | 1280 | -15% | -60% | 922 | -38% | -62% | 12% of 1376 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3419 | 3360 | -8% | -6% | 3190 | -15% | -22% | 2557 | -24% | -24% | 13% of 3364 | +28643% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1012 | 997 | +2% | -1% | 951 | -21% | -5% | 781 | -18% | -6% | 15% of 997 | +95895% |
| pass | 2407 | 2363 | -12% | -10% | 2239 | -13% | -31% | 1776 | -26% | -35% | 12% of 2367 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1751 | 1726 | -10% | -50% | 1596 | -21% | -61% | 1151 | -41% | -64% | 15% of 1727 | +124% |
| yes | 1668 | 1634 | -6% | -0% | 1594 | -10% | -2% | 1406 | -10% | -2% | 11% of 1637 | +57197% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1773 | 1744 | -8% | -46% | 1611 | -20% | -59% | 1159 | -38% | -62% | 17% of 1748 | +123% |
| yes | 1646 | 1616 | -8% | -0% | 1579 | -11% | -2% | 1398 | -12% | -2% | 9% of 1616 | +57740% |
