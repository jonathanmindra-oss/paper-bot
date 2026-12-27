# Coin tracker

Updated 2026-12-27 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18263 (each once, at first sight)
- Scam filter: 12581 pass, 5682 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4830 | 4825 | -17% | -8% | 4793 | -30% | -31% | 4719 | -34% | -47% | 22% of 4825 | +19073% |
| soltracker | 12493 | 12476 | -19% | -51% | 12357 | -33% | -60% | 12010 | -35% | -64% | 16% of 12483 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18263 | 18237 | -18% | -43% | 18089 | -31% | -57% | 17675 | -34% | -62% | 18% of 18248 | +5128% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5682 | 5674 | -13% | -39% | 5624 | -39% | -61% | 5476 | -41% | -65% | 23% of 5678 | +16297% |
| pass | 12581 | 12563 | -20% | -44% | 12465 | -27% | -56% | 12199 | -31% | -61% | 16% of 12570 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14020 | 14000 | -20% | -51% | 13867 | -34% | -61% | 13505 | -37% | -65% | 17% of 14008 | +102% |
| yes | 4243 | 4237 | -11% | -2% | 4222 | -23% | -9% | 4170 | -27% | -19% | 23% of 4240 | +21638% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13407 | 13386 | -18% | -49% | 13270 | -32% | -59% | 12930 | -35% | -63% | 17% of 13397 | +102% |
| yes | 4830 | 4825 | -17% | -8% | 4793 | -30% | -31% | 4719 | -34% | -47% | 22% of 4825 | +19073% |
