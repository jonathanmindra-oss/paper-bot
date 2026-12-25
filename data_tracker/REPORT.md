# Coin tracker

Updated 2026-12-25 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17452 (each once, at first sight)
- Scam filter: 12057 pass, 5395 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4670 | 4664 | -17% | -6% | 4642 | -29% | -29% | 4557 | -33% | -43% | 21% of 4664 | +19691% |
| soltracker | 11826 | 11796 | -18% | -51% | 11713 | -32% | -60% | 11350 | -34% | -64% | 16% of 11803 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17452 | 17412 | -17% | -43% | 17307 | -30% | -57% | 16860 | -33% | -62% | 18% of 17423 | +5356% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5395 | 5375 | -13% | -38% | 5341 | -39% | -60% | 5166 | -40% | -65% | 23% of 5379 | +17156% |
| pass | 12057 | 12037 | -19% | -44% | 11966 | -27% | -56% | 11694 | -30% | -61% | 16% of 12044 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13314 | 13281 | -19% | -51% | 13190 | -33% | -61% | 12804 | -36% | -65% | 17% of 13289 | +104% |
| yes | 4138 | 4131 | -10% | -2% | 4117 | -23% | -9% | 4056 | -27% | -17% | 23% of 4134 | +22188% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12756 | 12722 | -17% | -49% | 12639 | -31% | -59% | 12277 | -34% | -63% | 17% of 12733 | +104% |
| yes | 4670 | 4664 | -17% | -6% | 4642 | -29% | -29% | 4557 | -33% | -43% | 21% of 4664 | +19691% |
