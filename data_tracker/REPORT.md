# Coin tracker

Updated 2026-12-04 10:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4461 (each once, at first sight)
- Scam filter: 3199 pass, 1262 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 714 | 703 | -4% | -10% | 661 | -35% | -44% | 522 | -50% | -69% | 34% of 707 | +77% |
| jup_trend | 1921 | 1918 | -10% | -1% | 1895 | -13% | -3% | 1726 | -16% | -4% | 9% of 1918 | +48120% |
| soltracker | 1946 | 1924 | -11% | -51% | 1848 | -19% | -60% | 1459 | -37% | -63% | 13% of 1925 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4461 | 4425 | -10% | -7% | 4284 | -18% | -31% | 3596 | -28% | -43% | 14% of 4430 | +21352% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1262 | 1254 | -3% | -1% | 1228 | -25% | -9% | 1069 | -27% | -17% | 16% of 1254 | +74279% |
| pass | 3199 | 3171 | -12% | -11% | 3056 | -14% | -37% | 2527 | -28% | -48% | 14% of 3176 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2448 | 2420 | -12% | -49% | 2319 | -23% | -60% | 1838 | -40% | -65% | 15% of 2422 | +121% |
| yes | 2013 | 2005 | -7% | -0% | 1965 | -11% | -2% | 1758 | -15% | -4% | 13% of 2008 | +46407% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2526 | 2493 | -10% | -43% | 2375 | -21% | -57% | 1870 | -39% | -63% | 18% of 2498 | +119% |
| yes | 1921 | 1918 | -10% | -1% | 1895 | -13% | -3% | 1726 | -16% | -4% | 9% of 1918 | +48120% |
