# Coin tracker

Updated 2026-12-04 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4377 (each once, at first sight)
- Scam filter: 3136 pass, 1241 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 686 | 677 | -5% | -13% | 642 | -36% | -47% | 494 | -51% | -71% | 35% of 681 | +79% |
| jup_trend | 1910 | 1908 | -9% | -1% | 1863 | -13% | -2% | 1692 | -16% | -4% | 9% of 1908 | +48946% |
| soltracker | 1901 | 1878 | -11% | -51% | 1797 | -18% | -60% | 1412 | -37% | -63% | 13% of 1879 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4377 | 4343 | -10% | -7% | 4184 | -17% | -31% | 3488 | -28% | -43% | 14% of 4348 | +21860% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1241 | 1237 | -3% | -1% | 1209 | -25% | -9% | 1037 | -26% | -17% | 16% of 1237 | +75446% |
| pass | 3136 | 3106 | -12% | -12% | 2975 | -14% | -38% | 2451 | -28% | -48% | 14% of 3111 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2387 | 2359 | -12% | -50% | 2254 | -23% | -60% | 1773 | -40% | -65% | 15% of 2361 | +121% |
| yes | 1990 | 1984 | -7% | -0% | 1930 | -11% | -2% | 1715 | -15% | -4% | 13% of 1987 | +47248% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2453 | 2421 | -10% | -44% | 2307 | -21% | -57% | 1796 | -39% | -63% | 18% of 2426 | +120% |
| yes | 1910 | 1908 | -9% | -1% | 1863 | -13% | -2% | 1692 | -16% | -4% | 9% of 1908 | +48946% |
