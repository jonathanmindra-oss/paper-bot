# Coin tracker

Updated 2026-12-24 21:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17024 (each once, at first sight)
- Scam filter: 11793 pass, 5231 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4586 | 4582 | -17% | -6% | 4552 | -29% | -26% | 4457 | -33% | -41% | 21% of 4582 | +20078% |
| soltracker | 11481 | 11445 | -18% | -51% | 11305 | -31% | -60% | 10938 | -34% | -64% | 16% of 11452 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17024 | 16980 | -17% | -42% | 16810 | -30% | -57% | 16353 | -33% | -62% | 18% of 16991 | +5512% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5231 | 5212 | -13% | -38% | 5140 | -38% | -60% | 4963 | -40% | -65% | 23% of 5216 | +17821% |
| pass | 11793 | 11768 | -19% | -43% | 11670 | -26% | -56% | 11390 | -30% | -61% | 16% of 11775 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12945 | 12908 | -19% | -51% | 12757 | -32% | -61% | 12363 | -35% | -65% | 17% of 12916 | +104% |
| yes | 4079 | 4072 | -10% | -2% | 4053 | -23% | -8% | 3990 | -26% | -17% | 23% of 4075 | +22537% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12412 | 12372 | -17% | -49% | 12232 | -30% | -59% | 11870 | -33% | -63% | 17% of 12383 | +104% |
| yes | 4586 | 4582 | -17% | -6% | 4552 | -29% | -26% | 4457 | -33% | -41% | 21% of 4582 | +20078% |
