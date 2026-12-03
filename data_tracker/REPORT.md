# Coin tracker

Updated 2026-12-03 17:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3855 (each once, at first sight)
- Scam filter: 2726 pass, 1129 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 594 | 585 | -5% | -23% | 530 | -40% | -56% | 380 | -49% | -70% | 33% of 589 | +90% |
| jup_trend | 1774 | 1759 | -8% | -0% | 1729 | -11% | -2% | 1490 | -14% | -3% | 9% of 1759 | +52735% |
| soltracker | 1601 | 1572 | -11% | -51% | 1473 | -17% | -59% | 1140 | -34% | -62% | 12% of 1572 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3855 | 3802 | -9% | -6% | 3621 | -16% | -25% | 2921 | -24% | -35% | 13% of 3806 | +25244% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1129 | 1124 | -1% | -1% | 1077 | -23% | -7% | 888 | -22% | -11% | 16% of 1124 | +84686% |
| pass | 2726 | 2678 | -13% | -10% | 2544 | -13% | -34% | 2033 | -25% | -43% | 12% of 2682 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2022 | 1987 | -12% | -50% | 1858 | -22% | -60% | 1418 | -37% | -64% | 15% of 1988 | +123% |
| yes | 1833 | 1815 | -6% | -0% | 1763 | -10% | -2% | 1503 | -12% | -2% | 11% of 1818 | +51719% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 0 | - | - | 0 | - | - | 0 | - | - | - | - |
| no | 2067 | 2043 | -10% | -46% | 1892 | -21% | -58% | 1431 | -36% | -63% | 17% of 2047 | +121% |
| yes | 1774 | 1759 | -8% | -0% | 1729 | -11% | -2% | 1490 | -14% | -3% | 9% of 1759 | +52735% |
