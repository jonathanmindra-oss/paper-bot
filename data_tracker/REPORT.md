# Coin tracker

Updated 2026-12-25 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17422 (each once, at first sight)
- Scam filter: 12043 pass, 5379 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4663 | 4658 | -17% | -6% | 4638 | -29% | -29% | 4552 | -33% | -43% | 21% of 4658 | +19708% |
| soltracker | 11803 | 11776 | -18% | -51% | 11691 | -32% | -60% | 11306 | -34% | -64% | 16% of 11783 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17422 | 17386 | -17% | -43% | 17281 | -30% | -57% | 16811 | -33% | -62% | 18% of 17397 | +5364% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5379 | 5369 | -13% | -38% | 5334 | -39% | -60% | 5141 | -40% | -65% | 23% of 5373 | +17178% |
| pass | 12043 | 12017 | -19% | -44% | 11947 | -27% | -56% | 11670 | -30% | -61% | 16% of 12024 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13289 | 13259 | -19% | -51% | 13166 | -33% | -61% | 12758 | -36% | -65% | 17% of 13267 | +104% |
| yes | 4133 | 4127 | -10% | -2% | 4115 | -23% | -9% | 4053 | -27% | -17% | 23% of 4130 | +22199% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12733 | 12702 | -17% | -49% | 12617 | -31% | -59% | 12233 | -33% | -63% | 17% of 12713 | +104% |
| yes | 4663 | 4658 | -17% | -6% | 4638 | -29% | -29% | 4552 | -33% | -43% | 21% of 4658 | +19708% |
