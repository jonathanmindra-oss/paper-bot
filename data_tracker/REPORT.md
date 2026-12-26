# Coin tracker

Updated 2026-12-26 23:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18262 (each once, at first sight)
- Scam filter: 12580 pass, 5682 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4829 | 4822 | -17% | -7% | 4792 | -30% | -31% | 4718 | -34% | -47% | 22% of 4822 | +19077% |
| soltracker | 12493 | 12463 | -19% | -51% | 12343 | -32% | -60% | 11997 | -35% | -64% | 16% of 12470 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18262 | 18221 | -18% | -43% | 18074 | -31% | -57% | 17662 | -34% | -62% | 18% of 18232 | +5132% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5682 | 5670 | -13% | -39% | 5619 | -39% | -61% | 5471 | -41% | -65% | 23% of 5674 | +16311% |
| pass | 12580 | 12551 | -20% | -44% | 12455 | -27% | -56% | 12191 | -31% | -61% | 16% of 12558 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14020 | 13985 | -20% | -51% | 13853 | -34% | -61% | 13492 | -37% | -65% | 17% of 13993 | +102% |
| yes | 4242 | 4236 | -11% | -2% | 4221 | -23% | -9% | 4170 | -27% | -19% | 23% of 4239 | +21643% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13407 | 13373 | -18% | -49% | 13256 | -32% | -59% | 12918 | -35% | -63% | 17% of 13384 | +102% |
| yes | 4829 | 4822 | -17% | -7% | 4792 | -30% | -31% | 4718 | -34% | -47% | 22% of 4822 | +19077% |
