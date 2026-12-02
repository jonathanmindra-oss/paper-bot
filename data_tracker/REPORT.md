# Coin tracker

Updated 2026-12-02 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3172 (each once, at first sight)
- Scam filter: 2224 pass, 948 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 429 | 412 | -4% | -29% | 374 | -45% | -63% | 272 | -44% | -66% | 33% of 416 | +92% |
| jup_trend | 1571 | 1560 | -8% | -0% | 1490 | -11% | -2% | 1299 | -13% | -2% | 8% of 1560 | +61187% |
| soltracker | 1270 | 1245 | -11% | -49% | 1133 | -12% | -59% | 828 | -38% | -62% | 12% of 1245 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3172 | 3122 | -9% | -4% | 2908 | -14% | -17% | 2334 | -24% | -21% | 13% of 3126 | +31410% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 948 | 937 | +0% | -1% | 885 | -20% | -4% | 722 | -17% | -5% | 15% of 937 | +103040% |
| pass | 2224 | 2185 | -13% | -9% | 2023 | -11% | -26% | 1612 | -27% | -35% | 12% of 2189 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1583 | 1549 | -13% | -50% | 1408 | -18% | -60% | 1035 | -40% | -64% | 15% of 1550 | +124% |
| yes | 1589 | 1573 | -6% | -0% | 1500 | -9% | -2% | 1299 | -11% | -1% | 10% of 1576 | +60778% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1601 | 1562 | -10% | -46% | 1418 | -17% | -58% | 1035 | -38% | -62% | 17% of 1566 | +122% |
| yes | 1571 | 1560 | -8% | -0% | 1490 | -11% | -2% | 1299 | -13% | -2% | 8% of 1560 | +61187% |
