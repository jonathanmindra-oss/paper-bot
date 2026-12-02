# Coin tracker

Updated 2026-12-02 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2428 (each once, at first sight)
- Scam filter: 1684 pass, 744 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 281 | 276 | -20% | -25% | 245 | -42% | -50% | 137 | -51% | -68% | 29% of 278 | +58% |
| jup_trend | 1342 | 1329 | -7% | -0% | 1226 | -11% | -1% | 968 | -8% | -0% | 6% of 1329 | +74344% |
| soltracker | 873 | 845 | -15% | -46% | 764 | -34% | -59% | 495 | -39% | -61% | 11% of 845 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2428 | 2384 | -11% | -2% | 2176 | -22% | -9% | 1565 | -20% | -10% | 10% of 2386 | +41917% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 744 | 733 | -1% | -0% | 691 | -16% | -2% | 524 | -15% | -2% | 12% of 733 | +131921% |
| pass | 1684 | 1651 | -15% | -6% | 1485 | -24% | -15% | 1041 | -23% | -19% | 9% of 1653 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1083 | 1053 | -18% | -48% | 949 | -37% | -60% | 591 | -42% | -63% | 14% of 1054 | +70% |
| yes | 1345 | 1331 | -4% | -0% | 1227 | -9% | -1% | 974 | -7% | -0% | 7% of 1332 | +74283% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1086 | 1055 | -15% | -43% | 950 | -35% | -58% | 597 | -40% | -62% | 15% of 1057 | +69% |
| yes | 1342 | 1329 | -7% | -0% | 1226 | -11% | -1% | 968 | -8% | -0% | 6% of 1329 | +74344% |
