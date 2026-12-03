# Coin tracker

Updated 2026-12-03 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4001 (each once, at first sight)
- Scam filter: 2832 pass, 1169 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 614 | 603 | -5% | -20% | 571 | -39% | -55% | 392 | -50% | -70% | 33% of 607 | +86% |
| jup_trend | 1820 | 1807 | -9% | -0% | 1750 | -11% | -2% | 1528 | -14% | -3% | 9% of 1807 | +52103% |
| soltracker | 1682 | 1650 | -11% | -51% | 1538 | -18% | -60% | 1219 | -34% | -63% | 12% of 1650 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4001 | 3946 | -10% | -6% | 3745 | -17% | -27% | 3047 | -25% | -38% | 13% of 3950 | +24410% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1169 | 1155 | -2% | -1% | 1116 | -24% | -8% | 920 | -24% | -12% | 16% of 1155 | +81729% |
| pass | 2832 | 2791 | -13% | -11% | 2629 | -14% | -34% | 2127 | -26% | -45% | 12% of 2795 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2119 | 2079 | -13% | -50% | 1947 | -23% | -60% | 1512 | -37% | -65% | 15% of 2080 | +120% |
| yes | 1882 | 1867 | -6% | -0% | 1798 | -10% | -2% | 1535 | -13% | -3% | 12% of 1870 | +50713% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2167 | 2125 | -10% | -46% | 1995 | -22% | -58% | 1519 | -36% | -63% | 17% of 2129 | +118% |
| yes | 1820 | 1807 | -9% | -0% | 1750 | -11% | -2% | 1528 | -14% | -3% | 9% of 1807 | +52103% |
