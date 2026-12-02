# Coin tracker

Updated 2026-12-02 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3130 (each once, at first sight)
- Scam filter: 2192 pass, 938 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 419 | 400 | -4% | -29% | 364 | -44% | -62% | 269 | -44% | -66% | 33% of 404 | +73% |
| jup_trend | 1561 | 1539 | -8% | -0% | 1482 | -11% | -2% | 1269 | -12% | -1% | 8% of 1539 | +61514% |
| soltracker | 1245 | 1224 | -10% | -48% | 1105 | -11% | -59% | 815 | -38% | -62% | 12% of 1224 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3130 | 3070 | -9% | -4% | 2864 | -14% | -16% | 2289 | -23% | -20% | 12% of 3074 | +31888% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 938 | 925 | +1% | -1% | 876 | -19% | -3% | 717 | -17% | -5% | 15% of 925 | +104089% |
| pass | 2192 | 2145 | -13% | -8% | 1988 | -11% | -24% | 1572 | -26% | -33% | 11% of 2149 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1552 | 1520 | -12% | -50% | 1372 | -18% | -60% | 1015 | -40% | -64% | 14% of 1521 | +118% |
| yes | 1578 | 1550 | -6% | -0% | 1492 | -9% | -2% | 1274 | -10% | -1% | 10% of 1553 | +61102% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1569 | 1531 | -10% | -46% | 1382 | -17% | -58% | 1020 | -38% | -62% | 16% of 1535 | +118% |
| yes | 1561 | 1539 | -8% | -0% | 1482 | -11% | -2% | 1269 | -12% | -1% | 8% of 1539 | +61514% |
