# Coin tracker

Updated 2026-12-03 09:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3558 (each once, at first sight)
- Scam filter: 2500 pass, 1058 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 510 | 499 | -4% | -28% | 459 | -45% | -60% | 318 | -46% | -68% | 32% of 503 | +87% |
| jup_trend | 1710 | 1704 | -8% | -0% | 1607 | -12% | -2% | 1423 | -12% | -2% | 9% of 1704 | +56735% |
| soltracker | 1448 | 1430 | -10% | -50% | 1343 | -14% | -60% | 972 | -30% | -62% | 12% of 1430 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3558 | 3523 | -9% | -6% | 3304 | -16% | -24% | 2638 | -21% | -26% | 13% of 3527 | +27658% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1058 | 1049 | -0% | -1% | 979 | -22% | -6% | 802 | -19% | -7% | 15% of 1049 | +93155% |
| pass | 2500 | 2474 | -12% | -10% | 2325 | -13% | -34% | 1836 | -22% | -37% | 12% of 2478 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1816 | 1793 | -11% | -50% | 1684 | -21% | -61% | 1206 | -35% | -64% | 15% of 1794 | +125% |
| yes | 1742 | 1730 | -6% | -0% | 1620 | -10% | -2% | 1432 | -10% | -2% | 11% of 1733 | +56279% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1848 | 1819 | -9% | -46% | 1697 | -19% | -58% | 1215 | -32% | -62% | 17% of 1823 | +124% |
| yes | 1710 | 1704 | -8% | -0% | 1607 | -12% | -2% | 1423 | -12% | -2% | 9% of 1704 | +56735% |
