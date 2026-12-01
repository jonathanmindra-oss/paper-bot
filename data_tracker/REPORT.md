# Coin tracker

Updated 2026-12-01 22:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2313 (each once, at first sight)
- Scam filter: 1592 pass, 721 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 272 | 266 | -19% | -24% | 225 | -45% | -51% | 129 | -50% | -68% | 28% of 268 | +55% |
| jup_trend | 1286 | 1264 | -7% | -0% | 1181 | -10% | -1% | 917 | -7% | -0% | 6% of 1264 | +77177% |
| soltracker | 820 | 815 | -20% | -46% | 729 | -37% | -59% | 454 | -38% | -61% | 11% of 815 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2313 | 2282 | -12% | -2% | 2078 | -22% | -8% | 1465 | -19% | -9% | 10% of 2284 | +43891% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 721 | 716 | -5% | -0% | 665 | -16% | -2% | 496 | -14% | -1% | 12% of 716 | +137076% |
| pass | 1592 | 1566 | -16% | -6% | 1413 | -25% | -14% | 969 | -22% | -17% | 9% of 1568 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1025 | 1013 | -22% | -47% | 894 | -39% | -60% | 542 | -41% | -63% | 13% of 1014 | +68% |
| yes | 1288 | 1269 | -5% | -0% | 1184 | -9% | -1% | 923 | -6% | -0% | 7% of 1270 | +76980% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1027 | 1018 | -19% | -43% | 897 | -37% | -58% | 548 | -40% | -61% | 15% of 1020 | +66% |
| yes | 1286 | 1264 | -7% | -0% | 1181 | -10% | -1% | 917 | -7% | -0% | 6% of 1264 | +77177% |
