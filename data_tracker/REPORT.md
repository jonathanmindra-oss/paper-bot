# Coin tracker

Updated 2026-12-03 05:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3420 (each once, at first sight)
- Scam filter: 2408 pass, 1012 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 485 | 475 | -2% | -28% | 432 | -44% | -57% | 310 | -46% | -68% | 33% of 479 | +90% |
| jup_trend | 1647 | 1617 | -8% | -0% | 1581 | -11% | -2% | 1401 | -12% | -2% | 9% of 1617 | +57667% |
| soltracker | 1395 | 1376 | -8% | -49% | 1280 | -15% | -60% | 928 | -38% | -62% | 12% of 1376 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3420 | 3363 | -8% | -6% | 3194 | -15% | -22% | 2565 | -24% | -24% | 13% of 3367 | +28607% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1012 | 997 | +2% | -1% | 953 | -22% | -5% | 781 | -18% | -6% | 15% of 997 | +95693% |
| pass | 2408 | 2366 | -12% | -10% | 2241 | -13% | -31% | 1784 | -27% | -35% | 12% of 2370 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1751 | 1728 | -10% | -50% | 1598 | -21% | -61% | 1157 | -41% | -64% | 15% of 1729 | +124% |
| yes | 1669 | 1635 | -6% | -0% | 1596 | -10% | -2% | 1408 | -10% | -2% | 11% of 1638 | +57125% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1773 | 1746 | -8% | -46% | 1613 | -20% | -59% | 1164 | -39% | -62% | 17% of 1750 | +123% |
| yes | 1647 | 1617 | -8% | -0% | 1581 | -11% | -2% | 1401 | -12% | -2% | 9% of 1617 | +57667% |
