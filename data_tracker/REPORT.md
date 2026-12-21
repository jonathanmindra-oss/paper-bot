# Coin tracker

Updated 2026-12-21 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14849 (each once, at first sight)
- Scam filter: 10433 pass, 4416 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4149 | 4146 | -17% | -4% | 4132 | -28% | -18% | 4050 | -32% | -30% | 20% of 4146 | +22109% |
| soltracker | 9719 | 9688 | -18% | -51% | 9610 | -30% | -60% | 9225 | -32% | -64% | 16% of 9695 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14849 | 14812 | -17% | -39% | 14721 | -29% | -56% | 14261 | -32% | -61% | 18% of 14823 | +6279% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4416 | 4404 | -11% | -31% | 4375 | -37% | -60% | 4209 | -38% | -65% | 23% of 4408 | +20919% |
| pass | 10433 | 10408 | -19% | -41% | 10346 | -26% | -55% | 10052 | -30% | -60% | 16% of 10415 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11069 | 11036 | -19% | -51% | 10953 | -31% | -61% | 10543 | -34% | -65% | 17% of 11044 | +104% |
| yes | 3780 | 3776 | -10% | -1% | 3768 | -22% | -7% | 3718 | -27% | -14% | 23% of 3779 | +24234% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10674 | 10640 | -17% | -48% | 10563 | -29% | -59% | 10185 | -32% | -63% | 18% of 10651 | +104% |
| yes | 4149 | 4146 | -17% | -4% | 4132 | -28% | -18% | 4050 | -32% | -30% | 20% of 4146 | +22109% |
