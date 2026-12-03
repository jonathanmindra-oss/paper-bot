# Coin tracker

Updated 2026-12-03 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3222 (each once, at first sight)
- Scam filter: 2261 pass, 961 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 439 | 425 | -5% | -29% | 384 | -45% | -62% | 275 | -44% | -66% | 33% of 429 | +92% |
| jup_trend | 1586 | 1573 | -8% | -0% | 1498 | -11% | -2% | 1327 | -11% | -2% | 9% of 1573 | +60860% |
| soltracker | 1297 | 1270 | -11% | -49% | 1166 | -11% | -59% | 845 | -38% | -62% | 12% of 1270 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3222 | 3170 | -10% | -5% | 2958 | -14% | -18% | 2381 | -23% | -22% | 13% of 3174 | +30882% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 961 | 948 | -0% | -1% | 896 | -20% | -4% | 732 | -17% | -5% | 15% of 948 | +101775% |
| pass | 2261 | 2222 | -14% | -9% | 2062 | -11% | -28% | 1649 | -26% | -35% | 12% of 2226 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1620 | 1582 | -13% | -50% | 1446 | -18% | -60% | 1053 | -41% | -64% | 15% of 1583 | +125% |
| yes | 1602 | 1588 | -6% | -0% | 1512 | -10% | -2% | 1328 | -9% | -1% | 10% of 1591 | +60296% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1636 | 1597 | -11% | -46% | 1460 | -17% | -58% | 1054 | -38% | -62% | 17% of 1601 | +124% |
| yes | 1586 | 1573 | -8% | -0% | 1498 | -11% | -2% | 1327 | -11% | -2% | 9% of 1573 | +60860% |
