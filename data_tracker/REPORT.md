# Coin tracker

Updated 2026-12-03 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3831 (each once, at first sight)
- Scam filter: 2702 pass, 1129 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 590 | 579 | -5% | -24% | 525 | -40% | -57% | 372 | -49% | -70% | 33% of 583 | +90% |
| jup_trend | 1767 | 1758 | -8% | -0% | 1726 | -11% | -2% | 1489 | -14% | -3% | 9% of 1758 | +52827% |
| soltracker | 1588 | 1560 | -11% | -51% | 1466 | -17% | -59% | 1133 | -33% | -62% | 12% of 1560 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3831 | 3783 | -9% | -6% | 3606 | -16% | -24% | 2905 | -24% | -34% | 13% of 3787 | +25349% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1129 | 1124 | -1% | -1% | 1070 | -23% | -7% | 884 | -22% | -11% | 16% of 1124 | +85239% |
| pass | 2702 | 2659 | -13% | -10% | 2536 | -13% | -34% | 2021 | -25% | -43% | 12% of 2663 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2006 | 1972 | -12% | -51% | 1847 | -22% | -60% | 1406 | -37% | -64% | 15% of 1973 | +123% |
| yes | 1825 | 1811 | -6% | -0% | 1759 | -10% | -2% | 1499 | -12% | -2% | 11% of 1814 | +51836% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2064 | 2025 | -10% | -46% | 1880 | -21% | -58% | 1416 | -36% | -63% | 17% of 2029 | +122% |
| yes | 1767 | 1758 | -8% | -0% | 1726 | -11% | -2% | 1489 | -14% | -3% | 9% of 1758 | +52827% |
