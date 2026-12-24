# Coin tracker

Updated 2026-12-24 13:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16789 (each once, at first sight)
- Scam filter: 11655 pass, 5134 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4542 | 4534 | -17% | -6% | 4521 | -29% | -26% | 4409 | -33% | -40% | 21% of 4534 | +20216% |
| soltracker | 11290 | 11265 | -18% | -51% | 11187 | -31% | -60% | 10729 | -33% | -64% | 16% of 11272 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16789 | 16753 | -17% | -42% | 16663 | -30% | -57% | 16097 | -33% | -62% | 18% of 16764 | +5560% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5134 | 5120 | -13% | -37% | 5083 | -38% | -60% | 4847 | -39% | -65% | 23% of 5124 | +18020% |
| pass | 11655 | 11633 | -19% | -43% | 11580 | -26% | -56% | 11250 | -30% | -61% | 16% of 11640 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12740 | 12712 | -19% | -51% | 12631 | -32% | -61% | 12144 | -35% | -65% | 17% of 12720 | +105% |
| yes | 4049 | 4041 | -10% | -1% | 4032 | -23% | -8% | 3953 | -26% | -17% | 23% of 4044 | +22654% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12221 | 12193 | -17% | -49% | 12116 | -30% | -59% | 11662 | -33% | -63% | 17% of 12204 | +105% |
| yes | 4542 | 4534 | -17% | -6% | 4521 | -29% | -26% | 4409 | -33% | -40% | 21% of 4534 | +20216% |
