# Coin tracker

Updated 2026-12-02 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2603 (each once, at first sight)
- Scam filter: 1811 pass, 792 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 313 | 310 | -22% | -29% | 279 | -42% | -55% | 162 | -50% | -67% | 30% of 312 | +60% |
| jup_trend | 1413 | 1405 | -7% | -0% | 1341 | -9% | -2% | 1062 | -9% | -0% | 6% of 1405 | +67978% |
| soltracker | 951 | 936 | -13% | -46% | 873 | -35% | -59% | 582 | -36% | -62% | 12% of 936 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2603 | 2577 | -10% | -3% | 2425 | -21% | -11% | 1769 | -20% | -12% | 11% of 2579 | +37627% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 792 | 787 | -2% | -0% | 744 | -16% | -2% | 585 | -17% | -2% | 13% of 787 | +122538% |
| pass | 1811 | 1790 | -14% | -6% | 1681 | -23% | -19% | 1184 | -22% | -23% | 10% of 1792 | +45% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1182 | 1165 | -17% | -48% | 1082 | -38% | -60% | 710 | -40% | -64% | 15% of 1166 | +80% |
| yes | 1421 | 1412 | -4% | -0% | 1343 | -7% | -1% | 1059 | -7% | -0% | 8% of 1413 | +67877% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1190 | 1172 | -14% | -43% | 1084 | -35% | -58% | 707 | -38% | -62% | 16% of 1174 | +79% |
| yes | 1413 | 1405 | -7% | -0% | 1341 | -9% | -2% | 1062 | -9% | -0% | 6% of 1405 | +67978% |
