# Coin tracker

Updated 2026-12-03 20:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4003 (each once, at first sight)
- Scam filter: 2833 pass, 1170 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 615 | 605 | -5% | -20% | 572 | -39% | -55% | 398 | -49% | -70% | 34% of 609 | +86% |
| jup_trend | 1821 | 1810 | -9% | -0% | 1753 | -11% | -2% | 1532 | -14% | -3% | 9% of 1810 | +52014% |
| soltracker | 1682 | 1650 | -11% | -51% | 1538 | -18% | -60% | 1219 | -34% | -63% | 12% of 1650 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4003 | 3951 | -10% | -6% | 3749 | -17% | -27% | 3057 | -25% | -38% | 13% of 3955 | +24384% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1170 | 1156 | -2% | -1% | 1117 | -24% | -8% | 922 | -24% | -13% | 16% of 1156 | +81656% |
| pass | 2833 | 2795 | -13% | -11% | 2632 | -14% | -34% | 2135 | -26% | -45% | 13% of 2799 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2119 | 2080 | -13% | -50% | 1948 | -23% | -60% | 1515 | -37% | -65% | 15% of 2081 | +120% |
| yes | 1884 | 1871 | -6% | -0% | 1801 | -10% | -2% | 1542 | -13% | -3% | 12% of 1874 | +50629% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2168 | 2127 | -10% | -46% | 1996 | -22% | -58% | 1525 | -36% | -63% | 18% of 2131 | +118% |
| yes | 1821 | 1810 | -9% | -0% | 1753 | -11% | -2% | 1532 | -14% | -3% | 9% of 1810 | +52014% |
