# Coin tracker

Updated 2026-12-03 20:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3976 (each once, at first sight)
- Scam filter: 2814 pass, 1162 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 610 | 601 | -5% | -20% | 570 | -39% | -55% | 391 | -50% | -71% | 33% of 605 | +86% |
| jup_trend | 1815 | 1803 | -9% | -0% | 1747 | -11% | -2% | 1525 | -14% | -3% | 9% of 1803 | +52192% |
| soltracker | 1666 | 1643 | -11% | -51% | 1528 | -18% | -59% | 1205 | -33% | -63% | 12% of 1643 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3976 | 3933 | -10% | -6% | 3731 | -17% | -26% | 3029 | -25% | -37% | 13% of 3937 | +24501% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1162 | 1152 | -2% | -1% | 1109 | -24% | -8% | 913 | -23% | -12% | 16% of 1152 | +82245% |
| pass | 2814 | 2781 | -13% | -11% | 2622 | -14% | -34% | 2116 | -25% | -45% | 12% of 2785 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2098 | 2072 | -13% | -50% | 1937 | -23% | -60% | 1496 | -37% | -65% | 15% of 2073 | +120% |
| yes | 1878 | 1861 | -6% | -0% | 1794 | -10% | -2% | 1533 | -13% | -3% | 12% of 1864 | +50826% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2147 | 2116 | -10% | -46% | 1984 | -22% | -58% | 1504 | -36% | -63% | 17% of 2120 | +118% |
| yes | 1815 | 1803 | -9% | -0% | 1747 | -11% | -2% | 1525 | -14% | -3% | 9% of 1803 | +52192% |
