# Coin tracker

Updated 2026-12-02 20:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3052 (each once, at first sight)
- Scam filter: 2132 pass, 920 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 397 | 390 | -4% | -30% | 350 | -43% | -56% | 254 | -44% | -66% | 33% of 394 | +71% |
| jup_trend | 1528 | 1515 | -8% | -0% | 1464 | -11% | -2% | 1244 | -12% | -1% | 8% of 1515 | +62270% |
| soltracker | 1219 | 1192 | -9% | -48% | 1079 | -10% | -58% | 783 | -37% | -62% | 12% of 1192 | +129% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3052 | 3005 | -8% | -4% | 2808 | -13% | -15% | 2221 | -23% | -20% | 12% of 3009 | +32523% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 920 | 908 | +2% | -1% | 854 | -18% | -3% | 701 | -16% | -5% | 15% of 908 | +106768% |
| pass | 2132 | 2097 | -13% | -8% | 1954 | -10% | -23% | 1520 | -26% | -33% | 11% of 2101 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1513 | 1480 | -11% | -49% | 1337 | -17% | -60% | 976 | -39% | -64% | 15% of 1481 | +119% |
| yes | 1539 | 1525 | -6% | -0% | 1471 | -9% | -1% | 1245 | -10% | -1% | 10% of 1528 | +61974% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1524 | 1490 | -9% | -45% | 1344 | -15% | -57% | 977 | -37% | -61% | 17% of 1494 | +119% |
| yes | 1528 | 1515 | -8% | -0% | 1464 | -11% | -2% | 1244 | -12% | -1% | 8% of 1515 | +62270% |
