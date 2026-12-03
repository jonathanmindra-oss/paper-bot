# Coin tracker

Updated 2026-12-03 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3279 (each once, at first sight)
- Scam filter: 2303 pass, 976 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 454 | 441 | -2% | -29% | 391 | -45% | -62% | 286 | -45% | -68% | 32% of 445 | +91% |
| jup_trend | 1599 | 1592 | -8% | -0% | 1523 | -11% | -2% | 1355 | -12% | -2% | 9% of 1592 | +59861% |
| soltracker | 1328 | 1308 | -12% | -50% | 1205 | -12% | -59% | 882 | -38% | -62% | 12% of 1308 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3279 | 3239 | -9% | -5% | 3027 | -14% | -19% | 2452 | -23% | -23% | 13% of 3243 | +30180% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 976 | 965 | -1% | -1% | 913 | -21% | -4% | 749 | -17% | -5% | 15% of 965 | +99883% |
| pass | 2303 | 2274 | -13% | -10% | 2114 | -12% | -29% | 1703 | -26% | -35% | 12% of 2278 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1665 | 1635 | -12% | -50% | 1495 | -19% | -60% | 1098 | -41% | -64% | 15% of 1636 | +125% |
| yes | 1614 | 1604 | -6% | -0% | 1532 | -10% | -2% | 1354 | -9% | -1% | 11% of 1607 | +59509% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1680 | 1647 | -10% | -46% | 1504 | -18% | -58% | 1097 | -38% | -62% | 16% of 1651 | +124% |
| yes | 1599 | 1592 | -8% | -0% | 1523 | -11% | -2% | 1355 | -12% | -2% | 9% of 1592 | +59861% |
