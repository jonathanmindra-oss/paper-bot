# Coin tracker

Updated 2026-12-04 07:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4365 (each once, at first sight)
- Scam filter: 3125 pass, 1240 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 684 | 674 | -5% | -13% | 637 | -36% | -47% | 490 | -51% | -71% | 35% of 678 | +79% |
| jup_trend | 1909 | 1905 | -9% | -1% | 1859 | -13% | -2% | 1687 | -16% | -4% | 9% of 1905 | +49051% |
| soltracker | 1892 | 1873 | -11% | -51% | 1786 | -18% | -60% | 1412 | -37% | -63% | 13% of 1874 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4365 | 4332 | -10% | -7% | 4165 | -17% | -31% | 3479 | -28% | -43% | 14% of 4337 | +21960% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1240 | 1234 | -3% | -1% | 1205 | -25% | -9% | 1031 | -26% | -16% | 16% of 1234 | +75696% |
| pass | 3125 | 3098 | -12% | -12% | 2960 | -14% | -38% | 2448 | -28% | -48% | 14% of 3103 | +84% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2377 | 2351 | -12% | -50% | 2240 | -23% | -60% | 1772 | -40% | -65% | 15% of 2353 | +122% |
| yes | 1988 | 1981 | -7% | -0% | 1925 | -11% | -2% | 1707 | -15% | -4% | 13% of 1984 | +47371% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2442 | 2413 | -10% | -44% | 2292 | -21% | -57% | 1792 | -39% | -63% | 18% of 2418 | +120% |
| yes | 1909 | 1905 | -9% | -1% | 1859 | -13% | -2% | 1687 | -16% | -4% | 9% of 1905 | +49051% |
