# Coin tracker

Updated 2026-12-20 07:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14119 (each once, at first sight)
- Scam filter: 9962 pass, 4157 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4034 | 4030 | -16% | -4% | 4008 | -28% | -17% | 3933 | -32% | -28% | 20% of 4030 | +22790% |
| soltracker | 9095 | 9072 | -19% | -51% | 9003 | -30% | -60% | 8620 | -35% | -64% | 16% of 9079 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14119 | 14088 | -17% | -39% | 13997 | -29% | -56% | 13544 | -34% | -61% | 18% of 14099 | +6599% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4157 | 4144 | -11% | -30% | 4112 | -37% | -60% | 3939 | -41% | -65% | 23% of 4148 | +22248% |
| pass | 9962 | 9944 | -19% | -40% | 9885 | -26% | -55% | 9605 | -31% | -60% | 16% of 9951 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10411 | 10386 | -20% | -51% | 10313 | -31% | -61% | 9905 | -36% | -65% | 17% of 10394 | +104% |
| yes | 3708 | 3702 | -10% | -1% | 3684 | -22% | -6% | 3639 | -27% | -13% | 22% of 3705 | +24785% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10059 | 10032 | -17% | -48% | 9963 | -29% | -59% | 9585 | -35% | -63% | 18% of 10043 | +104% |
| yes | 4034 | 4030 | -16% | -4% | 4008 | -28% | -17% | 3933 | -32% | -28% | 20% of 4030 | +22790% |
