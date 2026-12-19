# Coin tracker

Updated 2026-12-19 00:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13453 (each once, at first sight)
- Scam filter: 9545 pass, 3908 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3900 | 3894 | -16% | -3% | 3863 | -27% | -15% | 3793 | -31% | -26% | 19% of 3894 | +23643% |
| soltracker | 8558 | 8521 | -19% | -51% | 8393 | -31% | -61% | 8013 | -36% | -65% | 16% of 8528 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13453 | 13406 | -17% | -38% | 13252 | -29% | -56% | 12805 | -34% | -61% | 18% of 13417 | +6962% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3908 | 3893 | -13% | -29% | 3835 | -39% | -60% | 3683 | -41% | -65% | 23% of 3897 | +23843% |
| pass | 9545 | 9513 | -19% | -40% | 9417 | -25% | -55% | 9122 | -31% | -60% | 16% of 9520 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9833 | 9793 | -20% | -51% | 9662 | -32% | -61% | 9258 | -37% | -65% | 17% of 9801 | +102% |
| yes | 3620 | 3613 | -9% | -1% | 3590 | -22% | -6% | 3547 | -26% | -13% | 22% of 3616 | +25432% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9527 | 9486 | -18% | -48% | 9363 | -30% | -59% | 8986 | -36% | -63% | 18% of 9497 | +102% |
| yes | 3900 | 3894 | -16% | -3% | 3863 | -27% | -15% | 3793 | -31% | -26% | 19% of 3894 | +23643% |
