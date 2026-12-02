# Coin tracker

Updated 2026-12-02 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3067 (each once, at first sight)
- Scam filter: 2144 pass, 923 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 404 | 390 | -4% | -30% | 353 | -43% | -57% | 259 | -44% | -66% | 33% of 394 | +70% |
| jup_trend | 1537 | 1521 | -8% | -0% | 1464 | -11% | -2% | 1251 | -12% | -1% | 8% of 1521 | +62270% |
| soltracker | 1219 | 1205 | -9% | -48% | 1079 | -10% | -58% | 796 | -37% | -62% | 12% of 1205 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3067 | 3024 | -9% | -4% | 2811 | -13% | -15% | 2243 | -23% | -20% | 12% of 3028 | +32488% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 923 | 912 | +1% | -1% | 857 | -18% | -3% | 706 | -16% | -5% | 15% of 912 | +106395% |
| pass | 2144 | 2112 | -13% | -8% | 1954 | -10% | -23% | 1537 | -26% | -33% | 11% of 2116 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1516 | 1494 | -11% | -49% | 1339 | -17% | -60% | 990 | -40% | -64% | 14% of 1495 | +119% |
| yes | 1551 | 1530 | -6% | -0% | 1472 | -9% | -1% | 1253 | -10% | -1% | 10% of 1533 | +61932% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1530 | 1503 | -10% | -45% | 1347 | -15% | -57% | 992 | -37% | -61% | 16% of 1507 | +119% |
| yes | 1537 | 1521 | -8% | -0% | 1464 | -11% | -2% | 1251 | -12% | -1% | 8% of 1521 | +62270% |
