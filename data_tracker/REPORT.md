# Coin tracker

Updated 2026-12-19 20:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13858 (each once, at first sight)
- Scam filter: 9792 pass, 4066 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3981 | 3971 | -16% | -4% | 3946 | -27% | -15% | 3876 | -32% | -27% | 20% of 3971 | +23148% |
| soltracker | 8884 | 8842 | -18% | -51% | 8719 | -31% | -60% | 8466 | -36% | -64% | 16% of 8849 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13858 | 13802 | -17% | -38% | 13655 | -29% | -56% | 13334 | -34% | -61% | 18% of 13813 | +6761% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4066 | 4044 | -11% | -30% | 3986 | -39% | -60% | 3868 | -41% | -65% | 23% of 4048 | +22944% |
| pass | 9792 | 9758 | -19% | -40% | 9669 | -25% | -55% | 9466 | -31% | -60% | 16% of 9765 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10185 | 10139 | -19% | -51% | 10006 | -32% | -61% | 9736 | -37% | -65% | 17% of 10147 | +103% |
| yes | 3673 | 3663 | -9% | -1% | 3649 | -22% | -6% | 3598 | -26% | -13% | 22% of 3666 | +25022% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9851 | 9805 | -17% | -48% | 9683 | -30% | -59% | 9432 | -35% | -63% | 18% of 9816 | +103% |
| yes | 3981 | 3971 | -16% | -4% | 3946 | -27% | -15% | 3876 | -32% | -27% | 20% of 3971 | +23148% |
