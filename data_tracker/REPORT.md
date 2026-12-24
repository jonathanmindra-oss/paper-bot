# Coin tracker

Updated 2026-12-24 05:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16627 (each once, at first sight)
- Scam filter: 11563 pass, 5064 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4512 | 4509 | -17% | -6% | 4476 | -29% | -25% | 4380 | -33% | -40% | 21% of 4509 | +20418% |
| soltracker | 11155 | 11121 | -18% | -51% | 10993 | -31% | -60% | 10584 | -34% | -64% | 16% of 11128 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16627 | 16586 | -17% | -42% | 16427 | -30% | -57% | 15924 | -33% | -62% | 18% of 16597 | +5638% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5064 | 5047 | -13% | -36% | 4985 | -38% | -60% | 4796 | -39% | -65% | 23% of 5051 | +18373% |
| pass | 11563 | 11539 | -19% | -43% | 11442 | -26% | -56% | 11128 | -30% | -61% | 16% of 11546 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12597 | 12562 | -19% | -51% | 12422 | -32% | -61% | 11985 | -35% | -65% | 17% of 12570 | +105% |
| yes | 4030 | 4024 | -10% | -1% | 4005 | -22% | -8% | 3939 | -26% | -16% | 23% of 4027 | +22806% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12089 | 12051 | -17% | -48% | 11925 | -30% | -59% | 11518 | -33% | -63% | 17% of 12062 | +104% |
| yes | 4512 | 4509 | -17% | -6% | 4476 | -29% | -25% | 4380 | -33% | -40% | 21% of 4509 | +20418% |
