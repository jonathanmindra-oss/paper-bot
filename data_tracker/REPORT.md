# Coin tracker

Updated 2026-12-03 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3757 (each once, at first sight)
- Scam filter: 2640 pass, 1117 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 580 | 570 | -5% | -25% | 506 | -40% | -56% | 353 | -48% | -69% | 32% of 574 | +90% |
| jup_trend | 1753 | 1746 | -8% | -0% | 1710 | -11% | -2% | 1464 | -13% | -2% | 9% of 1746 | +53321% |
| soltracker | 1538 | 1528 | -10% | -50% | 1440 | -16% | -59% | 1079 | -32% | -62% | 12% of 1528 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3757 | 3730 | -9% | -6% | 3546 | -16% | -24% | 2811 | -23% | -31% | 13% of 3734 | +25777% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1117 | 1109 | -0% | -1% | 1056 | -23% | -7% | 857 | -21% | -10% | 15% of 1109 | +86369% |
| pass | 2640 | 2621 | -12% | -10% | 2490 | -13% | -33% | 1954 | -24% | -41% | 12% of 2625 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1951 | 1936 | -12% | -50% | 1807 | -22% | -61% | 1339 | -36% | -64% | 15% of 1937 | +124% |
| yes | 1806 | 1794 | -6% | -0% | 1739 | -10% | -2% | 1472 | -11% | -2% | 11% of 1797 | +52432% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2004 | 1984 | -10% | -46% | 1836 | -20% | -58% | 1347 | -34% | -62% | 17% of 1988 | +123% |
| yes | 1753 | 1746 | -8% | -0% | 1710 | -11% | -2% | 1464 | -13% | -2% | 9% of 1746 | +53321% |
