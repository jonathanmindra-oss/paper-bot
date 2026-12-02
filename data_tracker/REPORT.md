# Coin tracker

Updated 2026-12-02 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2557 (each once, at first sight)
- Scam filter: 1776 pass, 781 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 311 | 301 | -22% | -30% | 273 | -41% | -54% | 149 | -51% | -68% | 30% of 303 | +60% |
| jup_trend | 1397 | 1393 | -7% | -0% | 1310 | -9% | -2% | 1024 | -9% | -0% | 6% of 1393 | +69586% |
| soltracker | 922 | 918 | -13% | -46% | 828 | -35% | -59% | 561 | -41% | -62% | 12% of 918 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2557 | 2540 | -10% | -3% | 2346 | -21% | -10% | 1697 | -22% | -12% | 11% of 2542 | +38887% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 781 | 777 | -2% | -0% | 726 | -16% | -2% | 562 | -17% | -2% | 13% of 777 | +125563% |
| pass | 1776 | 1763 | -14% | -6% | 1620 | -23% | -19% | 1135 | -25% | -24% | 9% of 1765 | +43% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1151 | 1143 | -17% | -48% | 1036 | -38% | -60% | 674 | -45% | -64% | 14% of 1144 | +69% |
| yes | 1406 | 1397 | -5% | -0% | 1310 | -7% | -1% | 1023 | -7% | -0% | 8% of 1398 | +69586% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1160 | 1147 | -14% | -43% | 1036 | -35% | -58% | 673 | -43% | -62% | 16% of 1149 | +68% |
| yes | 1397 | 1393 | -7% | -0% | 1310 | -9% | -2% | 1024 | -9% | -0% | 6% of 1393 | +69586% |
