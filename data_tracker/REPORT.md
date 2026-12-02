# Coin tracker

Updated 2026-12-02 22:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3114 (each once, at first sight)
- Scam filter: 2181 pass, 933 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 416 | 400 | -4% | -29% | 364 | -44% | -62% | 269 | -44% | -66% | 33% of 404 | +73% |
| jup_trend | 1557 | 1537 | -8% | -0% | 1482 | -11% | -2% | 1268 | -12% | -1% | 8% of 1537 | +61514% |
| soltracker | 1236 | 1219 | -10% | -48% | 1105 | -11% | -59% | 815 | -38% | -62% | 12% of 1219 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3114 | 3063 | -9% | -4% | 2864 | -14% | -16% | 2288 | -23% | -20% | 12% of 3067 | +31888% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 933 | 923 | +1% | -1% | 876 | -19% | -3% | 717 | -17% | -5% | 15% of 923 | +104089% |
| pass | 2181 | 2140 | -13% | -8% | 1988 | -11% | -24% | 1571 | -27% | -33% | 11% of 2144 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1541 | 1515 | -12% | -50% | 1372 | -18% | -60% | 1015 | -40% | -64% | 15% of 1516 | +118% |
| yes | 1573 | 1548 | -6% | -0% | 1492 | -9% | -2% | 1273 | -10% | -1% | 10% of 1551 | +61102% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1557 | 1526 | -10% | -45% | 1382 | -17% | -58% | 1020 | -38% | -62% | 16% of 1530 | +118% |
| yes | 1557 | 1537 | -8% | -0% | 1482 | -11% | -2% | 1268 | -12% | -1% | 8% of 1537 | +61514% |
