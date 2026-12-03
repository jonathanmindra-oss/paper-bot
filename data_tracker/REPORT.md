# Coin tracker

Updated 2026-12-03 01:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3243 (each once, at first sight)
- Scam filter: 2278 pass, 965 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 445 | 432 | -1% | -29% | 386 | -45% | -62% | 278 | -44% | -67% | 32% of 436 | +92% |
| jup_trend | 1592 | 1583 | -8% | -0% | 1509 | -11% | -2% | 1336 | -11% | -2% | 8% of 1583 | +60416% |
| soltracker | 1308 | 1280 | -12% | -49% | 1181 | -12% | -59% | 857 | -38% | -62% | 12% of 1280 | +136% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3243 | 3196 | -9% | -5% | 2986 | -14% | -19% | 2404 | -23% | -22% | 13% of 3200 | +30593% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 965 | 954 | -0% | -1% | 904 | -20% | -4% | 739 | -17% | -5% | 15% of 954 | +100877% |
| pass | 2278 | 2242 | -13% | -9% | 2082 | -11% | -28% | 1665 | -26% | -35% | 12% of 2246 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1636 | 1599 | -12% | -50% | 1464 | -18% | -60% | 1067 | -40% | -64% | 15% of 1600 | +126% |
| yes | 1607 | 1597 | -6% | -0% | 1522 | -10% | -2% | 1337 | -9% | -1% | 10% of 1600 | +59900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1651 | 1613 | -10% | -46% | 1477 | -17% | -58% | 1068 | -38% | -62% | 17% of 1617 | +124% |
| yes | 1592 | 1583 | -8% | -0% | 1509 | -11% | -2% | 1336 | -11% | -2% | 8% of 1583 | +60416% |
