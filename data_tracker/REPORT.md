# Coin tracker

Updated 2026-12-03 03:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3331 (each once, at first sight)
- Scam filter: 2346 pass, 985 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 466 | 456 | -3% | -28% | 406 | -45% | -60% | 294 | -45% | -68% | 32% of 460 | +89% |
| jup_trend | 1614 | 1602 | -8% | -0% | 1547 | -11% | -2% | 1376 | -12% | -2% | 9% of 1602 | +58934% |
| soltracker | 1356 | 1333 | -11% | -50% | 1224 | -13% | -59% | 908 | -38% | -62% | 12% of 1333 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3331 | 3288 | -9% | -5% | 3083 | -15% | -20% | 2506 | -24% | -24% | 13% of 3292 | +29633% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 985 | 978 | +0% | -1% | 927 | -21% | -5% | 764 | -18% | -6% | 15% of 978 | +98375% |
| pass | 2346 | 2310 | -13% | -10% | 2156 | -12% | -30% | 1742 | -26% | -35% | 12% of 2314 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1700 | 1671 | -12% | -50% | 1525 | -20% | -61% | 1129 | -41% | -64% | 15% of 1672 | +124% |
| yes | 1631 | 1617 | -6% | -0% | 1558 | -9% | -2% | 1377 | -10% | -2% | 11% of 1620 | +58518% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1717 | 1686 | -10% | -46% | 1536 | -18% | -58% | 1130 | -38% | -61% | 17% of 1690 | +123% |
| yes | 1614 | 1602 | -8% | -0% | 1547 | -11% | -2% | 1376 | -12% | -2% | 9% of 1602 | +58934% |
