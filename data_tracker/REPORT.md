# Coin tracker

Updated 2026-12-02 15:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2839 (each once, at first sight)
- Scam filter: 1971 pass, 868 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 362 | 349 | -16% | -28% | 318 | -42% | -56% | 213 | -52% | -68% | 32% of 352 | +62% |
| jup_trend | 1469 | 1458 | -7% | -0% | 1424 | -10% | -2% | 1162 | -10% | -1% | 7% of 1458 | +64019% |
| soltracker | 1095 | 1067 | -14% | -47% | 972 | -5% | -58% | 695 | -39% | -62% | 12% of 1067 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2839 | 2791 | -10% | -3% | 2639 | -11% | -12% | 2017 | -23% | -17% | 11% of 2794 | +34600% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 868 | 851 | -4% | -0% | 802 | -16% | -3% | 650 | -18% | -4% | 14% of 851 | +113687% |
| pass | 1971 | 1940 | -12% | -6% | 1837 | -8% | -20% | 1367 | -25% | -28% | 10% of 1943 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1358 | 1324 | -15% | -48% | 1206 | -14% | -60% | 852 | -42% | -64% | 14% of 1325 | +121% |
| yes | 1481 | 1467 | -5% | -0% | 1433 | -8% | -1% | 1165 | -8% | -1% | 9% of 1469 | +63617% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1370 | 1333 | -13% | -44% | 1215 | -12% | -57% | 855 | -40% | -62% | 16% of 1336 | +121% |
| yes | 1469 | 1458 | -7% | -0% | 1424 | -10% | -2% | 1162 | -10% | -1% | 7% of 1458 | +64019% |
