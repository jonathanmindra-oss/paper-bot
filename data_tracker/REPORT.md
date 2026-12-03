# Coin tracker

Updated 2026-12-03 01:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3261 (each once, at first sight)
- Scam filter: 2290 pass, 971 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 448 | 436 | -2% | -29% | 388 | -45% | -62% | 281 | -44% | -67% | 32% of 440 | +91% |
| jup_trend | 1596 | 1587 | -8% | -0% | 1513 | -11% | -2% | 1345 | -12% | -2% | 9% of 1587 | +60257% |
| soltracker | 1319 | 1297 | -11% | -50% | 1192 | -12% | -59% | 873 | -38% | -62% | 12% of 1297 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3261 | 3220 | -9% | -5% | 3001 | -14% | -19% | 2430 | -23% | -23% | 13% of 3224 | +30441% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 971 | 961 | -1% | -1% | 908 | -20% | -4% | 744 | -17% | -5% | 15% of 961 | +100432% |
| pass | 2290 | 2259 | -13% | -9% | 2093 | -12% | -29% | 1686 | -26% | -35% | 12% of 2263 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1651 | 1621 | -12% | -50% | 1478 | -19% | -60% | 1084 | -41% | -64% | 15% of 1622 | +126% |
| yes | 1610 | 1599 | -6% | -0% | 1523 | -10% | -2% | 1346 | -9% | -1% | 11% of 1602 | +59861% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1665 | 1633 | -10% | -46% | 1488 | -18% | -58% | 1085 | -38% | -62% | 16% of 1637 | +125% |
| yes | 1596 | 1587 | -8% | -0% | 1513 | -11% | -2% | 1345 | -12% | -2% | 9% of 1587 | +60257% |
