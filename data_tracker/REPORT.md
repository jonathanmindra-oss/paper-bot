# Coin tracker

Updated 2026-12-02 23:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3197 (each once, at first sight)
- Scam filter: 2244 pass, 953 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 435 | 420 | -4% | -29% | 380 | -45% | -62% | 273 | -44% | -66% | 33% of 424 | +92% |
| jup_trend | 1581 | 1565 | -8% | -0% | 1490 | -11% | -2% | 1316 | -11% | -2% | 9% of 1565 | +61187% |
| soltracker | 1280 | 1258 | -11% | -49% | 1140 | -12% | -59% | 833 | -38% | -62% | 12% of 1258 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3197 | 3145 | -9% | -5% | 2921 | -14% | -17% | 2357 | -23% | -21% | 13% of 3149 | +31271% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 953 | 941 | +0% | -1% | 888 | -20% | -4% | 728 | -17% | -5% | 15% of 941 | +102691% |
| pass | 2244 | 2204 | -13% | -9% | 2033 | -11% | -26% | 1629 | -26% | -35% | 12% of 2208 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1598 | 1566 | -13% | -50% | 1418 | -19% | -60% | 1042 | -40% | -64% | 15% of 1567 | +123% |
| yes | 1599 | 1579 | -6% | -0% | 1503 | -10% | -2% | 1315 | -9% | -1% | 10% of 1582 | +60657% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1616 | 1580 | -11% | -46% | 1431 | -17% | -58% | 1041 | -38% | -62% | 17% of 1584 | +121% |
| yes | 1581 | 1565 | -8% | -0% | 1490 | -11% | -2% | 1316 | -11% | -2% | 9% of 1565 | +61187% |
