# Coin tracker

Updated 2026-12-02 14:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2797 (each once, at first sight)
- Scam filter: 1946 pass, 851 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 352 | 344 | -15% | -26% | 316 | -42% | -56% | 208 | -52% | -68% | 32% of 346 | +62% |
| jup_trend | 1461 | 1454 | -7% | -0% | 1419 | -10% | -2% | 1150 | -9% | -1% | 7% of 1454 | +64244% |
| soltracker | 1067 | 1052 | -14% | -47% | 963 | -5% | -58% | 672 | -39% | -62% | 12% of 1052 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2797 | 2769 | -10% | -3% | 2623 | -10% | -12% | 1979 | -22% | -16% | 11% of 2771 | +34811% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 851 | 845 | -4% | -0% | 798 | -16% | -3% | 639 | -18% | -4% | 14% of 845 | +114256% |
| pass | 1946 | 1924 | -13% | -6% | 1825 | -8% | -20% | 1340 | -25% | -27% | 10% of 1926 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1326 | 1305 | -16% | -48% | 1195 | -14% | -60% | 827 | -43% | -64% | 14% of 1306 | +122% |
| yes | 1471 | 1464 | -5% | -0% | 1428 | -8% | -1% | 1152 | -8% | -1% | 9% of 1465 | +63840% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1336 | 1315 | -13% | -44% | 1204 | -11% | -57% | 829 | -41% | -63% | 16% of 1317 | +121% |
| yes | 1461 | 1454 | -7% | -0% | 1419 | -10% | -2% | 1150 | -9% | -1% | 7% of 1454 | +64244% |
