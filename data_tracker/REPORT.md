# Coin tracker

Updated 2026-12-04 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4346 (each once, at first sight)
- Scam filter: 3110 pass, 1236 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 680 | 666 | -5% | -14% | 635 | -36% | -48% | 486 | -51% | -70% | 34% of 670 | +79% |
| jup_trend | 1907 | 1901 | -9% | -0% | 1855 | -13% | -2% | 1672 | -16% | -4% | 9% of 1901 | +49157% |
| soltracker | 1879 | 1866 | -11% | -51% | 1777 | -21% | -60% | 1395 | -36% | -63% | 12% of 1867 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4346 | 4313 | -10% | -7% | 4150 | -19% | -31% | 3446 | -28% | -43% | 14% of 4318 | +22037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1236 | 1233 | -3% | -1% | 1201 | -25% | -9% | 1020 | -26% | -16% | 16% of 1233 | +75948% |
| pass | 3110 | 3080 | -12% | -12% | 2949 | -16% | -37% | 2426 | -28% | -48% | 13% of 3085 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2360 | 2340 | -12% | -50% | 2231 | -25% | -60% | 1753 | -40% | -65% | 15% of 2342 | +119% |
| yes | 1986 | 1973 | -7% | -0% | 1919 | -11% | -2% | 1693 | -15% | -4% | 13% of 1976 | +47519% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2425 | 2398 | -10% | -45% | 2281 | -23% | -57% | 1774 | -39% | -63% | 18% of 2403 | +117% |
| yes | 1907 | 1901 | -9% | -0% | 1855 | -13% | -2% | 1672 | -16% | -4% | 9% of 1901 | +49157% |
