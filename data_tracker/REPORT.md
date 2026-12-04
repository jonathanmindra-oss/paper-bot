# Coin tracker

Updated 2026-12-04 09:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4441 (each once, at first sight)
- Scam filter: 3184 pass, 1257 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 707 | 700 | -4% | -10% | 656 | -35% | -45% | 519 | -50% | -70% | 35% of 704 | +77% |
| jup_trend | 1919 | 1916 | -10% | -1% | 1889 | -13% | -3% | 1717 | -16% | -4% | 9% of 1916 | +48273% |
| soltracker | 1935 | 1916 | -11% | -51% | 1836 | -18% | -60% | 1452 | -37% | -63% | 13% of 1917 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4441 | 4412 | -10% | -7% | 4262 | -17% | -31% | 3577 | -28% | -43% | 14% of 4417 | +21462% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1257 | 1251 | -3% | -1% | 1222 | -25% | -9% | 1065 | -27% | -17% | 16% of 1251 | +74643% |
| pass | 3184 | 3161 | -12% | -11% | 3040 | -14% | -37% | 2512 | -28% | -48% | 14% of 3166 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2432 | 2410 | -12% | -49% | 2304 | -23% | -60% | 1828 | -40% | -65% | 15% of 2412 | +122% |
| yes | 2009 | 2002 | -7% | -0% | 1958 | -11% | -2% | 1749 | -15% | -4% | 13% of 2005 | +46573% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2508 | 2482 | -10% | -43% | 2359 | -21% | -57% | 1860 | -39% | -63% | 18% of 2487 | +120% |
| yes | 1919 | 1916 | -10% | -1% | 1889 | -13% | -3% | 1717 | -16% | -4% | 9% of 1916 | +48273% |
