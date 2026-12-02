# Coin tracker

Updated 2026-12-02 15:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2817 (each once, at first sight)
- Scam filter: 1959 pass, 858 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 357 | 348 | -16% | -27% | 318 | -42% | -56% | 211 | -52% | -68% | 32% of 351 | +62% |
| jup_trend | 1466 | 1457 | -7% | -0% | 1423 | -10% | -2% | 1158 | -10% | -1% | 7% of 1457 | +64064% |
| soltracker | 1079 | 1067 | -14% | -47% | 972 | -5% | -58% | 684 | -38% | -62% | 12% of 1067 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2817 | 2789 | -10% | -3% | 2638 | -11% | -12% | 2001 | -23% | -17% | 11% of 2792 | +34613% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 858 | 851 | -4% | -0% | 802 | -16% | -3% | 645 | -18% | -4% | 14% of 851 | +113687% |
| pass | 1959 | 1938 | -12% | -6% | 1836 | -8% | -20% | 1356 | -25% | -28% | 10% of 1941 | +72% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1340 | 1323 | -15% | -48% | 1206 | -14% | -60% | 841 | -42% | -64% | 14% of 1324 | +121% |
| yes | 1477 | 1466 | -5% | -0% | 1432 | -8% | -1% | 1160 | -8% | -1% | 9% of 1468 | +63661% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1351 | 1332 | -13% | -44% | 1215 | -12% | -57% | 843 | -40% | -63% | 16% of 1335 | +121% |
| yes | 1466 | 1457 | -7% | -0% | 1423 | -10% | -2% | 1158 | -10% | -1% | 7% of 1457 | +64064% |
