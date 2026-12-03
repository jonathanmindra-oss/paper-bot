# Coin tracker

Updated 2026-12-03 06:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3441 (each once, at first sight)
- Scam filter: 2424 pass, 1017 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 488 | 478 | -2% | -28% | 434 | -44% | -59% | 310 | -46% | -68% | 32% of 482 | +90% |
| jup_trend | 1665 | 1621 | -8% | -0% | 1584 | -11% | -2% | 1403 | -12% | -2% | 9% of 1621 | +57558% |
| soltracker | 1395 | 1376 | -8% | -49% | 1280 | -15% | -60% | 928 | -38% | -62% | 12% of 1376 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3441 | 3370 | -8% | -6% | 3199 | -15% | -22% | 2567 | -24% | -24% | 13% of 3374 | +28562% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1017 | 1000 | +2% | -1% | 954 | -21% | -5% | 783 | -18% | -6% | 15% of 1000 | +95593% |
| pass | 2424 | 2370 | -12% | -10% | 2245 | -13% | -31% | 1784 | -27% | -35% | 12% of 2374 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1753 | 1730 | -10% | -50% | 1601 | -21% | -61% | 1157 | -41% | -64% | 15% of 1731 | +124% |
| yes | 1688 | 1640 | -6% | -0% | 1598 | -10% | -2% | 1410 | -10% | -2% | 11% of 1643 | +57054% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1776 | 1749 | -8% | -46% | 1615 | -20% | -59% | 1164 | -39% | -62% | 17% of 1753 | +123% |
| yes | 1665 | 1621 | -8% | -0% | 1584 | -11% | -2% | 1403 | -12% | -2% | 9% of 1621 | +57558% |
