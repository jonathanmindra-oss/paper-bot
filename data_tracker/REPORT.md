# Coin tracker

Updated 2026-12-03 15:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3768 (each once, at first sight)
- Scam filter: 2647 pass, 1121 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 580 | 570 | -5% | -25% | 506 | -40% | -56% | 355 | -48% | -69% | 32% of 574 | +90% |
| jup_trend | 1753 | 1746 | -8% | -0% | 1710 | -11% | -2% | 1467 | -13% | -2% | 9% of 1746 | +53321% |
| soltracker | 1549 | 1528 | -10% | -50% | 1448 | -17% | -59% | 1095 | -33% | -62% | 12% of 1528 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3768 | 3730 | -9% | -6% | 3554 | -16% | -24% | 2830 | -24% | -32% | 13% of 3734 | +25719% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1121 | 1109 | -0% | -1% | 1058 | -23% | -7% | 866 | -22% | -10% | 15% of 1109 | +86206% |
| pass | 2647 | 2621 | -12% | -10% | 2496 | -13% | -33% | 1964 | -24% | -41% | 12% of 2625 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1962 | 1936 | -12% | -50% | 1815 | -22% | -61% | 1355 | -37% | -64% | 15% of 1937 | +124% |
| yes | 1806 | 1794 | -6% | -0% | 1739 | -10% | -2% | 1475 | -11% | -2% | 11% of 1797 | +52432% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2015 | 1984 | -10% | -46% | 1844 | -20% | -58% | 1363 | -35% | -62% | 17% of 1988 | +123% |
| yes | 1753 | 1746 | -8% | -0% | 1710 | -11% | -2% | 1467 | -13% | -2% | 9% of 1746 | +53321% |
