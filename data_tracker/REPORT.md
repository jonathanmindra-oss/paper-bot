# Coin tracker

Updated 2026-12-02 05:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2548 (each once, at first sight)
- Scam filter: 1770 pass, 778 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 308 | 296 | -21% | -28% | 271 | -41% | -52% | 147 | -51% | -68% | 29% of 298 | +61% |
| jup_trend | 1395 | 1382 | -7% | -0% | 1287 | -12% | -1% | 1012 | -9% | -0% | 6% of 1382 | +70822% |
| soltracker | 918 | 915 | -14% | -46% | 828 | -35% | -59% | 556 | -41% | -62% | 12% of 915 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2548 | 2521 | -10% | -3% | 2321 | -22% | -10% | 1679 | -22% | -12% | 10% of 2523 | +39301% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 778 | 768 | -2% | -0% | 721 | -16% | -2% | 558 | -17% | -2% | 13% of 768 | +126434% |
| pass | 1770 | 1753 | -14% | -6% | 1600 | -26% | -18% | 1121 | -25% | -24% | 9% of 1755 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1145 | 1138 | -18% | -48% | 1033 | -38% | -60% | 667 | -44% | -64% | 14% of 1139 | +69% |
| yes | 1403 | 1383 | -4% | -0% | 1288 | -10% | -1% | 1012 | -7% | -0% | 7% of 1384 | +70766% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1153 | 1139 | -14% | -43% | 1034 | -35% | -58% | 667 | -42% | -62% | 15% of 1141 | +68% |
| yes | 1395 | 1382 | -7% | -0% | 1287 | -12% | -1% | 1012 | -9% | -0% | 6% of 1382 | +70822% |
