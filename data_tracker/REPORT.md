# Coin tracker

Updated 2026-12-04 14:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4576 (each once, at first sight)
- Scam filter: 3286 pass, 1290 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 750 | 733 | -5% | -10% | 696 | -33% | -38% | 571 | -49% | -68% | 34% of 737 | +73% |
| jup_trend | 1938 | 1933 | -10% | -1% | 1916 | -14% | -3% | 1752 | -16% | -4% | 9% of 1933 | +47593% |
| soltracker | 2011 | 1998 | -11% | -50% | 1917 | -20% | -60% | 1538 | -38% | -63% | 13% of 1999 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4576 | 4542 | -10% | -7% | 4409 | -18% | -31% | 3747 | -29% | -45% | 14% of 4547 | +20748% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1290 | 1285 | -3% | -1% | 1250 | -25% | -10% | 1117 | -28% | -21% | 16% of 1285 | +72975% |
| pass | 3286 | 3257 | -13% | -12% | 3159 | -15% | -38% | 2630 | -29% | -50% | 14% of 3262 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2536 | 2511 | -12% | -48% | 2411 | -23% | -60% | 1947 | -41% | -65% | 15% of 2513 | +119% |
| yes | 2040 | 2031 | -7% | -0% | 1998 | -12% | -2% | 1800 | -15% | -4% | 14% of 2034 | +45641% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2624 | 2595 | -10% | -42% | 2479 | -21% | -57% | 1995 | -40% | -63% | 18% of 2600 | +117% |
| yes | 1938 | 1933 | -10% | -1% | 1916 | -14% | -3% | 1752 | -16% | -4% | 9% of 1933 | +47593% |
