# Coin tracker

Updated 2026-12-03 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3978 (each once, at first sight)
- Scam filter: 2815 pass, 1163 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 611 | 601 | -5% | -20% | 571 | -39% | -55% | 392 | -50% | -70% | 33% of 605 | +86% |
| jup_trend | 1816 | 1804 | -9% | -0% | 1747 | -11% | -2% | 1526 | -14% | -3% | 9% of 1804 | +52192% |
| soltracker | 1666 | 1643 | -11% | -51% | 1528 | -18% | -59% | 1205 | -33% | -63% | 12% of 1643 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3978 | 3934 | -10% | -6% | 3732 | -17% | -26% | 3031 | -25% | -37% | 13% of 3938 | +24495% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1163 | 1153 | -2% | -1% | 1110 | -24% | -8% | 913 | -23% | -12% | 16% of 1153 | +82171% |
| pass | 2815 | 2781 | -13% | -11% | 2622 | -14% | -34% | 2118 | -25% | -45% | 12% of 2785 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2099 | 2072 | -13% | -50% | 1937 | -23% | -60% | 1497 | -37% | -65% | 15% of 2073 | +120% |
| yes | 1879 | 1862 | -6% | -0% | 1795 | -10% | -2% | 1534 | -13% | -3% | 12% of 1865 | +50798% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 0 | - | - | 0 | - | - | 0% of 14 | - |
| no | 2148 | 2116 | -10% | -46% | 1985 | -22% | -58% | 1505 | -35% | -63% | 17% of 2120 | +118% |
| yes | 1816 | 1804 | -9% | -0% | 1747 | -11% | -2% | 1526 | -14% | -3% | 9% of 1804 | +52192% |
