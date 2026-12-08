# Coin tracker

Updated 2026-12-08 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7035 (each once, at first sight)
- Scam filter: 5140 pass, 1895 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1182 | -39% | -47% | 36% of 1242 | +63% |
| jup_trend | 2553 | 2552 | -12% | -1% | 2525 | -18% | -4% | 2400 | -20% | -8% | 13% of 2552 | +36130% |
| soltracker | 3414 | 3401 | -16% | -48% | 3333 | -29% | -59% | 3074 | -40% | -64% | 15% of 3404 | +112% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7035 | 7017 | -13% | -15% | 6924 | -24% | -42% | 6492 | -32% | -52% | 18% of 7024 | +13234% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1895 | 1889 | -6% | -2% | 1869 | -31% | -27% | 1779 | -32% | -45% | 20% of 1890 | +48810% |
| pass | 5140 | 5128 | -16% | -22% | 5055 | -22% | -46% | 4713 | -31% | -53% | 17% of 5134 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4356 | 4342 | -16% | -46% | 4263 | -30% | -58% | 3930 | -39% | -64% | 17% of 4346 | +102% |
| yes | 2679 | 2675 | -7% | -0% | 2661 | -16% | -3% | 2562 | -20% | -7% | 19% of 2678 | +34283% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4468 | 4451 | -14% | -38% | 4385 | -28% | -55% | 4078 | -38% | -61% | 20% of 4458 | +99% |
| yes | 2553 | 2552 | -12% | -1% | 2525 | -18% | -4% | 2400 | -20% | -8% | 13% of 2552 | +36130% |
