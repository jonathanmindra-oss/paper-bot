# Coin tracker

Updated 2026-12-03 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4022 (each once, at first sight)
- Scam filter: 2852 pass, 1170 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 622 | 607 | -5% | -20% | 576 | -39% | -55% | 402 | -50% | -70% | 34% of 611 | +85% |
| jup_trend | 1824 | 1816 | -9% | -0% | 1755 | -11% | -2% | 1543 | -15% | -3% | 9% of 1816 | +51955% |
| soltracker | 1691 | 1665 | -11% | -51% | 1549 | -19% | -60% | 1224 | -34% | -63% | 12% of 1666 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4022 | 3973 | -9% | -7% | 3766 | -17% | -27% | 3076 | -25% | -38% | 13% of 3978 | +24274% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1170 | 1163 | -2% | -1% | 1121 | -25% | -9% | 925 | -24% | -13% | 16% of 1163 | +81365% |
| pass | 2852 | 2810 | -12% | -11% | 2645 | -14% | -34% | 2151 | -26% | -45% | 13% of 2815 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2133 | 2097 | -12% | -50% | 1961 | -23% | -60% | 1524 | -38% | -65% | 15% of 2099 | +119% |
| yes | 1889 | 1876 | -6% | -0% | 1805 | -10% | -2% | 1552 | -13% | -3% | 12% of 1879 | +50517% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2184 | 2143 | -10% | -46% | 2011 | -22% | -58% | 1533 | -36% | -63% | 18% of 2148 | +117% |
| yes | 1824 | 1816 | -9% | -0% | 1755 | -11% | -2% | 1543 | -15% | -3% | 9% of 1816 | +51955% |
