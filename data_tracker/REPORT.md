# Coin tracker

Updated 2026-12-02 12:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2744 (each once, at first sight)
- Scam filter: 1907 pass, 837 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 341 | 327 | -22% | -25% | 310 | -43% | -56% | 196 | -52% | -68% | 32% of 329 | +62% |
| jup_trend | 1447 | 1440 | -7% | -0% | 1408 | -10% | -2% | 1104 | -9% | -0% | 7% of 1440 | +64745% |
| soltracker | 1036 | 1011 | -14% | -47% | 936 | -33% | -58% | 648 | -38% | -62% | 12% of 1011 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2744 | 2701 | -10% | -3% | 2580 | -20% | -11% | 1907 | -22% | -15% | 11% of 2703 | +35377% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 837 | 824 | -3% | -0% | 788 | -16% | -2% | 629 | -18% | -3% | 14% of 824 | +115705% |
| pass | 1907 | 1877 | -13% | -6% | 1792 | -22% | -19% | 1278 | -24% | -27% | 10% of 1879 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1284 | 1253 | -17% | -48% | 1165 | -36% | -60% | 799 | -42% | -64% | 15% of 1254 | +95% |
| yes | 1460 | 1448 | -4% | -0% | 1415 | -8% | -1% | 1108 | -7% | -0% | 8% of 1449 | +64425% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1297 | 1261 | -14% | -43% | 1172 | -33% | -57% | 803 | -40% | -63% | 16% of 1263 | +95% |
| yes | 1447 | 1440 | -7% | -0% | 1408 | -10% | -2% | 1104 | -9% | -0% | 7% of 1440 | +64745% |
