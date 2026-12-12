# Coin tracker

Updated 2026-12-12 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9702 (each once, at first sight)
- Scam filter: 7125 pass, 2577 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3191 | 3184 | -14% | -2% | 3153 | -23% | -8% | 3051 | -27% | -14% | 17% of 3184 | +28949% |
| soltracker | 5482 | 5451 | -17% | -50% | 5332 | -31% | -60% | 5030 | -35% | -64% | 15% of 5454 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9702 | 9660 | -15% | -28% | 9511 | -27% | -52% | 9113 | -32% | -58% | 18% of 9667 | +9661% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2577 | 2559 | -7% | -7% | 2503 | -35% | -52% | 2400 | -36% | -59% | 23% of 2560 | +36482% |
| pass | 7125 | 7101 | -18% | -34% | 7008 | -25% | -52% | 6713 | -30% | -58% | 17% of 7107 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6600 | 6566 | -18% | -49% | 6436 | -32% | -60% | 6109 | -36% | -65% | 17% of 6570 | +100% |
| yes | 3102 | 3094 | -8% | -1% | 3075 | -19% | -4% | 3004 | -23% | -9% | 21% of 3097 | +29678% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6485 | 6450 | -15% | -44% | 6332 | -30% | -57% | 6036 | -34% | -62% | 19% of 6457 | +99% |
| yes | 3191 | 3184 | -14% | -2% | 3153 | -23% | -8% | 3051 | -27% | -14% | 17% of 3184 | +28949% |
