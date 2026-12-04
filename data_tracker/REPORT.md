# Coin tracker

Updated 2026-12-04 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4327 (each once, at first sight)
- Scam filter: 3094 pass, 1233 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 677 | 661 | -5% | -14% | 629 | -36% | -49% | 480 | -51% | -70% | 34% of 665 | +80% |
| jup_trend | 1903 | 1896 | -9% | -0% | 1846 | -13% | -2% | 1633 | -16% | -4% | 9% of 1896 | +49396% |
| soltracker | 1867 | 1853 | -11% | -51% | 1752 | -21% | -59% | 1383 | -37% | -63% | 13% of 1854 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4327 | 4290 | -10% | -7% | 4110 | -18% | -30% | 3390 | -28% | -43% | 14% of 4295 | +22251% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1233 | 1231 | -3% | -1% | 1191 | -25% | -9% | 1008 | -26% | -16% | 16% of 1231 | +76584% |
| pass | 3094 | 3059 | -12% | -12% | 2919 | -16% | -37% | 2382 | -28% | -49% | 13% of 3064 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2344 | 2324 | -12% | -50% | 2202 | -25% | -60% | 1737 | -40% | -65% | 15% of 2326 | +119% |
| yes | 1983 | 1966 | -7% | -0% | 1908 | -11% | -2% | 1653 | -15% | -4% | 13% of 1969 | +47793% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2410 | 2380 | -10% | -45% | 2250 | -23% | -57% | 1757 | -39% | -63% | 18% of 2385 | +117% |
| yes | 1903 | 1896 | -9% | -0% | 1846 | -13% | -2% | 1633 | -16% | -4% | 9% of 1896 | +49396% |
