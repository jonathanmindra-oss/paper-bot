# Coin tracker

Updated 2026-12-04 23:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4960 (each once, at first sight)
- Scam filter: 3568 pass, 1392 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 821 | 811 | -6% | -9% | 790 | -33% | -36% | 626 | -46% | -64% | 34% of 815 | +70% |
| jup_trend | 2054 | 2013 | -10% | -1% | 1958 | -15% | -3% | 1843 | -17% | -5% | 10% of 2013 | +46572% |
| soltracker | 2214 | 2185 | -12% | -50% | 2088 | -21% | -59% | 1752 | -39% | -64% | 13% of 2188 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4960 | 4880 | -11% | -8% | 4708 | -19% | -33% | 4104 | -29% | -47% | 15% of 4887 | +19434% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1392 | 1361 | -5% | -2% | 1325 | -26% | -12% | 1188 | -28% | -22% | 17% of 1362 | +68848% |
| pass | 3568 | 3519 | -13% | -13% | 3383 | -16% | -38% | 2916 | -29% | -51% | 14% of 3525 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2793 | 2761 | -14% | -48% | 2642 | -25% | -59% | 2201 | -41% | -64% | 16% of 2765 | +114% |
| yes | 2167 | 2119 | -7% | -0% | 2066 | -12% | -2% | 1903 | -15% | -4% | 14% of 2122 | +44140% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2892 | 2853 | -11% | -41% | 2736 | -22% | -56% | 2247 | -39% | -63% | 19% of 2860 | +112% |
| yes | 2054 | 2013 | -10% | -1% | 1958 | -15% | -3% | 1843 | -17% | -5% | 10% of 2013 | +46572% |
