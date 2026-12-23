# Coin tracker

Updated 2026-12-23 22:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16396 (each once, at first sight)
- Scam filter: 11417 pass, 4979 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4465 | 4458 | -17% | -6% | 4429 | -28% | -24% | 4331 | -32% | -38% | 21% of 4458 | +20634% |
| soltracker | 10969 | 10935 | -18% | -51% | 10788 | -31% | -60% | 10422 | -33% | -64% | 16% of 10942 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16396 | 16351 | -17% | -41% | 16176 | -30% | -57% | 15715 | -33% | -62% | 18% of 16362 | +5724% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4979 | 4962 | -12% | -36% | 4882 | -38% | -60% | 4718 | -39% | -65% | 23% of 4966 | +18758% |
| pass | 11417 | 11389 | -18% | -43% | 11294 | -26% | -56% | 10997 | -30% | -61% | 16% of 11396 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12398 | 12360 | -19% | -51% | 12209 | -32% | -61% | 11813 | -35% | -65% | 17% of 12368 | +105% |
| yes | 3998 | 3991 | -10% | -1% | 3967 | -22% | -8% | 3902 | -26% | -16% | 23% of 3994 | +23023% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11905 | 11867 | -17% | -48% | 11721 | -30% | -59% | 11358 | -33% | -63% | 17% of 11878 | +104% |
| yes | 4465 | 4458 | -17% | -6% | 4429 | -28% | -24% | 4331 | -32% | -38% | 21% of 4458 | +20634% |
