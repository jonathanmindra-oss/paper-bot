# Coin tracker

Updated 2026-12-03 11:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3610 (each once, at first sight)
- Scam filter: 2540 pass, 1070 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 529 | 519 | -4% | -28% | 477 | -44% | -60% | 323 | -46% | -67% | 32% of 523 | +88% |
| jup_trend | 1726 | 1721 | -8% | -0% | 1621 | -11% | -2% | 1435 | -12% | -2% | 9% of 1721 | +56246% |
| soltracker | 1466 | 1452 | -10% | -50% | 1376 | -15% | -59% | 1002 | -31% | -62% | 12% of 1452 | +138% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3610 | 3581 | -9% | -6% | 3369 | -16% | -25% | 2684 | -22% | -27% | 13% of 3585 | +27128% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1070 | 1066 | -0% | -1% | 1000 | -23% | -6% | 818 | -20% | -8% | 15% of 1066 | +91202% |
| pass | 2540 | 2515 | -12% | -10% | 2369 | -13% | -34% | 1866 | -23% | -37% | 12% of 2519 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1848 | 1828 | -11% | -50% | 1730 | -21% | -61% | 1242 | -35% | -64% | 15% of 1829 | +127% |
| yes | 1762 | 1753 | -6% | -0% | 1639 | -10% | -2% | 1442 | -10% | -2% | 11% of 1756 | +55628% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1884 | 1860 | -9% | -46% | 1748 | -20% | -58% | 1249 | -33% | -62% | 17% of 1864 | +126% |
| yes | 1726 | 1721 | -8% | -0% | 1621 | -11% | -2% | 1435 | -12% | -2% | 9% of 1721 | +56246% |
