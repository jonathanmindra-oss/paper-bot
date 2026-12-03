# Coin tracker

Updated 2026-12-03 22:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4070 (each once, at first sight)
- Scam filter: 2890 pass, 1180 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 628 | 617 | -5% | -19% | 584 | -38% | -54% | 415 | -50% | -70% | 34% of 621 | +85% |
| jup_trend | 1834 | 1822 | -9% | -0% | 1758 | -11% | -2% | 1561 | -15% | -3% | 9% of 1822 | +51866% |
| soltracker | 1724 | 1690 | -11% | -51% | 1572 | -19% | -60% | 1245 | -34% | -63% | 12% of 1691 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4070 | 4014 | -9% | -7% | 3800 | -17% | -27% | 3126 | -26% | -39% | 14% of 4019 | +24057% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1180 | 1170 | -2% | -1% | 1124 | -25% | -8% | 938 | -24% | -13% | 16% of 1170 | +81148% |
| pass | 2890 | 2844 | -13% | -11% | 2676 | -14% | -34% | 2188 | -26% | -46% | 13% of 2849 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2171 | 2129 | -12% | -50% | 1986 | -24% | -60% | 1551 | -38% | -65% | 15% of 2131 | +118% |
| yes | 1899 | 1885 | -6% | -0% | 1814 | -10% | -2% | 1575 | -14% | -3% | 12% of 1888 | +50267% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2222 | 2178 | -10% | -46% | 2042 | -22% | -58% | 1565 | -37% | -63% | 18% of 2183 | +116% |
| yes | 1834 | 1822 | -9% | -0% | 1758 | -11% | -2% | 1561 | -15% | -3% | 9% of 1822 | +51866% |
