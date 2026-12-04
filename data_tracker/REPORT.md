# Coin tracker

Updated 2026-12-04 10:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4478 (each once, at first sight)
- Scam filter: 3211 pass, 1267 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 716 | 703 | -4% | -10% | 664 | -35% | -44% | 524 | -50% | -69% | 34% of 707 | +76% |
| jup_trend | 1924 | 1919 | -10% | -1% | 1897 | -13% | -3% | 1726 | -16% | -4% | 9% of 1919 | +48069% |
| soltracker | 1958 | 1934 | -11% | -51% | 1854 | -19% | -60% | 1466 | -37% | -63% | 13% of 1935 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4478 | 4436 | -10% | -7% | 4295 | -18% | -31% | 3605 | -28% | -43% | 14% of 4441 | +21297% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1267 | 1257 | -3% | -1% | 1231 | -25% | -9% | 1070 | -27% | -18% | 16% of 1257 | +74098% |
| pass | 3211 | 3179 | -12% | -12% | 3064 | -14% | -37% | 2535 | -29% | -49% | 14% of 3184 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2462 | 2430 | -12% | -49% | 2326 | -23% | -60% | 1846 | -41% | -65% | 15% of 2432 | +121% |
| yes | 2016 | 2006 | -7% | -0% | 1969 | -11% | -2% | 1759 | -15% | -4% | 13% of 2009 | +46313% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2540 | 2503 | -10% | -43% | 2384 | -21% | -57% | 1879 | -39% | -63% | 18% of 2508 | +119% |
| yes | 1924 | 1919 | -10% | -1% | 1897 | -13% | -3% | 1726 | -16% | -4% | 9% of 1919 | +48069% |
