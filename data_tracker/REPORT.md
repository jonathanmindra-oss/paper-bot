# Coin tracker

Updated 2026-12-29 19:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19945 (each once, at first sight)
- Scam filter: 13623 pass, 6322 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5168 | 5160 | -18% | -10% | 5132 | -31% | -37% | 5040 | -35% | -54% | 22% of 5160 | +18555% |
| soltracker | 13863 | 13810 | -19% | -51% | 13690 | -33% | -60% | 13355 | -36% | -64% | 16% of 13817 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19945 | 19881 | -18% | -43% | 19735 | -32% | -58% | 19313 | -35% | -63% | 18% of 19892 | +4898% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6322 | 6295 | -14% | -40% | 6232 | -40% | -61% | 6085 | -43% | -65% | 23% of 6299 | +14715% |
| pass | 13623 | 13586 | -20% | -44% | 13503 | -28% | -56% | 13228 | -32% | -61% | 16% of 13593 | +366% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15472 | 15418 | -20% | -51% | 15293 | -34% | -61% | 14936 | -38% | -65% | 17% of 15426 | +100% |
| yes | 4473 | 4463 | -11% | -2% | 4442 | -24% | -11% | 4377 | -27% | -20% | 24% of 4466 | +21423% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14751 | 14695 | -18% | -49% | 14577 | -32% | -59% | 14247 | -36% | -63% | 17% of 14706 | +100% |
| yes | 5168 | 5160 | -18% | -10% | 5132 | -31% | -37% | 5040 | -35% | -54% | 22% of 5160 | +18555% |
