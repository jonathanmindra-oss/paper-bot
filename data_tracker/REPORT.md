# Coin tracker

Updated 2026-12-03 15:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3773 (each once, at first sight)
- Scam filter: 2651 pass, 1122 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 581 | 571 | -5% | -25% | 517 | -40% | -57% | 360 | -48% | -69% | 33% of 575 | +90% |
| jup_trend | 1757 | 1749 | -8% | -0% | 1713 | -11% | -2% | 1473 | -13% | -3% | 9% of 1749 | +53227% |
| soltracker | 1549 | 1538 | -11% | -51% | 1452 | -17% | -59% | 1095 | -33% | -62% | 12% of 1538 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3773 | 3744 | -9% | -6% | 3571 | -16% | -24% | 2841 | -24% | -33% | 13% of 3748 | +25597% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1122 | 1116 | -1% | -1% | 1064 | -23% | -7% | 869 | -22% | -10% | 16% of 1116 | +85720% |
| pass | 2651 | 2628 | -12% | -10% | 2507 | -13% | -33% | 1972 | -25% | -42% | 12% of 2632 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1962 | 1947 | -12% | -51% | 1827 | -22% | -61% | 1360 | -37% | -64% | 15% of 1948 | +124% |
| yes | 1811 | 1797 | -6% | -0% | 1744 | -10% | -2% | 1481 | -12% | -2% | 11% of 1800 | +52282% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2016 | 1995 | -10% | -46% | 1858 | -21% | -58% | 1368 | -35% | -62% | 17% of 1999 | +122% |
| yes | 1757 | 1749 | -8% | -0% | 1713 | -11% | -2% | 1473 | -13% | -3% | 9% of 1749 | +53227% |
