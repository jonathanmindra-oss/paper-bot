# Coin tracker

Updated 2026-12-02 17:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2937 (each once, at first sight)
- Scam filter: 2048 pass, 889 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 384 | 369 | -4% | -30% | 327 | -42% | -55% | 229 | -51% | -68% | 33% of 373 | +60% |
| jup_trend | 1491 | 1488 | -7% | -0% | 1440 | -10% | -2% | 1198 | -11% | -1% | 8% of 1488 | +63308% |
| soltracker | 1151 | 1133 | -9% | -47% | 1011 | -7% | -58% | 740 | -38% | -62% | 12% of 1133 | +132% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2937 | 2901 | -8% | -3% | 2701 | -11% | -13% | 2108 | -23% | -18% | 12% of 2905 | +33807% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 889 | 882 | +2% | -1% | 824 | -17% | -3% | 673 | -18% | -4% | 15% of 882 | +110653% |
| pass | 2048 | 2019 | -13% | -7% | 1877 | -9% | -21% | 1435 | -26% | -30% | 11% of 2023 | +71% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1430 | 1403 | -11% | -48% | 1253 | -15% | -60% | 909 | -42% | -64% | 14% of 1404 | +119% |
| yes | 1507 | 1498 | -5% | -0% | 1448 | -8% | -1% | 1199 | -9% | -1% | 10% of 1501 | +62958% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1446 | 1413 | -10% | -44% | 1261 | -13% | -57% | 910 | -40% | -62% | 16% of 1417 | +118% |
| yes | 1491 | 1488 | -7% | -0% | 1440 | -10% | -2% | 1198 | -11% | -1% | 8% of 1488 | +63308% |
