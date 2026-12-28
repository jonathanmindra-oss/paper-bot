# Coin tracker

Updated 2026-12-28 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19461 (each once, at first sight)
- Scam filter: 13330 pass, 6131 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5074 | 5068 | -18% | -9% | 5028 | -31% | -35% | 4940 | -35% | -51% | 22% of 5068 | +18937% |
| soltracker | 13470 | 13445 | -19% | -51% | 13308 | -33% | -60% | 12952 | -36% | -64% | 16% of 13452 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19461 | 19427 | -18% | -44% | 19256 | -32% | -58% | 18819 | -35% | -63% | 18% of 19438 | +5018% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6131 | 6119 | -14% | -40% | 6066 | -40% | -61% | 5887 | -42% | -65% | 23% of 6123 | +15115% |
| pass | 13330 | 13308 | -20% | -44% | 13190 | -28% | -56% | 12932 | -32% | -61% | 16% of 13315 | +373% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15061 | 15034 | -20% | -51% | 14888 | -34% | -61% | 14510 | -38% | -65% | 17% of 15042 | +100% |
| yes | 4400 | 4393 | -11% | -2% | 4368 | -23% | -10% | 4309 | -28% | -19% | 24% of 4396 | +21784% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14361 | 14333 | -18% | -49% | 14202 | -32% | -59% | 13853 | -35% | -63% | 17% of 14344 | +100% |
| yes | 5074 | 5068 | -18% | -9% | 5028 | -31% | -35% | 4940 | -35% | -51% | 22% of 5068 | +18937% |
