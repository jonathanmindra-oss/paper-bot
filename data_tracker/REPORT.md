# Coin tracker

Updated 2026-12-03 00:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3222 (each once, at first sight)
- Scam filter: 2261 pass, 961 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 439 | 425 | -5% | -29% | 384 | -45% | -62% | 274 | -44% | -66% | 33% of 429 | +92% |
| jup_trend | 1586 | 1571 | -8% | -0% | 1496 | -11% | -2% | 1324 | -11% | -2% | 9% of 1571 | +60941% |
| soltracker | 1297 | 1270 | -11% | -49% | 1151 | -11% | -59% | 845 | -38% | -62% | 12% of 1270 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3222 | 3168 | -10% | -5% | 2942 | -14% | -18% | 2377 | -23% | -22% | 13% of 3172 | +31049% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 961 | 948 | -0% | -1% | 893 | -20% | -4% | 732 | -17% | -5% | 15% of 948 | +102117% |
| pass | 2261 | 2220 | -14% | -9% | 2049 | -11% | -27% | 1645 | -26% | -35% | 12% of 2224 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1620 | 1582 | -13% | -50% | 1432 | -18% | -60% | 1053 | -41% | -64% | 15% of 1583 | +125% |
| yes | 1602 | 1586 | -6% | -0% | 1510 | -10% | -2% | 1324 | -9% | -1% | 11% of 1589 | +60376% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1636 | 1597 | -11% | -46% | 1446 | -17% | -58% | 1053 | -38% | -62% | 17% of 1601 | +123% |
| yes | 1586 | 1571 | -8% | -0% | 1496 | -11% | -2% | 1324 | -11% | -2% | 9% of 1571 | +60941% |
