# Coin tracker

Updated 2026-12-04 05:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4337 (each once, at first sight)
- Scam filter: 3103 pass, 1234 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 678 | 664 | -5% | -14% | 632 | -36% | -48% | 481 | -51% | -71% | 34% of 668 | +80% |
| jup_trend | 1905 | 1897 | -9% | -0% | 1848 | -13% | -2% | 1647 | -16% | -4% | 9% of 1897 | +49343% |
| soltracker | 1874 | 1853 | -11% | -51% | 1763 | -21% | -59% | 1395 | -36% | -63% | 13% of 1854 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4337 | 4294 | -10% | -7% | 4126 | -19% | -31% | 3416 | -28% | -43% | 14% of 4299 | +22165% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1234 | 1231 | -3% | -1% | 1196 | -25% | -9% | 1012 | -26% | -16% | 16% of 1231 | +76265% |
| pass | 3103 | 3063 | -12% | -12% | 2930 | -16% | -37% | 2404 | -28% | -48% | 13% of 3068 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2353 | 2325 | -12% | -50% | 2215 | -25% | -60% | 1750 | -40% | -65% | 15% of 2327 | +119% |
| yes | 1984 | 1969 | -7% | -0% | 1911 | -11% | -2% | 1666 | -15% | -4% | 13% of 1972 | +47718% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 0 | - | - | 0% of 14 | +33% |
| no | 2418 | 2383 | -10% | -45% | 2264 | -23% | -57% | 1769 | -39% | -63% | 18% of 2388 | +117% |
| yes | 1905 | 1897 | -9% | -0% | 1848 | -13% | -2% | 1647 | -16% | -4% | 9% of 1897 | +49343% |
