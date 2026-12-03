# Coin tracker

Updated 2026-12-03 10:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3600 (each once, at first sight)
- Scam filter: 2531 pass, 1069 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 526 | 512 | -4% | -28% | 470 | -45% | -61% | 321 | -46% | -67% | 32% of 516 | +89% |
| jup_trend | 1726 | 1711 | -8% | -0% | 1616 | -11% | -2% | 1431 | -12% | -2% | 9% of 1711 | +56420% |
| soltracker | 1459 | 1448 | -10% | -50% | 1366 | -15% | -59% | 988 | -30% | -62% | 12% of 1448 | +139% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3600 | 3561 | -9% | -6% | 3347 | -16% | -25% | 2664 | -21% | -26% | 13% of 3565 | +27306% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1069 | 1060 | -0% | -1% | 991 | -22% | -6% | 806 | -19% | -7% | 15% of 1060 | +92030% |
| pass | 2531 | 2501 | -12% | -10% | 2356 | -13% | -34% | 1858 | -23% | -37% | 12% of 2505 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1839 | 1820 | -11% | -50% | 1714 | -21% | -61% | 1227 | -35% | -64% | 15% of 1821 | +127% |
| yes | 1761 | 1741 | -6% | -0% | 1633 | -10% | -2% | 1437 | -10% | -2% | 11% of 1744 | +55833% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1874 | 1850 | -9% | -46% | 1731 | -20% | -58% | 1233 | -32% | -62% | 17% of 1854 | +126% |
| yes | 1726 | 1711 | -8% | -0% | 1616 | -11% | -2% | 1431 | -12% | -2% | 9% of 1711 | +56420% |
