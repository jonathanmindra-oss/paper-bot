# Coin tracker

Updated 2026-12-20 04:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14059 (each once, at first sight)
- Scam filter: 9930 pass, 4129 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4022 | 4018 | -16% | -4% | 3994 | -27% | -16% | 3922 | -32% | -28% | 20% of 4018 | +22870% |
| soltracker | 9047 | 9025 | -18% | -51% | 8908 | -30% | -60% | 8589 | -35% | -64% | 16% of 9032 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14059 | 14029 | -17% | -39% | 13889 | -29% | -56% | 13502 | -34% | -61% | 18% of 14040 | +6649% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4129 | 4122 | -11% | -31% | 4078 | -37% | -60% | 3923 | -41% | -65% | 23% of 4126 | +22432% |
| pass | 9930 | 9907 | -19% | -40% | 9811 | -25% | -55% | 9579 | -31% | -60% | 16% of 9914 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10362 | 10338 | -20% | -51% | 10215 | -31% | -61% | 9872 | -36% | -65% | 17% of 10346 | +104% |
| yes | 3697 | 3691 | -10% | -1% | 3674 | -22% | -6% | 3630 | -27% | -13% | 22% of 3694 | +24852% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10011 | 9985 | -17% | -48% | 9869 | -29% | -59% | 9554 | -35% | -63% | 18% of 9996 | +104% |
| yes | 4022 | 4018 | -16% | -4% | 3994 | -27% | -16% | 3922 | -32% | -28% | 20% of 4018 | +22870% |
