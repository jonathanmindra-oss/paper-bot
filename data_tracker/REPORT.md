# Coin tracker

Updated 2026-12-03 09:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3567 (each once, at first sight)
- Scam filter: 2506 pass, 1061 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 517 | 500 | -4% | -28% | 461 | -45% | -60% | 318 | -46% | -68% | 32% of 504 | +87% |
| jup_trend | 1712 | 1706 | -8% | -0% | 1611 | -12% | -2% | 1427 | -12% | -2% | 8% of 1706 | +56594% |
| soltracker | 1448 | 1430 | -10% | -50% | 1356 | -15% | -60% | 972 | -30% | -62% | 12% of 1430 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3567 | 3526 | -9% | -6% | 3323 | -16% | -24% | 2642 | -21% | -26% | 13% of 3530 | +27500% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1061 | 1049 | -0% | -1% | 984 | -23% | -6% | 803 | -19% | -7% | 15% of 1049 | +92681% |
| pass | 2506 | 2477 | -12% | -10% | 2339 | -13% | -34% | 1839 | -23% | -37% | 12% of 2481 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1822 | 1794 | -11% | -50% | 1698 | -21% | -61% | 1207 | -35% | -64% | 15% of 1795 | +124% |
| yes | 1745 | 1732 | -6% | -0% | 1625 | -10% | -2% | 1435 | -10% | -2% | 10% of 1735 | +56106% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1855 | 1820 | -9% | -46% | 1712 | -20% | -58% | 1215 | -32% | -62% | 17% of 1824 | +123% |
| yes | 1712 | 1706 | -8% | -0% | 1611 | -12% | -2% | 1427 | -12% | -2% | 8% of 1706 | +56594% |
