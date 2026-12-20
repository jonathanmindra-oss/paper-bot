# Coin tracker

Updated 2026-12-20 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14493 (each once, at first sight)
- Scam filter: 10203 pass, 4290 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4087 | 4078 | -16% | -4% | 4056 | -28% | -17% | 3994 | -32% | -29% | 20% of 4078 | +22521% |
| soltracker | 9419 | 9380 | -18% | -51% | 9248 | -30% | -60% | 8909 | -34% | -64% | 16% of 9387 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14493 | 14441 | -17% | -39% | 14289 | -29% | -56% | 13890 | -33% | -61% | 18% of 14452 | +6466% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4290 | 4269 | -12% | -31% | 4218 | -37% | -60% | 4079 | -38% | -65% | 23% of 4273 | +21692% |
| pass | 10203 | 10172 | -19% | -41% | 10071 | -26% | -55% | 9811 | -31% | -60% | 16% of 10179 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10752 | 10711 | -20% | -51% | 10568 | -31% | -61% | 10216 | -35% | -65% | 17% of 10719 | +104% |
| yes | 3741 | 3730 | -10% | -1% | 3721 | -22% | -6% | 3674 | -26% | -14% | 22% of 3733 | +24539% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10380 | 10337 | -17% | -48% | 10207 | -29% | -59% | 9870 | -34% | -63% | 18% of 10348 | +104% |
| yes | 4087 | 4078 | -16% | -4% | 4056 | -28% | -17% | 3994 | -32% | -29% | 20% of 4078 | +22521% |
