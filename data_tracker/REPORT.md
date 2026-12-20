# Coin tracker

Updated 2026-12-20 06:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14099 (each once, at first sight)
- Scam filter: 9951 pass, 4148 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4030 | 4024 | -16% | -4% | 4005 | -28% | -17% | 3931 | -32% | -28% | 20% of 4024 | +22807% |
| soltracker | 9079 | 9057 | -19% | -51% | 8983 | -30% | -60% | 8612 | -35% | -64% | 16% of 9064 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14099 | 14067 | -17% | -39% | 13974 | -29% | -56% | 13534 | -34% | -61% | 18% of 14078 | +6609% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4148 | 4135 | -11% | -31% | 4105 | -37% | -60% | 3936 | -41% | -65% | 23% of 4139 | +22285% |
| pass | 9951 | 9932 | -19% | -40% | 9869 | -26% | -55% | 9598 | -31% | -60% | 16% of 9939 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10394 | 10371 | -20% | -51% | 10292 | -31% | -61% | 9897 | -36% | -65% | 17% of 10379 | +104% |
| yes | 3705 | 3696 | -10% | -1% | 3682 | -22% | -6% | 3637 | -27% | -13% | 22% of 3699 | +24798% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10043 | 10017 | -17% | -48% | 9943 | -29% | -59% | 9577 | -35% | -63% | 18% of 10028 | +104% |
| yes | 4030 | 4024 | -16% | -4% | 4005 | -28% | -17% | 3931 | -32% | -28% | 20% of 4024 | +22807% |
