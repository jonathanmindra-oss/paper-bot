# Coin tracker

Updated 2026-12-19 06:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13542 (each once, at first sight)
- Scam filter: 9603 pass, 3939 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3931 | 3927 | -16% | -3% | 3900 | -27% | -15% | 3821 | -32% | -27% | 19% of 3927 | +23419% |
| soltracker | 8616 | 8587 | -19% | -51% | 8563 | -31% | -60% | 8149 | -36% | -65% | 16% of 8594 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13542 | 13505 | -17% | -38% | 13454 | -29% | -56% | 12969 | -35% | -61% | 18% of 13516 | +6859% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3939 | 3923 | -13% | -29% | 3910 | -39% | -60% | 3739 | -41% | -65% | 23% of 3927 | +23387% |
| pass | 9603 | 9582 | -19% | -40% | 9544 | -25% | -55% | 9230 | -32% | -60% | 16% of 9589 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9902 | 9872 | -20% | -51% | 9837 | -32% | -61% | 9402 | -38% | -65% | 17% of 9880 | +102% |
| yes | 3640 | 3633 | -9% | -1% | 3617 | -22% | -6% | 3567 | -26% | -13% | 22% of 3636 | +25243% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9585 | 9552 | -18% | -48% | 9528 | -30% | -59% | 9122 | -36% | -63% | 18% of 9563 | +102% |
| yes | 3931 | 3927 | -16% | -3% | 3900 | -27% | -15% | 3821 | -32% | -27% | 19% of 3927 | +23419% |
