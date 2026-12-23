# Coin tracker

Updated 2026-12-23 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16473 (each once, at first sight)
- Scam filter: 11470 pass, 5003 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4486 | 4475 | -17% | -6% | 4436 | -29% | -24% | 4352 | -32% | -39% | 21% of 4475 | +20601% |
| soltracker | 11027 | 10991 | -18% | -51% | 10842 | -31% | -60% | 10460 | -33% | -64% | 16% of 10998 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16473 | 16424 | -17% | -41% | 16237 | -30% | -57% | 15773 | -33% | -62% | 18% of 16435 | +5703% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5003 | 4985 | -12% | -36% | 4908 | -38% | -60% | 4738 | -39% | -65% | 23% of 4989 | +18659% |
| pass | 11470 | 11439 | -19% | -43% | 11329 | -26% | -56% | 11035 | -30% | -61% | 16% of 11446 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12460 | 12419 | -19% | -51% | 12264 | -32% | -61% | 11854 | -35% | -65% | 17% of 12427 | +105% |
| yes | 4013 | 4005 | -10% | -1% | 3973 | -22% | -8% | 3919 | -26% | -16% | 23% of 4008 | +22989% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11961 | 11923 | -17% | -48% | 11775 | -30% | -59% | 11395 | -33% | -63% | 17% of 11934 | +105% |
| yes | 4486 | 4475 | -17% | -6% | 4436 | -29% | -24% | 4352 | -32% | -39% | 21% of 4475 | +20601% |
