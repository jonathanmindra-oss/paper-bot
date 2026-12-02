# Coin tracker

Updated 2026-12-02 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2815 (each once, at first sight)
- Scam filter: 1958 pass, 857 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 357 | 347 | -16% | -27% | 318 | -42% | -56% | 211 | -52% | -68% | 32% of 350 | +62% |
| jup_trend | 1464 | 1456 | -7% | -0% | 1421 | -10% | -2% | 1158 | -10% | -1% | 7% of 1456 | +64154% |
| soltracker | 1079 | 1063 | -14% | -47% | 972 | -5% | -58% | 684 | -38% | -62% | 12% of 1063 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2815 | 2784 | -10% | -3% | 2636 | -11% | -12% | 2001 | -23% | -17% | 11% of 2787 | +34639% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 857 | 850 | -4% | -0% | 801 | -16% | -3% | 645 | -18% | -4% | 14% of 850 | +113829% |
| pass | 1958 | 1934 | -12% | -6% | 1835 | -8% | -20% | 1356 | -25% | -28% | 10% of 1937 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1340 | 1319 | -15% | -48% | 1206 | -14% | -60% | 841 | -42% | -64% | 14% of 1320 | +121% |
| yes | 1475 | 1465 | -5% | -0% | 1430 | -8% | -1% | 1160 | -8% | -1% | 9% of 1467 | +63750% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1351 | 1328 | -13% | -43% | 1215 | -12% | -57% | 843 | -40% | -63% | 16% of 1331 | +121% |
| yes | 1464 | 1456 | -7% | -0% | 1421 | -10% | -2% | 1158 | -10% | -1% | 7% of 1456 | +64154% |
