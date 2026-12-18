# Coin tracker

Updated 2026-12-18 13:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13126 (each once, at first sight)
- Scam filter: 9336 pass, 3790 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3845 | 3842 | -16% | -3% | 3825 | -27% | -15% | 3713 | -31% | -24% | 19% of 3842 | +23876% |
| soltracker | 8281 | 8254 | -19% | -51% | 8161 | -30% | -61% | 7759 | -36% | -65% | 16% of 8261 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13126 | 13092 | -17% | -38% | 12984 | -29% | -56% | 12474 | -34% | -61% | 18% of 13103 | +7104% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3790 | 3777 | -12% | -29% | 3746 | -39% | -60% | 3589 | -41% | -65% | 23% of 3781 | +24407% |
| pass | 9336 | 9315 | -19% | -40% | 9238 | -25% | -55% | 8885 | -31% | -60% | 16% of 9322 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9543 | 9514 | -20% | -51% | 9415 | -32% | -61% | 8988 | -37% | -65% | 17% of 9522 | +102% |
| yes | 3583 | 3578 | -9% | -1% | 3569 | -22% | -6% | 3486 | -26% | -12% | 22% of 3581 | +25580% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9255 | 9224 | -18% | -48% | 9133 | -30% | -59% | 8735 | -36% | -63% | 18% of 9235 | +102% |
| yes | 3845 | 3842 | -16% | -3% | 3825 | -27% | -15% | 3713 | -31% | -24% | 19% of 3842 | +23876% |
