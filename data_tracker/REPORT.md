# Coin tracker

Updated 2026-12-19 07:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13562 (each once, at first sight)
- Scam filter: 9614 pass, 3948 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3933 | 3931 | -15% | -3% | 3906 | -27% | -15% | 3826 | -32% | -27% | 19% of 3931 | +23383% |
| soltracker | 8634 | 8609 | -19% | -51% | 8580 | -31% | -60% | 8174 | -36% | -65% | 16% of 8616 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13562 | 13531 | -17% | -38% | 13477 | -29% | -56% | 12997 | -35% | -61% | 18% of 13542 | +6848% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3948 | 3935 | -13% | -29% | 3917 | -39% | -60% | 3749 | -41% | -65% | 23% of 3939 | +23346% |
| pass | 9614 | 9596 | -19% | -40% | 9560 | -25% | -55% | 9248 | -32% | -60% | 16% of 9603 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9920 | 9894 | -20% | -51% | 9856 | -32% | -61% | 9428 | -38% | -65% | 17% of 9902 | +102% |
| yes | 3642 | 3637 | -9% | -1% | 3621 | -22% | -6% | 3569 | -26% | -13% | 22% of 3640 | +25215% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9603 | 9574 | -18% | -48% | 9545 | -30% | -59% | 9145 | -36% | -63% | 18% of 9585 | +102% |
| yes | 3933 | 3931 | -15% | -3% | 3906 | -27% | -15% | 3826 | -32% | -27% | 19% of 3931 | +23383% |
