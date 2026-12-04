# Coin tracker

Updated 2026-12-04 08:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4410 (each once, at first sight)
- Scam filter: 3160 pass, 1250 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 698 | 682 | -5% | -12% | 652 | -36% | -45% | 500 | -51% | -70% | 34% of 686 | +78% |
| jup_trend | 1915 | 1910 | -10% | -1% | 1876 | -13% | -2% | 1706 | -16% | -4% | 9% of 1910 | +48607% |
| soltracker | 1917 | 1900 | -11% | -51% | 1816 | -19% | -60% | 1430 | -37% | -63% | 13% of 1901 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4410 | 4372 | -10% | -7% | 4226 | -17% | -31% | 3526 | -28% | -43% | 14% of 4377 | +21644% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1250 | 1241 | -3% | -1% | 1215 | -25% | -9% | 1049 | -26% | -17% | 16% of 1241 | +75073% |
| pass | 3160 | 3131 | -12% | -12% | 3011 | -14% | -38% | 2477 | -28% | -48% | 14% of 3136 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2411 | 2385 | -12% | -49% | 2279 | -23% | -60% | 1794 | -40% | -65% | 15% of 2387 | +122% |
| yes | 1999 | 1987 | -7% | -0% | 1947 | -11% | -2% | 1732 | -15% | -4% | 13% of 1990 | +46836% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2481 | 2448 | -10% | -44% | 2336 | -21% | -57% | 1820 | -39% | -63% | 18% of 2453 | +120% |
| yes | 1915 | 1910 | -10% | -1% | 1876 | -13% | -2% | 1706 | -16% | -4% | 9% of 1910 | +48607% |
