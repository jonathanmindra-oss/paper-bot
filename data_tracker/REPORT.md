# Coin tracker

Updated 2026-12-04 14:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4556 (each once, at first sight)
- Scam filter: 3271 pass, 1285 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 741 | 726 | -5% | -10% | 689 | -34% | -40% | 567 | -49% | -69% | 34% of 730 | +74% |
| jup_trend | 1934 | 1932 | -10% | -1% | 1913 | -14% | -3% | 1746 | -16% | -4% | 9% of 1932 | +47668% |
| soltracker | 2003 | 1992 | -11% | -50% | 1910 | -20% | -60% | 1514 | -38% | -63% | 13% of 1993 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4556 | 4529 | -10% | -7% | 4392 | -18% | -32% | 3713 | -28% | -44% | 14% of 4534 | +20828% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1285 | 1280 | -3% | -1% | 1250 | -25% | -10% | 1102 | -28% | -20% | 16% of 1280 | +72975% |
| pass | 3271 | 3249 | -13% | -12% | 3142 | -15% | -38% | 2611 | -29% | -49% | 14% of 3254 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2520 | 2501 | -12% | -48% | 2400 | -23% | -60% | 1922 | -41% | -65% | 15% of 2503 | +120% |
| yes | 2036 | 2028 | -7% | -0% | 1992 | -12% | -2% | 1791 | -15% | -4% | 14% of 2031 | +45778% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2608 | 2583 | -10% | -42% | 2465 | -21% | -57% | 1967 | -39% | -63% | 18% of 2588 | +117% |
| yes | 1934 | 1932 | -10% | -1% | 1913 | -14% | -3% | 1746 | -16% | -4% | 9% of 1932 | +47668% |
