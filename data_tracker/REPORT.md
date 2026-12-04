# Coin tracker

Updated 2026-12-04 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4525 (each once, at first sight)
- Scam filter: 3246 pass, 1279 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 728 | 718 | -5% | -10% | 677 | -34% | -42% | 539 | -50% | -69% | 34% of 722 | +75% |
| jup_trend | 1930 | 1924 | -10% | -1% | 1908 | -14% | -3% | 1739 | -16% | -4% | 9% of 1924 | +47792% |
| soltracker | 1988 | 1967 | -11% | -50% | 1879 | -19% | -60% | 1492 | -38% | -63% | 13% of 1968 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4525 | 4489 | -10% | -7% | 4344 | -18% | -31% | 3657 | -28% | -44% | 14% of 4494 | +21057% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1279 | 1271 | -3% | -1% | 1237 | -25% | -9% | 1085 | -27% | -18% | 16% of 1271 | +73739% |
| pass | 3246 | 3218 | -12% | -11% | 3107 | -15% | -38% | 2572 | -29% | -49% | 14% of 3223 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2498 | 2473 | -12% | -48% | 2360 | -23% | -60% | 1882 | -41% | -65% | 15% of 2475 | +120% |
| yes | 2027 | 2016 | -7% | -0% | 1984 | -11% | -2% | 1775 | -15% | -4% | 13% of 2019 | +45963% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2581 | 2551 | -10% | -42% | 2422 | -21% | -57% | 1918 | -39% | -63% | 18% of 2556 | +117% |
| yes | 1930 | 1924 | -10% | -1% | 1908 | -14% | -3% | 1739 | -16% | -4% | 9% of 1924 | +47792% |
