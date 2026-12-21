# Coin tracker

Updated 2026-12-21 19:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14981 (each once, at first sight)
- Scam filter: 10523 pass, 4458 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4174 | 4171 | -17% | -4% | 4143 | -28% | -19% | 4073 | -32% | -31% | 20% of 4171 | +22051% |
| soltracker | 9828 | 9792 | -18% | -51% | 9685 | -30% | -60% | 9345 | -33% | -64% | 16% of 9799 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14981 | 14938 | -17% | -39% | 14806 | -29% | -56% | 14402 | -32% | -61% | 18% of 14949 | +6244% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4458 | 4446 | -11% | -32% | 4403 | -37% | -60% | 4253 | -38% | -65% | 23% of 4450 | +20786% |
| pass | 10523 | 10492 | -19% | -41% | 10403 | -26% | -55% | 10149 | -30% | -60% | 16% of 10499 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11187 | 11150 | -19% | -51% | 11031 | -31% | -61% | 10675 | -34% | -65% | 17% of 11158 | +104% |
| yes | 3794 | 3788 | -10% | -1% | 3775 | -22% | -7% | 3727 | -27% | -14% | 23% of 3791 | +24189% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10781 | 10741 | -17% | -48% | 10637 | -30% | -59% | 10303 | -32% | -63% | 18% of 10752 | +104% |
| yes | 4174 | 4171 | -17% | -4% | 4143 | -28% | -19% | 4073 | -32% | -31% | 20% of 4171 | +22051% |
