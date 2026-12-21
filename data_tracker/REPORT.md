# Coin tracker

Updated 2026-12-21 10:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14756 (each once, at first sight)
- Scam filter: 10369 pass, 4387 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4134 | 4133 | -16% | -4% | 4116 | -27% | -18% | 4039 | -32% | -30% | 20% of 4133 | +22195% |
| soltracker | 9639 | 9617 | -18% | -51% | 9537 | -30% | -60% | 9141 | -32% | -64% | 16% of 9624 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14756 | 14729 | -17% | -39% | 14634 | -29% | -56% | 14166 | -32% | -61% | 18% of 14740 | +6316% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4387 | 4377 | -11% | -31% | 4342 | -37% | -60% | 4176 | -38% | -65% | 23% of 4381 | +21077% |
| pass | 10369 | 10352 | -19% | -41% | 10292 | -26% | -55% | 9990 | -30% | -60% | 16% of 10359 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10984 | 10960 | -19% | -51% | 10876 | -31% | -61% | 10456 | -34% | -65% | 17% of 10968 | +104% |
| yes | 3772 | 3769 | -10% | -1% | 3758 | -22% | -7% | 3710 | -27% | -14% | 23% of 3772 | +24298% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10596 | 10570 | -17% | -48% | 10492 | -30% | -59% | 10101 | -32% | -63% | 18% of 10581 | +104% |
| yes | 4134 | 4133 | -16% | -4% | 4116 | -27% | -18% | 4039 | -32% | -30% | 20% of 4133 | +22195% |
