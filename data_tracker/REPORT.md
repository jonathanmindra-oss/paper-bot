# Coin tracker

Updated 2026-12-04 08:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4410 (each once, at first sight)
- Scam filter: 3160 pass, 1250 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 698 | 682 | -5% | -12% | 652 | -36% | -45% | 502 | -50% | -70% | 34% of 686 | +78% |
| jup_trend | 1915 | 1911 | -9% | -1% | 1877 | -13% | -2% | 1707 | -16% | -4% | 9% of 1911 | +48581% |
| soltracker | 1917 | 1900 | -11% | -51% | 1816 | -19% | -60% | 1430 | -37% | -63% | 13% of 1901 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4410 | 4373 | -10% | -7% | 4227 | -17% | -31% | 3529 | -28% | -42% | 14% of 4378 | +21639% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1250 | 1242 | -3% | -1% | 1216 | -25% | -9% | 1050 | -26% | -16% | 16% of 1242 | +75011% |
| pass | 3160 | 3131 | -12% | -12% | 3011 | -14% | -38% | 2479 | -28% | -48% | 14% of 3136 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2411 | 2385 | -12% | -49% | 2279 | -23% | -60% | 1795 | -40% | -65% | 15% of 2387 | +122% |
| yes | 1999 | 1988 | -7% | -0% | 1948 | -11% | -2% | 1734 | -15% | -4% | 13% of 1991 | +46812% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2481 | 2448 | -10% | -44% | 2336 | -21% | -57% | 1822 | -38% | -63% | 18% of 2453 | +120% |
| yes | 1915 | 1911 | -9% | -1% | 1877 | -13% | -2% | 1707 | -16% | -4% | 9% of 1911 | +48581% |
