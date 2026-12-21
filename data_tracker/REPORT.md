# Coin tracker

Updated 2026-12-21 04:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14643 (each once, at first sight)
- Scam filter: 10297 pass, 4346 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4116 | 4110 | -16% | -4% | 4089 | -28% | -18% | 4022 | -32% | -30% | 20% of 4110 | +22341% |
| soltracker | 9542 | 9514 | -18% | -51% | 9414 | -30% | -60% | 9043 | -34% | -64% | 16% of 9521 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14643 | 14606 | -17% | -39% | 14486 | -29% | -56% | 14051 | -33% | -61% | 18% of 14617 | +6379% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4346 | 4330 | -11% | -31% | 4287 | -37% | -60% | 4126 | -38% | -65% | 23% of 4334 | +21345% |
| pass | 10297 | 10276 | -19% | -41% | 10199 | -26% | -55% | 9925 | -31% | -60% | 16% of 10283 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10882 | 10851 | -19% | -51% | 10746 | -31% | -61% | 10357 | -36% | -65% | 17% of 10859 | +104% |
| yes | 3761 | 3755 | -10% | -1% | 3740 | -22% | -6% | 3694 | -27% | -14% | 23% of 3758 | +24415% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10501 | 10470 | -17% | -48% | 10371 | -29% | -59% | 10003 | -34% | -63% | 18% of 10481 | +104% |
| yes | 4116 | 4110 | -16% | -4% | 4089 | -28% | -18% | 4022 | -32% | -30% | 20% of 4110 | +22341% |
