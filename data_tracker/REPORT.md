# Coin tracker

Updated 2026-12-24 23:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17094 (each once, at first sight)
- Scam filter: 11840 pass, 5254 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4605 | 4597 | -17% | -6% | 4566 | -29% | -27% | 4483 | -33% | -41% | 21% of 4597 | +20017% |
| soltracker | 11533 | 11513 | -18% | -51% | 11377 | -31% | -60% | 11007 | -34% | -64% | 16% of 11520 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17094 | 17063 | -17% | -42% | 16896 | -30% | -57% | 16447 | -33% | -62% | 18% of 17074 | +5484% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5254 | 5244 | -13% | -38% | 5177 | -39% | -60% | 4991 | -40% | -65% | 23% of 5248 | +17695% |
| pass | 11840 | 11819 | -19% | -43% | 11719 | -26% | -56% | 11456 | -30% | -61% | 16% of 11826 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13005 | 12982 | -19% | -51% | 12832 | -32% | -61% | 12438 | -35% | -65% | 17% of 12990 | +104% |
| yes | 4089 | 4081 | -10% | -2% | 4064 | -23% | -8% | 4009 | -26% | -17% | 23% of 4084 | +22476% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12463 | 12440 | -17% | -49% | 12304 | -30% | -59% | 11938 | -33% | -63% | 17% of 12451 | +104% |
| yes | 4605 | 4597 | -17% | -6% | 4566 | -29% | -27% | 4483 | -33% | -41% | 21% of 4597 | +20017% |
