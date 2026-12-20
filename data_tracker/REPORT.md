# Coin tracker

Updated 2026-12-20 14:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14250 (each once, at first sight)
- Scam filter: 10044 pass, 4206 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4048 | 4046 | -16% | -4% | 4034 | -28% | -17% | 3945 | -32% | -28% | 20% of 4046 | +22643% |
| soltracker | 9212 | 9185 | -19% | -51% | 9100 | -30% | -60% | 8720 | -35% | -64% | 16% of 9192 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14250 | 14217 | -17% | -39% | 14120 | -29% | -56% | 13655 | -34% | -61% | 18% of 14228 | +6542% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4206 | 4194 | -12% | -31% | 4157 | -36% | -60% | 3987 | -41% | -65% | 23% of 4198 | +22009% |
| pass | 10044 | 10023 | -19% | -40% | 9963 | -26% | -55% | 9668 | -31% | -60% | 16% of 10030 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10530 | 10502 | -20% | -51% | 10415 | -31% | -61% | 10007 | -36% | -65% | 17% of 10510 | +104% |
| yes | 3720 | 3715 | -10% | -1% | 3705 | -22% | -6% | 3648 | -26% | -14% | 22% of 3718 | +24644% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10176 | 10145 | -17% | -48% | 10060 | -29% | -59% | 9684 | -35% | -63% | 18% of 10156 | +104% |
| yes | 4048 | 4046 | -16% | -4% | 4034 | -28% | -17% | 3945 | -32% | -28% | 20% of 4046 | +22643% |
