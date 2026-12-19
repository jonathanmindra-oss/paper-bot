# Coin tracker

Updated 2026-12-19 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13930 (each once, at first sight)
- Scam filter: 9833 pass, 4097 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3997 | 3991 | -16% | -4% | 3956 | -27% | -15% | 3892 | -32% | -27% | 20% of 3991 | +23089% |
| soltracker | 8942 | 8906 | -19% | -51% | 8768 | -31% | -60% | 8524 | -36% | -64% | 16% of 8913 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13930 | 13884 | -17% | -39% | 13714 | -29% | -56% | 13407 | -34% | -61% | 18% of 13895 | +6732% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4097 | 4078 | -11% | -30% | 4007 | -39% | -60% | 3893 | -41% | -65% | 23% of 4082 | +22824% |
| pass | 9833 | 9806 | -19% | -40% | 9707 | -25% | -55% | 9514 | -32% | -60% | 16% of 9813 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10250 | 10211 | -20% | -51% | 10061 | -32% | -61% | 9796 | -37% | -65% | 17% of 10219 | +103% |
| yes | 3680 | 3673 | -9% | -1% | 3653 | -22% | -6% | 3611 | -27% | -13% | 22% of 3676 | +24995% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9907 | 9867 | -17% | -48% | 9732 | -30% | -59% | 9489 | -35% | -63% | 18% of 9878 | +103% |
| yes | 3997 | 3991 | -16% | -4% | 3956 | -27% | -15% | 3892 | -32% | -27% | 20% of 3991 | +23089% |
