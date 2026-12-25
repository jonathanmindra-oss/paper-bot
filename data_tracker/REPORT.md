# Coin tracker

Updated 2026-12-25 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17623 (each once, at first sight)
- Scam filter: 12159 pass, 5464 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4705 | 4694 | -17% | -7% | 4669 | -29% | -29% | 4593 | -33% | -44% | 21% of 4694 | +19577% |
| soltracker | 11966 | 11928 | -18% | -51% | 11807 | -32% | -60% | 11492 | -34% | -64% | 16% of 11935 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17623 | 17572 | -17% | -43% | 17428 | -31% | -57% | 17038 | -34% | -62% | 18% of 17583 | +5320% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5464 | 5445 | -13% | -38% | 5381 | -39% | -60% | 5235 | -40% | -65% | 23% of 5449 | +17029% |
| pass | 12159 | 12127 | -19% | -44% | 12047 | -27% | -56% | 11803 | -31% | -61% | 16% of 12134 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13461 | 13422 | -19% | -51% | 13293 | -33% | -61% | 12959 | -36% | -65% | 17% of 13430 | +104% |
| yes | 4162 | 4150 | -10% | -2% | 4135 | -23% | -9% | 4079 | -27% | -18% | 23% of 4153 | +22091% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12892 | 12852 | -17% | -49% | 12733 | -31% | -59% | 12419 | -34% | -63% | 17% of 12863 | +104% |
| yes | 4705 | 4694 | -17% | -7% | 4669 | -29% | -29% | 4593 | -33% | -44% | 21% of 4694 | +19577% |
