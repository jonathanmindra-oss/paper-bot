# Coin tracker

Updated 2026-12-03 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4002 (each once, at first sight)
- Scam filter: 2832 pass, 1170 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 615 | 604 | -5% | -20% | 571 | -39% | -55% | 396 | -49% | -70% | 33% of 608 | +86% |
| jup_trend | 1820 | 1809 | -9% | -0% | 1752 | -11% | -2% | 1531 | -14% | -3% | 9% of 1809 | +52044% |
| soltracker | 1682 | 1650 | -11% | -51% | 1538 | -18% | -60% | 1219 | -34% | -63% | 12% of 1650 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4002 | 3949 | -10% | -6% | 3747 | -17% | -27% | 3054 | -25% | -38% | 13% of 3953 | +24397% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1170 | 1156 | -2% | -1% | 1117 | -24% | -8% | 921 | -24% | -13% | 16% of 1156 | +81656% |
| pass | 2832 | 2793 | -13% | -11% | 2630 | -14% | -34% | 2133 | -26% | -45% | 13% of 2797 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2119 | 2080 | -13% | -50% | 1947 | -23% | -60% | 1514 | -37% | -65% | 15% of 2081 | +120% |
| yes | 1883 | 1869 | -6% | -0% | 1800 | -10% | -2% | 1540 | -13% | -3% | 12% of 1872 | +50657% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2168 | 2126 | -10% | -46% | 1995 | -22% | -58% | 1523 | -36% | -63% | 17% of 2130 | +118% |
| yes | 1820 | 1809 | -9% | -0% | 1752 | -11% | -2% | 1531 | -14% | -3% | 9% of 1809 | +52044% |
