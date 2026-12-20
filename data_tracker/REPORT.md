# Coin tracker

Updated 2026-12-20 01:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13996 (each once, at first sight)
- Scam filter: 9883 pass, 4113 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4008 | 4004 | -16% | -4% | 3966 | -27% | -16% | 3905 | -32% | -28% | 20% of 4004 | +23031% |
| soltracker | 8998 | 8968 | -18% | -51% | 8830 | -30% | -60% | 8569 | -35% | -64% | 16% of 8975 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13996 | 13959 | -17% | -39% | 13786 | -29% | -56% | 13465 | -34% | -61% | 18% of 13970 | +6698% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4113 | 4102 | -11% | -30% | 4036 | -37% | -60% | 3915 | -41% | -65% | 23% of 4106 | +22665% |
| pass | 9883 | 9857 | -19% | -40% | 9750 | -25% | -55% | 9550 | -31% | -60% | 16% of 9864 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10309 | 10277 | -20% | -51% | 10126 | -31% | -61% | 9845 | -36% | -65% | 17% of 10285 | +104% |
| yes | 3687 | 3682 | -10% | -1% | 3660 | -22% | -6% | 3620 | -27% | -13% | 22% of 3685 | +24947% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9962 | 9929 | -17% | -48% | 9794 | -29% | -59% | 9534 | -35% | -63% | 18% of 9940 | +104% |
| yes | 4008 | 4004 | -16% | -4% | 3966 | -27% | -16% | 3905 | -32% | -28% | 20% of 4004 | +23031% |
