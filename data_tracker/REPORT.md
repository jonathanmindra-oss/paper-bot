# Coin tracker

Updated 2026-12-02 15:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2864 (each once, at first sight)
- Scam filter: 1989 pass, 875 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 365 | 352 | -16% | -27% | 319 | -42% | -55% | 217 | -51% | -68% | 31% of 355 | +62% |
| jup_trend | 1481 | 1464 | -7% | -0% | 1428 | -10% | -2% | 1169 | -10% | -1% | 7% of 1464 | +63839% |
| soltracker | 1105 | 1079 | -14% | -47% | 982 | -6% | -58% | 704 | -39% | -62% | 12% of 1079 | +133% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2864 | 2810 | -10% | -3% | 2654 | -11% | -12% | 2034 | -23% | -18% | 11% of 2813 | +34404% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 875 | 856 | -4% | -0% | 805 | -16% | -3% | 655 | -18% | -4% | 14% of 856 | +113263% |
| pass | 1989 | 1954 | -12% | -6% | 1849 | -8% | -20% | 1379 | -25% | -29% | 10% of 1957 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1372 | 1338 | -15% | -48% | 1218 | -14% | -60% | 863 | -43% | -64% | 14% of 1339 | +120% |
| yes | 1492 | 1472 | -5% | -0% | 1436 | -8% | -1% | 1171 | -8% | -1% | 9% of 1474 | +63484% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1383 | 1346 | -13% | -43% | 1226 | -12% | -57% | 865 | -40% | -62% | 16% of 1349 | +120% |
| yes | 1481 | 1464 | -7% | -0% | 1428 | -10% | -2% | 1169 | -10% | -1% | 7% of 1464 | +63839% |
