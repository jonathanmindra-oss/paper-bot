# Coin tracker

Updated 2026-12-02 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3106 (each once, at first sight)
- Scam filter: 2176 pass, 930 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 414 | 396 | -4% | -29% | 361 | -44% | -60% | 266 | -44% | -66% | 34% of 400 | +72% |
| jup_trend | 1550 | 1531 | -8% | -0% | 1476 | -11% | -2% | 1260 | -12% | -1% | 8% of 1531 | +61764% |
| soltracker | 1236 | 1219 | -10% | -48% | 1105 | -11% | -59% | 807 | -37% | -62% | 12% of 1219 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3106 | 3054 | -9% | -4% | 2855 | -13% | -16% | 2270 | -23% | -20% | 12% of 3058 | +31988% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 930 | 921 | +1% | -1% | 874 | -19% | -3% | 711 | -17% | -5% | 15% of 921 | +104327% |
| pass | 2176 | 2133 | -13% | -8% | 1981 | -11% | -24% | 1559 | -26% | -33% | 11% of 2137 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1541 | 1514 | -12% | -49% | 1371 | -18% | -60% | 1005 | -40% | -64% | 15% of 1515 | +118% |
| yes | 1565 | 1540 | -6% | -0% | 1484 | -9% | -2% | 1265 | -10% | -1% | 10% of 1543 | +61432% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1556 | 1523 | -10% | -45% | 1379 | -16% | -58% | 1010 | -38% | -62% | 17% of 1527 | +118% |
| yes | 1550 | 1531 | -8% | -0% | 1476 | -11% | -2% | 1260 | -12% | -1% | 8% of 1531 | +61764% |
