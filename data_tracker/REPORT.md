# Coin tracker

Updated 2026-12-02 05:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2566 (each once, at first sight)
- Scam filter: 1785 pass, 781 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 312 | 302 | -22% | -29% | 273 | -41% | -54% | 150 | -50% | -68% | 30% of 304 | +60% |
| jup_trend | 1400 | 1394 | -7% | -0% | 1316 | -9% | -2% | 1026 | -9% | -0% | 6% of 1394 | +69269% |
| soltracker | 928 | 918 | -13% | -46% | 833 | -35% | -59% | 561 | -41% | -62% | 12% of 918 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2566 | 2542 | -10% | -3% | 2357 | -21% | -10% | 1700 | -22% | -12% | 11% of 2544 | +38706% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 781 | 777 | -2% | -0% | 728 | -16% | -2% | 563 | -17% | -2% | 13% of 777 | +125218% |
| pass | 1785 | 1765 | -14% | -6% | 1629 | -23% | -19% | 1137 | -25% | -23% | 9% of 1767 | +43% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1158 | 1143 | -17% | -48% | 1042 | -38% | -60% | 674 | -45% | -64% | 14% of 1144 | +69% |
| yes | 1408 | 1399 | -5% | -0% | 1315 | -7% | -1% | 1026 | -7% | -0% | 8% of 1400 | +69321% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1166 | 1148 | -14% | -43% | 1041 | -35% | -58% | 674 | -43% | -62% | 16% of 1150 | +68% |
| yes | 1400 | 1394 | -7% | -0% | 1316 | -9% | -2% | 1026 | -9% | -0% | 6% of 1394 | +69269% |
