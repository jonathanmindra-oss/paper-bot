# Coin tracker

Updated 2026-12-03 21:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4041 (each once, at first sight)
- Scam filter: 2869 pass, 1172 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 623 | 608 | -5% | -20% | 576 | -39% | -55% | 406 | -50% | -70% | 34% of 612 | +85% |
| jup_trend | 1824 | 1817 | -9% | -0% | 1756 | -11% | -2% | 1547 | -15% | -3% | 9% of 1817 | +51925% |
| soltracker | 1709 | 1681 | -11% | -51% | 1549 | -19% | -60% | 1224 | -34% | -63% | 12% of 1682 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4041 | 3991 | -9% | -7% | 3767 | -17% | -27% | 3083 | -25% | -38% | 13% of 3996 | +24268% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1172 | 1168 | -2% | -1% | 1122 | -25% | -8% | 927 | -24% | -13% | 16% of 1168 | +81292% |
| pass | 2869 | 2823 | -12% | -11% | 2645 | -14% | -34% | 2156 | -26% | -45% | 13% of 2828 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2151 | 2114 | -12% | -50% | 1961 | -23% | -60% | 1525 | -38% | -65% | 15% of 2116 | +119% |
| yes | 1890 | 1877 | -6% | -0% | 1806 | -10% | -2% | 1558 | -13% | -3% | 12% of 1880 | +50489% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2203 | 2160 | -10% | -46% | 2011 | -22% | -58% | 1536 | -36% | -63% | 17% of 2165 | +117% |
| yes | 1824 | 1817 | -9% | -0% | 1756 | -11% | -2% | 1547 | -15% | -3% | 9% of 1817 | +51925% |
