# Coin tracker

Updated 2026-12-02 20:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3050 (each once, at first sight)
- Scam filter: 2131 pass, 919 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 396 | 388 | -4% | -31% | 349 | -43% | -56% | 254 | -44% | -66% | 33% of 392 | +70% |
| jup_trend | 1527 | 1513 | -8% | -0% | 1461 | -11% | -2% | 1243 | -12% | -1% | 8% of 1513 | +62398% |
| soltracker | 1219 | 1192 | -9% | -48% | 1067 | -9% | -58% | 783 | -37% | -62% | 12% of 1192 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3050 | 3001 | -8% | -4% | 2794 | -13% | -15% | 2220 | -23% | -20% | 12% of 3005 | +32685% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 919 | 908 | +2% | -1% | 851 | -18% | -3% | 700 | -16% | -5% | 15% of 908 | +107145% |
| pass | 2131 | 2093 | -13% | -8% | 1943 | -10% | -23% | 1520 | -26% | -33% | 11% of 2097 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1513 | 1478 | -11% | -49% | 1325 | -17% | -60% | 976 | -39% | -64% | 14% of 1479 | +120% |
| yes | 1537 | 1523 | -6% | -0% | 1469 | -9% | -1% | 1244 | -10% | -1% | 10% of 1526 | +62059% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1523 | 1488 | -9% | -45% | 1333 | -15% | -57% | 977 | -37% | -61% | 16% of 1492 | +119% |
| yes | 1527 | 1513 | -8% | -0% | 1461 | -11% | -2% | 1243 | -12% | -1% | 8% of 1513 | +62398% |
