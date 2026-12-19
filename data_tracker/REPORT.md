# Coin tracker

Updated 2026-12-19 07:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13552 (each once, at first sight)
- Scam filter: 9610 pass, 3942 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3933 | 3930 | -15% | -3% | 3905 | -27% | -15% | 3826 | -32% | -27% | 19% of 3930 | +23389% |
| soltracker | 8624 | 8609 | -19% | -51% | 8568 | -31% | -60% | 8174 | -36% | -65% | 16% of 8616 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13552 | 13530 | -17% | -38% | 13464 | -29% | -56% | 12997 | -35% | -61% | 18% of 13541 | +6854% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3942 | 3935 | -13% | -29% | 3914 | -39% | -60% | 3749 | -41% | -65% | 23% of 3939 | +23364% |
| pass | 9610 | 9595 | -19% | -40% | 9550 | -25% | -55% | 9248 | -32% | -60% | 16% of 9602 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9910 | 9894 | -20% | -51% | 9844 | -32% | -61% | 9428 | -38% | -65% | 17% of 9902 | +102% |
| yes | 3642 | 3636 | -9% | -1% | 3620 | -22% | -6% | 3569 | -26% | -13% | 22% of 3639 | +25222% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9593 | 9574 | -18% | -48% | 9533 | -30% | -59% | 9145 | -36% | -63% | 18% of 9585 | +102% |
| yes | 3933 | 3930 | -15% | -3% | 3905 | -27% | -15% | 3826 | -32% | -27% | 19% of 3930 | +23389% |
