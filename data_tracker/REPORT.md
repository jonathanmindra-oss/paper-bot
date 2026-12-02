# Coin tracker

Updated 2026-12-02 00:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2390 (each once, at first sight)
- Scam filter: 1656 pass, 734 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 278 | 273 | -20% | -25% | 236 | -42% | -51% | 132 | -50% | -68% | 29% of 275 | +58% |
| jup_trend | 1333 | 1310 | -7% | -0% | 1216 | -11% | -1% | 953 | -7% | -0% | 6% of 1310 | +74956% |
| soltracker | 845 | 828 | -20% | -46% | 750 | -34% | -59% | 485 | -38% | -61% | 12% of 828 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2390 | 2346 | -12% | -2% | 2143 | -21% | -8% | 1535 | -20% | -9% | 10% of 2348 | +42562% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 734 | 726 | -5% | -0% | 683 | -15% | -2% | 514 | -15% | -2% | 12% of 726 | +133465% |
| pass | 1656 | 1620 | -16% | -6% | 1460 | -24% | -15% | 1021 | -22% | -18% | 9% of 1622 | +37% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1054 | 1036 | -23% | -48% | 926 | -37% | -60% | 577 | -42% | -63% | 14% of 1037 | +71% |
| yes | 1336 | 1310 | -4% | -0% | 1217 | -9% | -1% | 958 | -7% | -0% | 7% of 1311 | +74893% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1057 | 1036 | -19% | -43% | 927 | -35% | -58% | 582 | -40% | -61% | 15% of 1038 | +69% |
| yes | 1333 | 1310 | -7% | -0% | 1216 | -11% | -1% | 953 | -7% | -0% | 6% of 1310 | +74956% |
