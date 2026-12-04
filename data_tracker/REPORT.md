# Coin tracker

Updated 2026-12-04 07:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4393 (each once, at first sight)
- Scam filter: 3143 pass, 1250 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 690 | 678 | -5% | -12% | 649 | -36% | -45% | 497 | -51% | -70% | 35% of 682 | +78% |
| jup_trend | 1913 | 1908 | -9% | -1% | 1868 | -13% | -2% | 1701 | -16% | -4% | 9% of 1908 | +48815% |
| soltracker | 1910 | 1891 | -11% | -51% | 1797 | -18% | -60% | 1423 | -37% | -63% | 13% of 1892 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4393 | 4357 | -10% | -7% | 4196 | -17% | -31% | 3511 | -28% | -43% | 14% of 4362 | +21798% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1250 | 1239 | -3% | -1% | 1211 | -25% | -9% | 1044 | -26% | -16% | 16% of 1239 | +75321% |
| pass | 3143 | 3118 | -12% | -12% | 2985 | -14% | -37% | 2467 | -28% | -48% | 14% of 3123 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2399 | 2373 | -12% | -49% | 2257 | -23% | -60% | 1785 | -40% | -65% | 15% of 2375 | +121% |
| yes | 1994 | 1984 | -7% | -0% | 1939 | -11% | -2% | 1726 | -15% | -4% | 13% of 1987 | +47029% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2466 | 2435 | -10% | -44% | 2314 | -21% | -57% | 1810 | -39% | -63% | 18% of 2440 | +119% |
| yes | 1913 | 1908 | -9% | -1% | 1868 | -13% | -2% | 1701 | -16% | -4% | 9% of 1908 | +48815% |
