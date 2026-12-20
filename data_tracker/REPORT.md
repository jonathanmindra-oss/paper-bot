# Coin tracker

Updated 2026-12-20 07:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14109 (each once, at first sight)
- Scam filter: 9954 pass, 4155 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4033 | 4030 | -16% | -4% | 4006 | -28% | -17% | 3932 | -32% | -28% | 20% of 4030 | +22802% |
| soltracker | 9086 | 9061 | -19% | -51% | 8993 | -30% | -60% | 8620 | -35% | -64% | 16% of 9068 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14109 | 14077 | -17% | -39% | 13985 | -29% | -56% | 13543 | -34% | -61% | 18% of 14088 | +6604% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4155 | 4140 | -11% | -30% | 4109 | -37% | -60% | 3939 | -41% | -65% | 23% of 4144 | +22264% |
| pass | 9954 | 9937 | -19% | -40% | 9876 | -26% | -55% | 9604 | -31% | -60% | 16% of 9944 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10401 | 10375 | -20% | -51% | 10302 | -31% | -61% | 9905 | -36% | -65% | 17% of 10383 | +104% |
| yes | 3708 | 3702 | -10% | -1% | 3683 | -22% | -6% | 3638 | -27% | -13% | 22% of 3705 | +24792% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10050 | 10021 | -17% | -48% | 9953 | -29% | -59% | 9585 | -35% | -63% | 18% of 10032 | +104% |
| yes | 4033 | 4030 | -16% | -4% | 4006 | -28% | -17% | 3932 | -32% | -28% | 20% of 4030 | +22802% |
