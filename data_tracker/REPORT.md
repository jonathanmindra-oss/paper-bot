# Coin tracker

Updated 2026-12-03 01:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3275 (each once, at first sight)
- Scam filter: 2299 pass, 976 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 451 | 440 | -2% | -29% | 390 | -45% | -62% | 283 | -45% | -67% | 32% of 444 | +91% |
| jup_trend | 1598 | 1591 | -8% | -0% | 1516 | -11% | -2% | 1348 | -12% | -2% | 9% of 1591 | +60137% |
| soltracker | 1328 | 1308 | -12% | -50% | 1192 | -12% | -59% | 882 | -38% | -62% | 12% of 1308 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3275 | 3238 | -9% | -5% | 3006 | -14% | -19% | 2444 | -23% | -23% | 13% of 3242 | +30391% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 976 | 965 | -1% | -1% | 908 | -20% | -4% | 746 | -17% | -5% | 15% of 965 | +100432% |
| pass | 2299 | 2273 | -13% | -10% | 2098 | -12% | -29% | 1698 | -26% | -35% | 12% of 2277 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1662 | 1635 | -12% | -50% | 1480 | -19% | -60% | 1096 | -40% | -64% | 15% of 1636 | +126% |
| yes | 1613 | 1603 | -6% | -0% | 1526 | -10% | -2% | 1348 | -9% | -1% | 11% of 1606 | +59743% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1677 | 1647 | -10% | -46% | 1490 | -18% | -58% | 1096 | -38% | -61% | 16% of 1651 | +125% |
| yes | 1598 | 1591 | -8% | -0% | 1516 | -11% | -2% | 1348 | -12% | -2% | 9% of 1591 | +60137% |
