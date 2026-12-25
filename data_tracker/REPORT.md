# Coin tracker

Updated 2026-12-25 04:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17213 (each once, at first sight)
- Scam filter: 11905 pass, 5308 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4627 | 4624 | -17% | -6% | 4600 | -30% | -28% | 4512 | -33% | -42% | 21% of 4624 | +19870% |
| soltracker | 11630 | 11604 | -18% | -51% | 11515 | -31% | -60% | 11151 | -34% | -64% | 16% of 11611 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17213 | 17180 | -17% | -43% | 17068 | -30% | -57% | 16619 | -33% | -62% | 18% of 17191 | +5430% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5308 | 5291 | -13% | -38% | 5244 | -39% | -61% | 5061 | -40% | -65% | 23% of 5295 | +17471% |
| pass | 11905 | 11889 | -19% | -44% | 11824 | -27% | -56% | 11558 | -30% | -61% | 16% of 11896 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13105 | 13078 | -19% | -51% | 12985 | -33% | -61% | 12592 | -35% | -65% | 17% of 13086 | +104% |
| yes | 4108 | 4102 | -10% | -2% | 4083 | -23% | -8% | 4027 | -26% | -17% | 23% of 4105 | +22372% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12560 | 12530 | -17% | -49% | 12442 | -31% | -59% | 12081 | -33% | -63% | 17% of 12541 | +104% |
| yes | 4627 | 4624 | -17% | -6% | 4600 | -30% | -28% | 4512 | -33% | -42% | 21% of 4624 | +19870% |
