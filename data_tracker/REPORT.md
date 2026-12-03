# Coin tracker

Updated 2026-12-03 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3847 (each once, at first sight)
- Scam filter: 2718 pass, 1129 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 591 | 581 | -5% | -24% | 527 | -40% | -56% | 375 | -50% | -71% | 32% of 585 | +90% |
| jup_trend | 1769 | 1758 | -8% | -0% | 1727 | -11% | -2% | 1490 | -14% | -3% | 9% of 1758 | +52796% |
| soltracker | 1601 | 1572 | -11% | -51% | 1473 | -17% | -59% | 1140 | -34% | -62% | 12% of 1572 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3847 | 3797 | -9% | -6% | 3616 | -16% | -24% | 2916 | -24% | -35% | 13% of 3801 | +25279% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1129 | 1124 | -1% | -1% | 1074 | -23% | -7% | 887 | -22% | -11% | 16% of 1124 | +84923% |
| pass | 2718 | 2673 | -13% | -10% | 2542 | -13% | -34% | 2029 | -25% | -43% | 12% of 2677 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2019 | 1984 | -12% | -50% | 1854 | -22% | -60% | 1415 | -37% | -64% | 15% of 1985 | +123% |
| yes | 1828 | 1813 | -6% | -0% | 1762 | -10% | -2% | 1501 | -12% | -2% | 11% of 1816 | +51748% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 0 | - | - | 0 | - | - | 0 | - | - | - | - |
| no | 2064 | 2039 | -10% | -46% | 1889 | -21% | -58% | 1426 | -36% | -63% | 17% of 2043 | +121% |
| yes | 1769 | 1758 | -8% | -0% | 1727 | -11% | -2% | 1490 | -14% | -3% | 9% of 1758 | +52796% |
