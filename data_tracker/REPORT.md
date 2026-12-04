# Coin tracker

Updated 2026-12-04 07:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4379 (each once, at first sight)
- Scam filter: 3136 pass, 1243 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 687 | 677 | -5% | -13% | 645 | -36% | -47% | 496 | -51% | -70% | 35% of 681 | +78% |
| jup_trend | 1911 | 1908 | -9% | -1% | 1863 | -13% | -2% | 1697 | -16% | -4% | 9% of 1908 | +48946% |
| soltracker | 1901 | 1878 | -11% | -51% | 1797 | -18% | -60% | 1423 | -37% | -63% | 13% of 1879 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4379 | 4343 | -10% | -7% | 4187 | -17% | -31% | 3506 | -28% | -43% | 14% of 4348 | +21844% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1243 | 1237 | -3% | -1% | 1209 | -25% | -9% | 1041 | -26% | -17% | 16% of 1237 | +75446% |
| pass | 3136 | 3106 | -12% | -12% | 2978 | -14% | -38% | 2465 | -28% | -48% | 14% of 3111 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2388 | 2359 | -12% | -50% | 2256 | -23% | -60% | 1784 | -40% | -65% | 15% of 2361 | +121% |
| yes | 1991 | 1984 | -7% | -0% | 1931 | -11% | -2% | 1722 | -15% | -4% | 13% of 1987 | +47224% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2454 | 2421 | -10% | -44% | 2310 | -21% | -57% | 1809 | -39% | -63% | 18% of 2426 | +119% |
| yes | 1911 | 1908 | -9% | -1% | 1863 | -13% | -2% | 1697 | -16% | -4% | 9% of 1908 | +48946% |
