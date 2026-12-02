# Coin tracker

Updated 2026-12-02 17:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2924 (each once, at first sight)
- Scam filter: 2036 pass, 888 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 383 | 365 | -3% | -30% | 327 | -42% | -55% | 227 | -51% | -68% | 33% of 369 | +60% |
| jup_trend | 1490 | 1485 | -8% | -0% | 1438 | -10% | -2% | 1194 | -11% | -1% | 8% of 1485 | +63396% |
| soltracker | 1140 | 1119 | -9% | -47% | 1011 | -7% | -58% | 729 | -39% | -62% | 12% of 1119 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2924 | 2881 | -9% | -3% | 2699 | -11% | -13% | 2093 | -24% | -18% | 12% of 2885 | +33832% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 888 | 879 | +2% | -1% | 823 | -17% | -3% | 670 | -19% | -4% | 15% of 879 | +110788% |
| pass | 2036 | 2002 | -13% | -7% | 1876 | -9% | -21% | 1423 | -26% | -29% | 11% of 2006 | +71% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1418 | 1386 | -12% | -48% | 1253 | -15% | -60% | 898 | -43% | -64% | 14% of 1387 | +119% |
| yes | 1506 | 1495 | -5% | -0% | 1446 | -8% | -1% | 1195 | -9% | -1% | 10% of 1498 | +63045% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1434 | 1396 | -10% | -44% | 1261 | -13% | -57% | 899 | -41% | -62% | 16% of 1400 | +118% |
| yes | 1490 | 1485 | -8% | -0% | 1438 | -10% | -2% | 1194 | -11% | -1% | 8% of 1485 | +63396% |
