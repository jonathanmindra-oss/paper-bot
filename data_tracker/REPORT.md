# Coin tracker

Updated 2026-12-03 21:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4019 (each once, at first sight)
- Scam filter: 2849 pass, 1170 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 621 | 606 | -5% | -20% | 576 | -39% | -55% | 402 | -50% | -70% | 34% of 610 | +85% |
| jup_trend | 1822 | 1815 | -9% | -0% | 1753 | -11% | -2% | 1539 | -15% | -3% | 9% of 1815 | +52014% |
| soltracker | 1691 | 1665 | -11% | -51% | 1549 | -19% | -60% | 1224 | -34% | -63% | 12% of 1666 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4019 | 3971 | -9% | -7% | 3764 | -17% | -27% | 3072 | -25% | -38% | 13% of 3976 | +24287% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1170 | 1162 | -2% | -1% | 1121 | -25% | -9% | 925 | -24% | -13% | 16% of 1162 | +81365% |
| pass | 2849 | 2809 | -12% | -11% | 2643 | -14% | -34% | 2147 | -26% | -45% | 13% of 2814 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2131 | 2096 | -12% | -50% | 1961 | -23% | -60% | 1522 | -38% | -65% | 15% of 2098 | +119% |
| yes | 1888 | 1875 | -6% | -0% | 1803 | -10% | -2% | 1550 | -13% | -3% | 12% of 1878 | +50573% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2183 | 2142 | -10% | -46% | 2011 | -22% | -58% | 1533 | -36% | -63% | 18% of 2147 | +117% |
| yes | 1822 | 1815 | -9% | -0% | 1753 | -11% | -2% | 1539 | -15% | -3% | 9% of 1815 | +52014% |
