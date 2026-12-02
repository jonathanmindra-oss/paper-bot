# Coin tracker

Updated 2026-12-02 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3005 (each once, at first sight)
- Scam filter: 2097 pass, 908 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 392 | 385 | -4% | -30% | 346 | -42% | -56% | 246 | -47% | -66% | 33% of 389 | +70% |
| jup_trend | 1513 | 1501 | -7% | -0% | 1454 | -10% | -2% | 1227 | -12% | -1% | 8% of 1501 | +62699% |
| soltracker | 1192 | 1166 | -9% | -47% | 1063 | -9% | -58% | 764 | -38% | -62% | 12% of 1166 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3005 | 2962 | -8% | -4% | 2781 | -12% | -14% | 2178 | -24% | -19% | 12% of 2966 | +32838% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 908 | 897 | +1% | -1% | 849 | -18% | -3% | 691 | -17% | -5% | 15% of 897 | +107397% |
| pass | 2097 | 2065 | -12% | -8% | 1932 | -10% | -23% | 1487 | -26% | -31% | 11% of 2069 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1479 | 1446 | -11% | -49% | 1317 | -17% | -60% | 950 | -41% | -64% | 14% of 1447 | +120% |
| yes | 1526 | 1516 | -6% | -0% | 1464 | -8% | -1% | 1228 | -10% | -1% | 10% of 1519 | +62271% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1492 | 1461 | -9% | -44% | 1327 | -14% | -57% | 951 | -39% | -62% | 16% of 1465 | +120% |
| yes | 1513 | 1501 | -7% | -0% | 1454 | -10% | -2% | 1227 | -12% | -1% | 8% of 1501 | +62699% |
