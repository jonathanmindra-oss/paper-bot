# Coin tracker

Updated 2026-12-19 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13813 (each once, at first sight)
- Scam filter: 9765 pass, 4048 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3971 | 3964 | -16% | -3% | 3944 | -27% | -15% | 3871 | -32% | -27% | 19% of 3964 | +23159% |
| soltracker | 8849 | 8815 | -18% | -51% | 8701 | -31% | -60% | 8441 | -36% | -64% | 16% of 8822 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13813 | 13769 | -17% | -38% | 13635 | -29% | -56% | 13305 | -35% | -61% | 18% of 13780 | +6770% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4048 | 4033 | -11% | -30% | 3976 | -39% | -60% | 3852 | -41% | -65% | 23% of 4037 | +23002% |
| pass | 9765 | 9736 | -19% | -40% | 9659 | -25% | -55% | 9453 | -32% | -60% | 16% of 9743 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10147 | 10110 | -19% | -51% | 9988 | -32% | -61% | 9710 | -38% | -65% | 17% of 10118 | +103% |
| yes | 3666 | 3659 | -9% | -1% | 3647 | -22% | -6% | 3595 | -26% | -13% | 22% of 3662 | +25036% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9816 | 9779 | -17% | -48% | 9665 | -30% | -59% | 9408 | -36% | -63% | 18% of 9790 | +103% |
| yes | 3971 | 3964 | -16% | -3% | 3944 | -27% | -15% | 3871 | -32% | -27% | 19% of 3964 | +23159% |
