# Coin tracker

Updated 2026-12-20 09:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14140 (each once, at first sight)
- Scam filter: 9977 pass, 4163 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4036 | 4034 | -16% | -4% | 4017 | -28% | -17% | 3937 | -32% | -28% | 20% of 4034 | +22739% |
| soltracker | 9114 | 9088 | -19% | -51% | 9020 | -30% | -60% | 8643 | -35% | -64% | 16% of 9095 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14140 | 14108 | -17% | -39% | 14023 | -29% | -56% | 13571 | -34% | -61% | 18% of 14119 | +6586% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4163 | 4153 | -11% | -30% | 4120 | -37% | -60% | 3951 | -41% | -65% | 23% of 4157 | +22205% |
| pass | 9977 | 9955 | -19% | -41% | 9903 | -26% | -55% | 9620 | -31% | -60% | 16% of 9962 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10430 | 10403 | -20% | -51% | 10333 | -32% | -61% | 9929 | -36% | -65% | 17% of 10411 | +104% |
| yes | 3710 | 3705 | -10% | -1% | 3690 | -22% | -6% | 3642 | -27% | -14% | 22% of 3708 | +24745% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10078 | 10048 | -17% | -48% | 9980 | -30% | -59% | 9608 | -35% | -63% | 18% of 10059 | +104% |
| yes | 4036 | 4034 | -16% | -4% | 4017 | -28% | -17% | 3937 | -32% | -28% | 20% of 4034 | +22739% |
