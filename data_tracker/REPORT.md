# Coin tracker

Updated 2026-12-24 23:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17079 (each once, at first sight)
- Scam filter: 11831 pass, 5248 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4602 | 4594 | -17% | -6% | 4562 | -29% | -27% | 4476 | -33% | -41% | 21% of 4594 | +20035% |
| soltracker | 11520 | 11501 | -18% | -51% | 11363 | -31% | -60% | 10994 | -34% | -64% | 16% of 11508 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17079 | 17048 | -17% | -42% | 16878 | -30% | -57% | 16428 | -33% | -62% | 18% of 17059 | +5490% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5248 | 5237 | -13% | -38% | 5173 | -39% | -60% | 4986 | -40% | -65% | 23% of 5241 | +17708% |
| pass | 11831 | 11811 | -19% | -43% | 11705 | -26% | -56% | 11442 | -30% | -61% | 16% of 11818 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12992 | 12969 | -19% | -51% | 12817 | -32% | -61% | 12423 | -35% | -65% | 17% of 12977 | +104% |
| yes | 4087 | 4079 | -10% | -2% | 4061 | -23% | -8% | 4005 | -26% | -17% | 23% of 4082 | +22492% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12451 | 12428 | -17% | -49% | 12290 | -30% | -59% | 11926 | -33% | -63% | 17% of 12439 | +104% |
| yes | 4602 | 4594 | -17% | -6% | 4562 | -29% | -27% | 4476 | -33% | -41% | 21% of 4594 | +20035% |
