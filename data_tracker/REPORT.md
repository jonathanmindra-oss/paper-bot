# Coin tracker

Updated 2026-12-02 13:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2764 (each once, at first sight)
- Scam filter: 1920 pass, 844 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 343 | 331 | -22% | -27% | 311 | -42% | -56% | 202 | -52% | -68% | 32% of 333 | +62% |
| jup_trend | 1450 | 1444 | -7% | -0% | 1411 | -10% | -2% | 1113 | -9% | -0% | 7% of 1444 | +64608% |
| soltracker | 1052 | 1021 | -14% | -46% | 941 | -33% | -58% | 657 | -38% | -63% | 12% of 1021 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2764 | 2717 | -10% | -3% | 2589 | -20% | -11% | 1925 | -22% | -15% | 11% of 2719 | +35254% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 844 | 830 | -3% | -0% | 789 | -16% | -2% | 633 | -18% | -3% | 14% of 830 | +115558% |
| pass | 1920 | 1887 | -14% | -6% | 1800 | -22% | -19% | 1292 | -24% | -27% | 10% of 1889 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1302 | 1265 | -17% | -48% | 1170 | -36% | -60% | 808 | -43% | -65% | 15% of 1266 | +95% |
| yes | 1462 | 1452 | -4% | -0% | 1419 | -7% | -1% | 1117 | -7% | -0% | 8% of 1453 | +64244% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1314 | 1273 | -15% | -43% | 1178 | -33% | -57% | 812 | -41% | -63% | 16% of 1275 | +95% |
| yes | 1450 | 1444 | -7% | -0% | 1411 | -10% | -2% | 1113 | -9% | -0% | 7% of 1444 | +64608% |
