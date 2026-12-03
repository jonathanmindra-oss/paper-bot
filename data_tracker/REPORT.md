# Coin tracker

Updated 2026-12-03 08:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3544 (each once, at first sight)
- Scam filter: 2490 pass, 1054 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 506 | 496 | -4% | -28% | 456 | -44% | -59% | 316 | -46% | -68% | 32% of 500 | +88% |
| jup_trend | 1708 | 1697 | -8% | -0% | 1602 | -12% | -2% | 1419 | -12% | -2% | 8% of 1697 | +56912% |
| soltracker | 1440 | 1423 | -9% | -50% | 1333 | -16% | -60% | 963 | -30% | -62% | 12% of 1423 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3544 | 3506 | -9% | -6% | 3288 | -16% | -24% | 2623 | -21% | -25% | 13% of 3510 | +27791% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1054 | 1041 | +0% | -1% | 978 | -22% | -6% | 798 | -19% | -7% | 15% of 1041 | +93250% |
| pass | 2490 | 2465 | -12% | -10% | 2310 | -14% | -33% | 1825 | -22% | -36% | 12% of 2469 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1806 | 1784 | -11% | -50% | 1671 | -22% | -61% | 1195 | -34% | -64% | 15% of 1785 | +123% |
| yes | 1738 | 1722 | -6% | -0% | 1617 | -10% | -2% | 1428 | -10% | -2% | 11% of 1725 | +56384% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1836 | 1809 | -9% | -46% | 1686 | -21% | -58% | 1204 | -32% | -62% | 17% of 1813 | +121% |
| yes | 1708 | 1697 | -8% | -0% | 1602 | -12% | -2% | 1419 | -12% | -2% | 8% of 1697 | +56912% |
