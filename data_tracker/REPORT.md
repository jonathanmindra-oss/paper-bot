# Coin tracker

Updated 2026-12-05 01:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5025 (each once, at first sight)
- Scam filter: 3620 pass, 1405 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 833 | 823 | -6% | -9% | 798 | -33% | -36% | 640 | -46% | -63% | 34% of 827 | +70% |
| jup_trend | 2073 | 2065 | -11% | -1% | 1977 | -15% | -3% | 1861 | -17% | -5% | 10% of 2065 | +46125% |
| soltracker | 2249 | 2220 | -13% | -50% | 2120 | -22% | -59% | 1786 | -35% | -64% | 13% of 2223 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5025 | 4979 | -11% | -8% | 4767 | -20% | -34% | 4170 | -28% | -48% | 15% of 4986 | +19190% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1405 | 1396 | -5% | -2% | 1338 | -27% | -13% | 1205 | -29% | -24% | 17% of 1397 | +68180% |
| pass | 3620 | 3583 | -14% | -14% | 3429 | -17% | -39% | 2965 | -27% | -51% | 15% of 3589 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2840 | 2805 | -14% | -48% | 2682 | -25% | -59% | 2242 | -38% | -64% | 16% of 2809 | +114% |
| yes | 2185 | 2174 | -7% | -0% | 2085 | -13% | -2% | 1928 | -16% | -5% | 14% of 2177 | +43738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2938 | 2900 | -12% | -40% | 2776 | -23% | -56% | 2295 | -37% | -63% | 19% of 2907 | +111% |
| yes | 2073 | 2065 | -11% | -1% | 1977 | -15% | -3% | 1861 | -17% | -5% | 10% of 2065 | +46125% |
