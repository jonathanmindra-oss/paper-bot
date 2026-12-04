# Coin tracker

Updated 2026-12-04 06:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4344 (each once, at first sight)
- Scam filter: 3109 pass, 1235 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 679 | 666 | -5% | -14% | 635 | -36% | -48% | 484 | -51% | -70% | 34% of 670 | +79% |
| jup_trend | 1906 | 1900 | -9% | -0% | 1854 | -13% | -2% | 1665 | -16% | -4% | 9% of 1900 | +49183% |
| soltracker | 1879 | 1866 | -11% | -51% | 1763 | -21% | -59% | 1395 | -36% | -63% | 12% of 1867 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4344 | 4312 | -10% | -7% | 4135 | -19% | -31% | 3437 | -28% | -43% | 14% of 4317 | +22117% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1235 | 1233 | -3% | -1% | 1199 | -25% | -9% | 1017 | -26% | -16% | 16% of 1233 | +76075% |
| pass | 3109 | 3079 | -12% | -12% | 2936 | -16% | -37% | 2420 | -28% | -48% | 13% of 3084 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2359 | 2340 | -12% | -50% | 2219 | -25% | -60% | 1752 | -40% | -65% | 15% of 2342 | +119% |
| yes | 1985 | 1972 | -7% | -0% | 1916 | -11% | -2% | 1685 | -15% | -4% | 13% of 1975 | +47593% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2424 | 2398 | -10% | -45% | 2267 | -23% | -57% | 1772 | -39% | -63% | 18% of 2403 | +117% |
| yes | 1906 | 1900 | -9% | -0% | 1854 | -13% | -2% | 1665 | -16% | -4% | 9% of 1900 | +49183% |
