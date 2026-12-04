# Coin tracker

Updated 2026-12-04 13:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4543 (each once, at first sight)
- Scam filter: 3260 pass, 1283 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 733 | 724 | -5% | -10% | 682 | -34% | -42% | 553 | -50% | -69% | 34% of 728 | +75% |
| jup_trend | 1933 | 1931 | -10% | -1% | 1911 | -14% | -3% | 1745 | -16% | -4% | 9% of 1931 | +47717% |
| soltracker | 1999 | 1987 | -11% | -50% | 1901 | -19% | -59% | 1514 | -38% | -63% | 13% of 1988 | +131% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4543 | 4521 | -10% | -7% | 4374 | -18% | -32% | 3698 | -28% | -45% | 14% of 4526 | +20913% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1283 | 1279 | -3% | -1% | 1242 | -26% | -9% | 1098 | -27% | -19% | 16% of 1279 | +73442% |
| pass | 3260 | 3242 | -13% | -12% | 3132 | -15% | -38% | 2600 | -29% | -49% | 14% of 3247 | +83% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2510 | 2496 | -12% | -48% | 2386 | -23% | -60% | 1914 | -41% | -65% | 15% of 2498 | +119% |
| yes | 2033 | 2025 | -7% | -0% | 1988 | -12% | -2% | 1784 | -15% | -4% | 14% of 2028 | +45870% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2596 | 2576 | -10% | -42% | 2449 | -21% | -57% | 1953 | -39% | -63% | 18% of 2581 | +117% |
| yes | 1933 | 1931 | -10% | -1% | 1911 | -14% | -3% | 1745 | -16% | -4% | 9% of 1931 | +47717% |
