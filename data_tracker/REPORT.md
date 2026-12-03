# Coin tracker

Updated 2026-12-03 04:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3350 (each once, at first sight)
- Scam filter: 2359 pass, 991 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 473 | 459 | -3% | -28% | 412 | -44% | -57% | 299 | -46% | -68% | 32% of 463 | +88% |
| jup_trend | 1616 | 1607 | -8% | -0% | 1557 | -11% | -2% | 1385 | -12% | -2% | 9% of 1607 | +58556% |
| soltracker | 1366 | 1343 | -10% | -50% | 1236 | -14% | -59% | 915 | -38% | -62% | 12% of 1343 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3350 | 3304 | -9% | -6% | 3110 | -15% | -20% | 2527 | -24% | -24% | 13% of 3308 | +29376% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 991 | 979 | +0% | -1% | 933 | -21% | -5% | 770 | -18% | -6% | 15% of 979 | +97743% |
| pass | 2359 | 2325 | -13% | -10% | 2177 | -12% | -30% | 1757 | -26% | -35% | 12% of 2329 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1715 | 1684 | -11% | -50% | 1540 | -20% | -60% | 1140 | -41% | -64% | 15% of 1685 | +123% |
| yes | 1635 | 1620 | -6% | -0% | 1570 | -10% | -2% | 1387 | -10% | -2% | 11% of 1623 | +58071% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1734 | 1697 | -9% | -46% | 1553 | -19% | -58% | 1142 | -38% | -62% | 17% of 1701 | +122% |
| yes | 1616 | 1607 | -8% | -0% | 1557 | -11% | -2% | 1385 | -12% | -2% | 9% of 1607 | +58556% |
