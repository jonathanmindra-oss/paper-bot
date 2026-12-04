# Coin tracker

Updated 2026-12-04 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4415 (each once, at first sight)
- Scam filter: 3164 pass, 1251 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 702 | 684 | -5% | -12% | 654 | -35% | -45% | 503 | -50% | -70% | 34% of 688 | +78% |
| jup_trend | 1916 | 1912 | -9% | -1% | 1881 | -13% | -2% | 1709 | -16% | -4% | 9% of 1912 | +48478% |
| soltracker | 1917 | 1900 | -11% | -51% | 1816 | -19% | -60% | 1440 | -37% | -63% | 13% of 1901 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4415 | 4376 | -10% | -7% | 4233 | -17% | -31% | 3542 | -28% | -43% | 14% of 4381 | +21608% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1251 | 1243 | -3% | -1% | 1219 | -25% | -9% | 1055 | -27% | -17% | 16% of 1243 | +74827% |
| pass | 3164 | 3133 | -12% | -12% | 3014 | -14% | -37% | 2487 | -28% | -48% | 14% of 3138 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2412 | 2387 | -12% | -49% | 2280 | -23% | -60% | 1806 | -40% | -65% | 15% of 2389 | +122% |
| yes | 2003 | 1989 | -7% | -0% | 1953 | -11% | -2% | 1736 | -15% | -4% | 13% of 1992 | +46692% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2485 | 2450 | -10% | -44% | 2338 | -21% | -57% | 1833 | -39% | -63% | 18% of 2455 | +120% |
| yes | 1916 | 1912 | -9% | -1% | 1881 | -13% | -2% | 1709 | -16% | -4% | 9% of 1912 | +48478% |
