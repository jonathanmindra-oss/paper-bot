# Coin tracker

Updated 2026-12-03 22:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4048 (each once, at first sight)
- Scam filter: 2873 pass, 1175 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 627 | 613 | -5% | -19% | 579 | -39% | -54% | 411 | -50% | -70% | 34% of 617 | +85% |
| jup_trend | 1827 | 1822 | -9% | -0% | 1758 | -11% | -2% | 1555 | -15% | -3% | 9% of 1822 | +51866% |
| soltracker | 1709 | 1690 | -11% | -51% | 1560 | -19% | -60% | 1236 | -34% | -63% | 12% of 1691 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4048 | 4010 | -9% | -7% | 3783 | -17% | -27% | 3108 | -26% | -39% | 13% of 4015 | +24165% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1175 | 1170 | -2% | -1% | 1124 | -25% | -8% | 932 | -24% | -13% | 16% of 1170 | +81148% |
| pass | 2873 | 2840 | -13% | -11% | 2659 | -14% | -34% | 2176 | -26% | -46% | 13% of 2845 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2152 | 2127 | -12% | -50% | 1972 | -24% | -60% | 1540 | -38% | -65% | 15% of 2129 | +118% |
| yes | 1896 | 1883 | -6% | -0% | 1811 | -10% | -2% | 1568 | -14% | -3% | 12% of 1886 | +50349% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2207 | 2174 | -10% | -46% | 2025 | -22% | -58% | 1553 | -36% | -63% | 17% of 2179 | +117% |
| yes | 1827 | 1822 | -9% | -0% | 1758 | -11% | -2% | 1555 | -15% | -3% | 9% of 1822 | +51866% |
