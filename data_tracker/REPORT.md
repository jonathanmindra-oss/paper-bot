# Coin tracker

Updated 2026-12-03 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3770 (each once, at first sight)
- Scam filter: 2649 pass, 1121 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 580 | 571 | -5% | -25% | 512 | -40% | -56% | 360 | -48% | -69% | 33% of 575 | +90% |
| jup_trend | 1755 | 1747 | -8% | -0% | 1711 | -11% | -2% | 1470 | -13% | -3% | 9% of 1747 | +53290% |
| soltracker | 1549 | 1528 | -10% | -50% | 1448 | -17% | -59% | 1095 | -33% | -62% | 12% of 1528 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3770 | 3732 | -9% | -6% | 3561 | -16% | -24% | 2838 | -24% | -33% | 13% of 3736 | +25668% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1121 | 1110 | -0% | -1% | 1060 | -23% | -7% | 869 | -22% | -10% | 15% of 1110 | +86043% |
| pass | 2649 | 2622 | -13% | -10% | 2501 | -13% | -33% | 1969 | -24% | -41% | 12% of 2626 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1962 | 1937 | -12% | -50% | 1820 | -22% | -61% | 1359 | -37% | -64% | 15% of 1938 | +124% |
| yes | 1808 | 1795 | -6% | -0% | 1741 | -10% | -2% | 1479 | -12% | -2% | 11% of 1798 | +52372% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2015 | 1985 | -10% | -46% | 1850 | -20% | -58% | 1368 | -35% | -62% | 17% of 1989 | +122% |
| yes | 1755 | 1747 | -8% | -0% | 1711 | -11% | -2% | 1470 | -13% | -3% | 9% of 1747 | +53290% |
