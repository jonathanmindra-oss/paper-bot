# Coin tracker

Updated 2026-12-24 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16778 (each once, at first sight)
- Scam filter: 11647 pass, 5131 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4541 | 4533 | -17% | -6% | 4521 | -29% | -26% | 4409 | -33% | -40% | 21% of 4533 | +20216% |
| soltracker | 11280 | 11257 | -18% | -51% | 11181 | -31% | -60% | 10729 | -33% | -64% | 16% of 11264 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16778 | 16744 | -17% | -42% | 16657 | -30% | -57% | 16097 | -33% | -62% | 18% of 16755 | +5562% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5131 | 5117 | -13% | -37% | 5081 | -38% | -60% | 4847 | -39% | -65% | 23% of 5121 | +18027% |
| pass | 11647 | 11627 | -19% | -43% | 11576 | -26% | -56% | 11250 | -30% | -61% | 16% of 11634 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12730 | 12704 | -19% | -51% | 12625 | -32% | -61% | 12144 | -35% | -65% | 17% of 12712 | +105% |
| yes | 4048 | 4040 | -10% | -1% | 4032 | -23% | -8% | 3953 | -26% | -17% | 23% of 4043 | +22654% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12211 | 12185 | -17% | -49% | 12110 | -30% | -59% | 11662 | -33% | -63% | 17% of 12196 | +105% |
| yes | 4541 | 4533 | -17% | -6% | 4521 | -29% | -26% | 4409 | -33% | -40% | 21% of 4533 | +20216% |
