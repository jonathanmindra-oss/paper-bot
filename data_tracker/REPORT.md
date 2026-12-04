# Coin tracker

Updated 2026-12-04 08:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4412 (each once, at first sight)
- Scam filter: 3162 pass, 1250 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 699 | 683 | -5% | -12% | 652 | -36% | -45% | 502 | -50% | -70% | 34% of 687 | +78% |
| jup_trend | 1916 | 1911 | -9% | -1% | 1877 | -13% | -2% | 1708 | -16% | -4% | 9% of 1911 | +48581% |
| soltracker | 1917 | 1900 | -11% | -51% | 1816 | -19% | -60% | 1440 | -37% | -63% | 13% of 1901 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4412 | 4374 | -10% | -7% | 4227 | -17% | -31% | 3540 | -28% | -43% | 14% of 4379 | +21639% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1250 | 1243 | -3% | -1% | 1216 | -25% | -9% | 1054 | -27% | -17% | 16% of 1243 | +75011% |
| pass | 3162 | 3131 | -12% | -12% | 3011 | -14% | -38% | 2486 | -28% | -48% | 14% of 3136 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2412 | 2386 | -12% | -49% | 2279 | -23% | -60% | 1805 | -40% | -65% | 15% of 2388 | +122% |
| yes | 2000 | 1988 | -7% | -0% | 1948 | -11% | -2% | 1735 | -15% | -4% | 13% of 1991 | +46812% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2482 | 2449 | -10% | -44% | 2336 | -21% | -57% | 1832 | -39% | -63% | 18% of 2454 | +120% |
| yes | 1916 | 1911 | -9% | -1% | 1877 | -13% | -2% | 1708 | -16% | -4% | 9% of 1911 | +48581% |
