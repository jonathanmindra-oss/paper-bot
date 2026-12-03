# Coin tracker

Updated 2026-12-03 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3547 (each once, at first sight)
- Scam filter: 2492 pass, 1055 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 508 | 497 | -4% | -28% | 457 | -44% | -60% | 316 | -46% | -68% | 32% of 501 | +88% |
| jup_trend | 1709 | 1701 | -8% | -0% | 1604 | -12% | -2% | 1420 | -12% | -2% | 9% of 1701 | +56841% |
| soltracker | 1440 | 1423 | -9% | -50% | 1333 | -16% | -60% | 963 | -30% | -62% | 12% of 1423 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3547 | 3511 | -9% | -6% | 3290 | -17% | -24% | 2624 | -21% | -26% | 13% of 3515 | +27774% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1055 | 1044 | +0% | -1% | 978 | -22% | -6% | 798 | -19% | -7% | 15% of 1044 | +93250% |
| pass | 2492 | 2467 | -12% | -10% | 2312 | -14% | -33% | 1826 | -22% | -36% | 12% of 2471 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1807 | 1785 | -11% | -50% | 1673 | -22% | -61% | 1196 | -34% | -64% | 15% of 1786 | +122% |
| yes | 1740 | 1726 | -6% | -0% | 1617 | -10% | -2% | 1428 | -10% | -2% | 11% of 1729 | +56384% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1838 | 1810 | -9% | -46% | 1686 | -21% | -58% | 1204 | -32% | -62% | 17% of 1814 | +121% |
| yes | 1709 | 1701 | -8% | -0% | 1604 | -12% | -2% | 1420 | -12% | -2% | 9% of 1701 | +56841% |
