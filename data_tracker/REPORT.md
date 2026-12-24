# Coin tracker

Updated 2026-12-24 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17060 (each once, at first sight)
- Scam filter: 11819 pass, 5241 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4595 | 4590 | -17% | -6% | 4557 | -29% | -27% | 4468 | -33% | -41% | 21% of 4590 | +20056% |
| soltracker | 11508 | 11474 | -18% | -51% | 11349 | -31% | -60% | 10965 | -34% | -64% | 16% of 11481 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17060 | 17017 | -17% | -42% | 16859 | -30% | -57% | 16391 | -33% | -62% | 18% of 17028 | +5496% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5241 | 5227 | -13% | -38% | 5165 | -39% | -60% | 4977 | -40% | -65% | 23% of 5231 | +17736% |
| pass | 11819 | 11790 | -19% | -43% | 11694 | -26% | -56% | 11414 | -30% | -61% | 16% of 11797 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12977 | 12940 | -19% | -51% | 12803 | -32% | -61% | 12393 | -35% | -65% | 17% of 12948 | +104% |
| yes | 4083 | 4077 | -10% | -2% | 4056 | -23% | -8% | 3998 | -26% | -17% | 23% of 4080 | +22520% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12439 | 12401 | -17% | -49% | 12276 | -30% | -59% | 11897 | -33% | -63% | 17% of 12412 | +104% |
| yes | 4595 | 4590 | -17% | -6% | 4557 | -29% | -27% | 4468 | -33% | -41% | 21% of 4590 | +20056% |
