# Coin tracker

Updated 2026-12-19 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13796 (each once, at first sight)
- Scam filter: 9756 pass, 4040 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3967 | 3962 | -16% | -3% | 3944 | -27% | -15% | 3870 | -32% | -27% | 19% of 3962 | +23159% |
| soltracker | 8835 | 8805 | -19% | -51% | 8701 | -31% | -60% | 8418 | -36% | -64% | 16% of 8812 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13796 | 13757 | -17% | -38% | 13635 | -29% | -56% | 13281 | -35% | -61% | 18% of 13768 | +6770% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4040 | 4027 | -12% | -30% | 3976 | -39% | -60% | 3844 | -41% | -65% | 23% of 4031 | +23002% |
| pass | 9756 | 9730 | -19% | -40% | 9659 | -25% | -55% | 9437 | -32% | -60% | 16% of 9737 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10133 | 10100 | -20% | -51% | 9988 | -32% | -61% | 9687 | -38% | -65% | 17% of 10108 | +103% |
| yes | 3663 | 3657 | -9% | -1% | 3647 | -22% | -6% | 3594 | -26% | -13% | 22% of 3660 | +25036% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9803 | 9769 | -17% | -48% | 9665 | -30% | -59% | 9385 | -36% | -63% | 18% of 9780 | +103% |
| yes | 3967 | 3962 | -16% | -3% | 3944 | -27% | -15% | 3870 | -32% | -27% | 19% of 3962 | +23159% |
