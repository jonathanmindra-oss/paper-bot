# Coin tracker

Updated 2026-12-02 23:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3182 (each once, at first sight)
- Scam filter: 2232 pass, 950 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 433 | 418 | -4% | -29% | 379 | -45% | -62% | 273 | -44% | -66% | 32% of 422 | +92% |
| jup_trend | 1578 | 1563 | -8% | -0% | 1490 | -11% | -2% | 1310 | -11% | -2% | 9% of 1563 | +61187% |
| soltracker | 1270 | 1245 | -11% | -49% | 1140 | -12% | -59% | 828 | -38% | -62% | 12% of 1245 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3182 | 3129 | -9% | -4% | 2920 | -14% | -17% | 2346 | -23% | -21% | 13% of 3133 | +31281% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 950 | 939 | +0% | -1% | 888 | -20% | -4% | 726 | -17% | -5% | 15% of 939 | +102691% |
| pass | 2232 | 2190 | -13% | -9% | 2032 | -11% | -26% | 1620 | -26% | -35% | 12% of 2194 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1586 | 1552 | -13% | -50% | 1417 | -18% | -60% | 1036 | -40% | -64% | 15% of 1553 | +123% |
| yes | 1596 | 1577 | -6% | -0% | 1503 | -10% | -2% | 1310 | -9% | -1% | 11% of 1580 | +60657% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1604 | 1566 | -10% | -46% | 1430 | -17% | -58% | 1036 | -38% | -62% | 17% of 1570 | +121% |
| yes | 1578 | 1563 | -8% | -0% | 1490 | -11% | -2% | 1310 | -11% | -2% | 9% of 1563 | +61187% |
