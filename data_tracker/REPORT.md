# Coin tracker

Updated 2026-12-01 23:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2348 (each once, at first sight)
- Scam filter: 1622 pass, 726 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 275 | 269 | -19% | -25% | 227 | -45% | -51% | 129 | -50% | -68% | 28% of 271 | +55% |
| jup_trend | 1310 | 1275 | -7% | -0% | 1194 | -10% | -1% | 921 | -7% | -0% | 6% of 1275 | +76336% |
| soltracker | 828 | 820 | -20% | -46% | 729 | -37% | -59% | 466 | -37% | -61% | 11% of 820 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2348 | 2300 | -12% | -2% | 2093 | -22% | -8% | 1481 | -19% | -9% | 10% of 2302 | +43576% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 726 | 720 | -5% | -0% | 670 | -16% | -2% | 499 | -14% | -1% | 12% of 720 | +136053% |
| pass | 1622 | 1580 | -16% | -6% | 1423 | -25% | -14% | 982 | -22% | -18% | 9% of 1582 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1037 | 1021 | -22% | -47% | 898 | -39% | -60% | 555 | -41% | -63% | 13% of 1022 | +68% |
| yes | 1311 | 1279 | -5% | -0% | 1195 | -9% | -1% | 926 | -6% | -0% | 7% of 1280 | +76271% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1038 | 1025 | -19% | -43% | 899 | -37% | -58% | 560 | -39% | -61% | 15% of 1027 | +66% |
| yes | 1310 | 1275 | -7% | -0% | 1194 | -10% | -1% | 921 | -7% | -0% | 6% of 1275 | +76336% |
