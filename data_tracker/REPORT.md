# Coin tracker

Updated 2026-12-03 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3202 (each once, at first sight)
- Scam filter: 2248 pass, 954 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 438 | 425 | -5% | -29% | 383 | -45% | -62% | 274 | -44% | -66% | 33% of 429 | +92% |
| jup_trend | 1583 | 1568 | -8% | -0% | 1496 | -11% | -2% | 1321 | -11% | -2% | 9% of 1568 | +60941% |
| soltracker | 1280 | 1258 | -11% | -49% | 1151 | -11% | -59% | 833 | -38% | -62% | 12% of 1258 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3202 | 3153 | -10% | -5% | 2941 | -14% | -18% | 2363 | -23% | -21% | 13% of 3157 | +31060% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 954 | 941 | +0% | -1% | 893 | -20% | -4% | 729 | -17% | -5% | 15% of 941 | +102117% |
| pass | 2248 | 2212 | -14% | -9% | 2048 | -11% | -27% | 1634 | -26% | -35% | 12% of 2216 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1602 | 1570 | -13% | -50% | 1432 | -18% | -60% | 1042 | -40% | -64% | 15% of 1571 | +125% |
| yes | 1600 | 1583 | -6% | -0% | 1509 | -10% | -2% | 1321 | -9% | -1% | 11% of 1586 | +60416% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1619 | 1585 | -11% | -46% | 1445 | -17% | -58% | 1042 | -38% | -62% | 17% of 1589 | +123% |
| yes | 1583 | 1568 | -8% | -0% | 1496 | -11% | -2% | 1321 | -11% | -2% | 9% of 1568 | +60941% |
