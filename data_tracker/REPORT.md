# Coin tracker

Updated 2026-12-02 07:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2592 (each once, at first sight)
- Scam filter: 1803 pass, 789 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 313 | 310 | -22% | -29% | 279 | -42% | -55% | 161 | -50% | -67% | 30% of 312 | +60% |
| jup_trend | 1412 | 1404 | -7% | -0% | 1341 | -9% | -2% | 1059 | -9% | -0% | 6% of 1404 | +67978% |
| soltracker | 941 | 928 | -13% | -46% | 873 | -35% | -59% | 582 | -36% | -62% | 12% of 928 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2592 | 2568 | -10% | -3% | 2425 | -21% | -11% | 1765 | -20% | -12% | 11% of 2570 | +37627% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 789 | 784 | -2% | -0% | 744 | -16% | -2% | 582 | -17% | -2% | 13% of 784 | +122538% |
| pass | 1803 | 1784 | -14% | -6% | 1681 | -23% | -19% | 1183 | -22% | -23% | 10% of 1786 | +45% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1172 | 1157 | -17% | -48% | 1082 | -38% | -60% | 709 | -40% | -64% | 15% of 1158 | +80% |
| yes | 1420 | 1411 | -5% | -0% | 1343 | -7% | -1% | 1056 | -7% | -0% | 8% of 1412 | +67877% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1180 | 1164 | -14% | -43% | 1084 | -35% | -58% | 706 | -38% | -62% | 16% of 1166 | +79% |
| yes | 1412 | 1404 | -7% | -0% | 1341 | -9% | -2% | 1059 | -9% | -0% | 6% of 1404 | +67978% |
