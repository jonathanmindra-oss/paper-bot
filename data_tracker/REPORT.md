# Coin tracker

Updated 2026-12-03 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4107 (each once, at first sight)
- Scam filter: 2920 pass, 1187 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 630 | 624 | -5% | -18% | 586 | -38% | -54% | 425 | -50% | -70% | 34% of 628 | +85% |
| jup_trend | 1842 | 1829 | -9% | -0% | 1767 | -12% | -2% | 1570 | -15% | -3% | 9% of 1829 | +51602% |
| soltracker | 1752 | 1723 | -11% | -51% | 1588 | -19% | -60% | 1258 | -35% | -63% | 12% of 1724 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4107 | 4060 | -9% | -7% | 3827 | -18% | -28% | 3155 | -26% | -40% | 14% of 4065 | +23889% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1187 | 1180 | -2% | -1% | 1129 | -25% | -9% | 942 | -25% | -14% | 16% of 1180 | +80788% |
| pass | 2920 | 2880 | -12% | -11% | 2698 | -15% | -35% | 2213 | -27% | -46% | 13% of 2885 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2202 | 2166 | -12% | -50% | 2005 | -24% | -60% | 1570 | -38% | -65% | 15% of 2168 | +119% |
| yes | 1905 | 1894 | -6% | -0% | 1822 | -10% | -2% | 1585 | -14% | -3% | 12% of 1897 | +50046% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2251 | 2217 | -10% | -46% | 2060 | -22% | -58% | 1585 | -37% | -63% | 18% of 2222 | +117% |
| yes | 1842 | 1829 | -9% | -0% | 1767 | -12% | -2% | 1570 | -15% | -3% | 9% of 1829 | +51602% |
