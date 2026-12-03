# Coin tracker

Updated 2026-12-03 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4087 (each once, at first sight)
- Scam filter: 2900 pass, 1187 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 630 | 623 | -5% | -18% | 586 | -38% | -54% | 425 | -50% | -70% | 34% of 627 | +85% |
| jup_trend | 1840 | 1827 | -9% | -0% | 1766 | -12% | -2% | 1568 | -15% | -3% | 9% of 1827 | +51632% |
| soltracker | 1733 | 1708 | -11% | -51% | 1588 | -19% | -60% | 1258 | -35% | -63% | 12% of 1709 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4087 | 4043 | -10% | -7% | 3826 | -17% | -28% | 3153 | -26% | -40% | 14% of 4048 | +23895% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1187 | 1175 | -2% | -1% | 1129 | -25% | -9% | 941 | -25% | -14% | 16% of 1175 | +80788% |
| pass | 2900 | 2868 | -13% | -11% | 2697 | -15% | -35% | 2212 | -27% | -46% | 13% of 2873 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2182 | 2150 | -12% | -50% | 2004 | -24% | -60% | 1570 | -38% | -65% | 15% of 2152 | +119% |
| yes | 1905 | 1893 | -6% | -0% | 1822 | -10% | -2% | 1583 | -14% | -3% | 12% of 1896 | +50046% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2233 | 2202 | -10% | -45% | 2060 | -22% | -58% | 1585 | -37% | -63% | 18% of 2207 | +117% |
| yes | 1840 | 1827 | -9% | -0% | 1766 | -12% | -2% | 1568 | -15% | -3% | 9% of 1827 | +51632% |
