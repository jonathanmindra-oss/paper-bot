# Coin tracker

Updated 2026-12-03 01:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3244 (each once, at first sight)
- Scam filter: 2279 pass, 965 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 445 | 434 | -2% | -29% | 388 | -45% | -62% | 278 | -44% | -67% | 32% of 438 | +91% |
| jup_trend | 1593 | 1584 | -8% | -0% | 1510 | -11% | -2% | 1338 | -11% | -2% | 9% of 1584 | +60376% |
| soltracker | 1308 | 1280 | -12% | -49% | 1181 | -12% | -59% | 857 | -38% | -62% | 12% of 1280 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3244 | 3199 | -9% | -5% | 2988 | -14% | -19% | 2406 | -23% | -22% | 13% of 3203 | +30573% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 965 | 954 | -0% | -1% | 904 | -20% | -4% | 740 | -17% | -5% | 15% of 954 | +100877% |
| pass | 2279 | 2245 | -13% | -9% | 2084 | -11% | -28% | 1666 | -26% | -35% | 12% of 2249 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1637 | 1601 | -13% | -50% | 1466 | -18% | -60% | 1067 | -40% | -64% | 15% of 1602 | +126% |
| yes | 1607 | 1598 | -6% | -0% | 1522 | -10% | -2% | 1339 | -9% | -1% | 10% of 1601 | +59900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1651 | 1615 | -10% | -46% | 1478 | -17% | -58% | 1068 | -38% | -62% | 17% of 1619 | +124% |
| yes | 1593 | 1584 | -8% | -0% | 1510 | -11% | -2% | 1338 | -11% | -2% | 9% of 1584 | +60376% |
