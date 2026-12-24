# Coin tracker

Updated 2026-12-24 13:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16791 (each once, at first sight)
- Scam filter: 11657 pass, 5134 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4544 | 4541 | -17% | -6% | 4523 | -29% | -26% | 4410 | -33% | -40% | 21% of 4541 | +20207% |
| soltracker | 11290 | 11273 | -18% | -51% | 11187 | -31% | -60% | 10741 | -33% | -64% | 16% of 11280 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16791 | 16767 | -17% | -42% | 16665 | -30% | -57% | 16110 | -33% | -62% | 18% of 16778 | +5559% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5134 | 5127 | -13% | -37% | 5084 | -38% | -60% | 4853 | -39% | -65% | 23% of 5131 | +18017% |
| pass | 11657 | 11640 | -19% | -43% | 11581 | -26% | -56% | 11257 | -30% | -61% | 16% of 11647 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12741 | 12722 | -19% | -51% | 12632 | -32% | -61% | 12156 | -35% | -65% | 17% of 12730 | +105% |
| yes | 4050 | 4045 | -10% | -1% | 4033 | -23% | -8% | 3954 | -26% | -17% | 23% of 4048 | +22648% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12221 | 12200 | -17% | -49% | 12116 | -30% | -59% | 11674 | -33% | -63% | 17% of 12211 | +105% |
| yes | 4544 | 4541 | -17% | -6% | 4523 | -29% | -26% | 4410 | -33% | -40% | 21% of 4541 | +20207% |
