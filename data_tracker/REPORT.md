# Coin tracker

Updated 2026-12-03 05:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3385 (each once, at first sight)
- Scam filter: 2380 pass, 1005 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 484 | 469 | -2% | -28% | 425 | -44% | -58% | 307 | -46% | -68% | 32% of 473 | +87% |
| jup_trend | 1624 | 1616 | -8% | -0% | 1571 | -11% | -2% | 1397 | -12% | -2% | 9% of 1616 | +58034% |
| soltracker | 1383 | 1366 | -8% | -49% | 1270 | -15% | -60% | 922 | -38% | -62% | 12% of 1366 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3385 | 3346 | -8% | -6% | 3168 | -15% | -21% | 2553 | -24% | -24% | 13% of 3350 | +28841% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1005 | 991 | +2% | -1% | 948 | -21% | -5% | 781 | -18% | -6% | 15% of 991 | +96198% |
| pass | 2380 | 2355 | -12% | -10% | 2220 | -13% | -31% | 1772 | -26% | -35% | 12% of 2359 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1738 | 1714 | -10% | -50% | 1582 | -21% | -61% | 1149 | -41% | -64% | 15% of 1715 | +124% |
| yes | 1647 | 1632 | -6% | -0% | 1586 | -10% | -2% | 1404 | -10% | -2% | 11% of 1635 | +57485% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1761 | 1730 | -7% | -46% | 1597 | -19% | -58% | 1156 | -38% | -62% | 16% of 1734 | +123% |
| yes | 1624 | 1616 | -8% | -0% | 1571 | -11% | -2% | 1397 | -12% | -2% | 9% of 1616 | +58034% |
