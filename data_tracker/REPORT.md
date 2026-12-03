# Coin tracker

Updated 2026-12-03 01:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3256 (each once, at first sight)
- Scam filter: 2287 pass, 969 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 445 | 435 | -2% | -29% | 388 | -45% | -62% | 279 | -44% | -67% | 32% of 439 | +91% |
| jup_trend | 1594 | 1586 | -8% | -0% | 1510 | -11% | -2% | 1341 | -11% | -2% | 9% of 1586 | +60376% |
| soltracker | 1319 | 1297 | -11% | -50% | 1181 | -12% | -59% | 873 | -38% | -62% | 12% of 1297 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3256 | 3218 | -9% | -5% | 2988 | -14% | -19% | 2425 | -23% | -23% | 13% of 3222 | +30573% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 969 | 961 | -1% | -1% | 904 | -20% | -4% | 744 | -17% | -5% | 15% of 961 | +100877% |
| pass | 2287 | 2257 | -13% | -9% | 2084 | -11% | -28% | 1681 | -26% | -35% | 12% of 2261 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1648 | 1619 | -12% | -50% | 1466 | -18% | -60% | 1082 | -40% | -64% | 15% of 1620 | +126% |
| yes | 1608 | 1599 | -6% | -0% | 1522 | -10% | -2% | 1343 | -9% | -1% | 11% of 1602 | +59900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1662 | 1632 | -10% | -46% | 1478 | -17% | -58% | 1084 | -38% | -62% | 17% of 1636 | +124% |
| yes | 1594 | 1586 | -8% | -0% | 1510 | -11% | -2% | 1341 | -11% | -2% | 9% of 1586 | +60376% |
