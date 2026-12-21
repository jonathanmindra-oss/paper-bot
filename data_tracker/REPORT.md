# Coin tracker

Updated 2026-12-21 00:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14552 (each once, at first sight)
- Scam filter: 10237 pass, 4315 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4100 | 4097 | -16% | -4% | 4067 | -27% | -17% | 4005 | -32% | -30% | 20% of 4097 | +22461% |
| soltracker | 9465 | 9432 | -18% | -51% | 9319 | -30% | -60% | 8984 | -34% | -64% | 16% of 9439 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14552 | 14512 | -17% | -39% | 14370 | -29% | -56% | 13975 | -33% | -61% | 18% of 14523 | +6430% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4315 | 4298 | -11% | -31% | 4243 | -37% | -60% | 4106 | -38% | -65% | 23% of 4302 | +21564% |
| pass | 10237 | 10214 | -19% | -41% | 10127 | -26% | -55% | 9869 | -31% | -60% | 16% of 10221 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10802 | 10768 | -19% | -51% | 10646 | -31% | -61% | 10293 | -36% | -65% | 17% of 10776 | +104% |
| yes | 3750 | 3744 | -10% | -1% | 3724 | -22% | -6% | 3682 | -27% | -14% | 22% of 3747 | +24519% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10426 | 10389 | -17% | -48% | 10277 | -29% | -59% | 9944 | -34% | -63% | 18% of 10400 | +104% |
| yes | 4100 | 4097 | -16% | -4% | 4067 | -27% | -17% | 4005 | -32% | -30% | 20% of 4097 | +22461% |
