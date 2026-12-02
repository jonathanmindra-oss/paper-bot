# Coin tracker

Updated 2026-12-02 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2994 (each once, at first sight)
- Scam filter: 2089 pass, 905 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 392 | 384 | -3% | -30% | 344 | -42% | -56% | 244 | -46% | -66% | 33% of 388 | +71% |
| jup_trend | 1512 | 1497 | -7% | -0% | 1453 | -10% | -2% | 1225 | -12% | -1% | 8% of 1497 | +62742% |
| soltracker | 1181 | 1166 | -9% | -47% | 1052 | -9% | -58% | 764 | -38% | -62% | 12% of 1166 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2994 | 2957 | -8% | -4% | 2768 | -12% | -14% | 2174 | -23% | -19% | 12% of 2961 | +32992% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 905 | 896 | +1% | -1% | 845 | -18% | -3% | 690 | -17% | -5% | 15% of 896 | +107905% |
| pass | 2089 | 2061 | -12% | -8% | 1923 | -10% | -23% | 1484 | -26% | -32% | 11% of 2065 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1468 | 1446 | -11% | -49% | 1305 | -17% | -60% | 949 | -41% | -64% | 14% of 1447 | +120% |
| yes | 1526 | 1511 | -6% | -0% | 1463 | -8% | -1% | 1225 | -10% | -1% | 10% of 1514 | +62313% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1482 | 1460 | -9% | -44% | 1315 | -14% | -57% | 949 | -39% | -62% | 16% of 1464 | +120% |
| yes | 1512 | 1497 | -7% | -0% | 1453 | -10% | -2% | 1225 | -12% | -1% | 8% of 1497 | +62742% |
