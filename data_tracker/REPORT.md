# Coin tracker

Updated 2026-12-21 01:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14553 (each once, at first sight)
- Scam filter: 10238 pass, 4315 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4101 | 4098 | -16% | -4% | 4070 | -27% | -18% | 4006 | -32% | -30% | 20% of 4098 | +22445% |
| soltracker | 9465 | 9445 | -18% | -51% | 9319 | -30% | -60% | 8984 | -34% | -64% | 16% of 9452 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14553 | 14526 | -17% | -39% | 14373 | -29% | -56% | 13976 | -33% | -61% | 18% of 14537 | +6428% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4315 | 4303 | -11% | -31% | 4243 | -37% | -60% | 4106 | -38% | -65% | 23% of 4307 | +21564% |
| pass | 10238 | 10223 | -19% | -41% | 10130 | -26% | -55% | 9870 | -31% | -60% | 16% of 10230 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10802 | 10781 | -19% | -51% | 10648 | -31% | -61% | 10293 | -36% | -65% | 17% of 10789 | +104% |
| yes | 3751 | 3745 | -10% | -1% | 3725 | -22% | -6% | 3683 | -27% | -14% | 22% of 3748 | +24513% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10426 | 10402 | -17% | -48% | 10277 | -29% | -59% | 9944 | -34% | -63% | 18% of 10413 | +104% |
| yes | 4101 | 4098 | -16% | -4% | 4070 | -27% | -18% | 4006 | -32% | -30% | 20% of 4098 | +22445% |
