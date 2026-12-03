# Coin tracker

Updated 2026-12-03 10:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3609 (each once, at first sight)
- Scam filter: 2539 pass, 1070 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 528 | 517 | -4% | -28% | 473 | -44% | -61% | 323 | -46% | -67% | 32% of 521 | +89% |
| jup_trend | 1726 | 1713 | -8% | -0% | 1616 | -11% | -2% | 1434 | -12% | -2% | 9% of 1713 | +56420% |
| soltracker | 1466 | 1452 | -10% | -50% | 1376 | -15% | -59% | 1002 | -31% | -62% | 12% of 1452 | +138% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3609 | 3571 | -9% | -6% | 3360 | -16% | -25% | 2683 | -22% | -27% | 13% of 3575 | +27201% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1070 | 1064 | -0% | -1% | 997 | -23% | -6% | 818 | -20% | -8% | 15% of 1064 | +91476% |
| pass | 2539 | 2507 | -12% | -10% | 2363 | -13% | -34% | 1865 | -23% | -37% | 12% of 2511 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1847 | 1827 | -11% | -50% | 1726 | -21% | -61% | 1242 | -35% | -64% | 15% of 1828 | +127% |
| yes | 1762 | 1744 | -6% | -0% | 1634 | -10% | -2% | 1441 | -10% | -2% | 11% of 1747 | +55799% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1883 | 1858 | -9% | -46% | 1744 | -20% | -58% | 1249 | -33% | -62% | 17% of 1862 | +126% |
| yes | 1726 | 1713 | -8% | -0% | 1616 | -11% | -2% | 1434 | -12% | -2% | 9% of 1713 | +56420% |
