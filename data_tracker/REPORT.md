# Coin tracker

Updated 2026-12-02 14:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2810 (each once, at first sight)
- Scam filter: 1957 pass, 853 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 353 | 346 | -15% | -27% | 316 | -42% | -56% | 208 | -52% | -68% | 32% of 348 | +62% |
| jup_trend | 1463 | 1454 | -7% | -0% | 1419 | -10% | -2% | 1152 | -9% | -1% | 7% of 1454 | +64244% |
| soltracker | 1079 | 1063 | -14% | -47% | 963 | -5% | -58% | 672 | -39% | -62% | 12% of 1063 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2810 | 2781 | -10% | -3% | 2623 | -10% | -12% | 1981 | -22% | -16% | 11% of 2783 | +34811% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 853 | 849 | -4% | -0% | 798 | -16% | -3% | 640 | -18% | -4% | 14% of 849 | +114256% |
| pass | 1957 | 1932 | -12% | -6% | 1825 | -8% | -20% | 1341 | -25% | -27% | 10% of 1934 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1338 | 1317 | -15% | -48% | 1195 | -14% | -60% | 827 | -43% | -64% | 14% of 1318 | +122% |
| yes | 1472 | 1464 | -5% | -0% | 1428 | -8% | -1% | 1154 | -8% | -1% | 9% of 1465 | +63840% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1347 | 1327 | -13% | -43% | 1204 | -11% | -57% | 829 | -41% | -63% | 16% of 1329 | +121% |
| yes | 1463 | 1454 | -7% | -0% | 1419 | -10% | -2% | 1152 | -9% | -1% | 7% of 1454 | +64244% |
