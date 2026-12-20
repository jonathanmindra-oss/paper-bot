# Coin tracker

Updated 2026-12-20 23:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14510 (each once, at first sight)
- Scam filter: 10214 pass, 4296 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4093 | 4084 | -16% | -4% | 4059 | -28% | -17% | 3998 | -32% | -29% | 20% of 4084 | +22505% |
| soltracker | 9430 | 9401 | -18% | -51% | 9277 | -30% | -60% | 8938 | -34% | -64% | 15% of 9408 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14510 | 14468 | -17% | -39% | 14321 | -29% | -56% | 13923 | -33% | -61% | 18% of 14479 | +6451% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4296 | 4279 | -12% | -31% | 4224 | -37% | -60% | 4094 | -38% | -65% | 23% of 4283 | +21661% |
| pass | 10214 | 10189 | -19% | -41% | 10097 | -26% | -55% | 9829 | -31% | -60% | 16% of 10196 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10765 | 10733 | -20% | -51% | 10599 | -31% | -61% | 10245 | -35% | -65% | 17% of 10741 | +104% |
| yes | 3745 | 3735 | -10% | -1% | 3722 | -22% | -6% | 3678 | -27% | -14% | 22% of 3738 | +24532% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10391 | 10358 | -17% | -48% | 10236 | -29% | -59% | 9899 | -34% | -63% | 18% of 10369 | +104% |
| yes | 4093 | 4084 | -16% | -4% | 4059 | -28% | -17% | 3998 | -32% | -29% | 20% of 4084 | +22505% |
