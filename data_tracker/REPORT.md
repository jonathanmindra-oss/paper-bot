# Coin tracker

Updated 2026-12-02 13:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2766 (each once, at first sight)
- Scam filter: 1921 pass, 845 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 344 | 334 | -16% | -27% | 311 | -42% | -56% | 202 | -52% | -68% | 32% of 336 | +62% |
| jup_trend | 1451 | 1445 | -7% | -0% | 1411 | -10% | -2% | 1113 | -9% | -0% | 7% of 1445 | +64608% |
| soltracker | 1052 | 1021 | -14% | -46% | 941 | -33% | -58% | 657 | -38% | -63% | 12% of 1021 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2766 | 2721 | -10% | -3% | 2589 | -20% | -11% | 1925 | -22% | -15% | 11% of 2723 | +35254% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 845 | 832 | -3% | -0% | 789 | -16% | -2% | 633 | -18% | -3% | 14% of 832 | +115558% |
| pass | 1921 | 1889 | -12% | -6% | 1800 | -22% | -19% | 1292 | -24% | -27% | 10% of 1891 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1303 | 1266 | -16% | -48% | 1170 | -36% | -60% | 808 | -43% | -65% | 15% of 1267 | +95% |
| yes | 1463 | 1455 | -4% | -0% | 1419 | -7% | -1% | 1117 | -7% | -0% | 8% of 1456 | +64244% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1315 | 1276 | -13% | -43% | 1178 | -33% | -57% | 812 | -41% | -63% | 16% of 1278 | +95% |
| yes | 1451 | 1445 | -7% | -0% | 1411 | -10% | -2% | 1113 | -9% | -0% | 7% of 1445 | +64608% |
