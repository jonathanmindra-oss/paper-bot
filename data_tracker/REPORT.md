# Coin tracker

Updated 2026-12-25 01:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17121 (each once, at first sight)
- Scam filter: 11861 pass, 5260 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4613 | 4607 | -17% | -6% | 4573 | -29% | -27% | 4496 | -33% | -42% | 21% of 4607 | +19987% |
| soltracker | 11552 | 11526 | -18% | -51% | 11420 | -31% | -60% | 11060 | -34% | -64% | 16% of 11533 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17121 | 17085 | -17% | -42% | 16946 | -30% | -57% | 16512 | -33% | -62% | 18% of 17096 | +5468% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5260 | 5250 | -13% | -38% | 5198 | -39% | -60% | 5021 | -40% | -65% | 23% of 5254 | +17624% |
| pass | 11861 | 11835 | -19% | -43% | 11748 | -26% | -56% | 11491 | -30% | -61% | 16% of 11842 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13026 | 12998 | -19% | -51% | 12879 | -33% | -61% | 12496 | -35% | -65% | 17% of 13006 | +104% |
| yes | 4095 | 4087 | -10% | -2% | 4067 | -23% | -8% | 4016 | -26% | -17% | 23% of 4090 | +22459% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12482 | 12452 | -17% | -49% | 12347 | -30% | -59% | 11990 | -33% | -63% | 17% of 12463 | +104% |
| yes | 4613 | 4607 | -17% | -6% | 4573 | -29% | -27% | 4496 | -33% | -42% | 21% of 4607 | +19987% |
