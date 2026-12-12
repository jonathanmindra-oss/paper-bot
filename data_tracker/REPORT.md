# Coin tracker

Updated 2026-12-12 07:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9388 (each once, at first sight)
- Scam filter: 6924 pass, 2464 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3121 | 3113 | -14% | -2% | 3091 | -22% | -8% | 2983 | -26% | -14% | 16% of 3113 | +29528% |
| soltracker | 5233 | 5213 | -17% | -49% | 5128 | -30% | -60% | 4800 | -34% | -64% | 15% of 5216 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9388 | 9356 | -15% | -26% | 9250 | -27% | -52% | 8818 | -31% | -58% | 18% of 9363 | +9931% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2464 | 2457 | -7% | -6% | 2435 | -34% | -50% | 2322 | -35% | -58% | 23% of 2458 | +37495% |
| pass | 6924 | 6899 | -18% | -33% | 6815 | -24% | -52% | 6496 | -30% | -57% | 16% of 6905 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6329 | 6304 | -18% | -49% | 6214 | -31% | -60% | 5862 | -35% | -65% | 17% of 6308 | +100% |
| yes | 3059 | 3052 | -8% | -1% | 3036 | -18% | -4% | 2956 | -23% | -9% | 20% of 3055 | +30058% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6241 | 6217 | -16% | -43% | 6133 | -29% | -57% | 5809 | -34% | -62% | 19% of 6224 | +99% |
| yes | 3121 | 3113 | -14% | -2% | 3091 | -22% | -8% | 2983 | -26% | -14% | 16% of 3113 | +29528% |
