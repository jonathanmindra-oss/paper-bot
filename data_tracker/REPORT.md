# Coin tracker

Updated 2026-12-25 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17375 (each once, at first sight)
- Scam filter: 12012 pass, 5363 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4652 | 4645 | -17% | -6% | 4632 | -30% | -29% | 4537 | -33% | -43% | 21% of 4645 | +19733% |
| soltracker | 11767 | 11739 | -18% | -51% | 11649 | -32% | -60% | 11268 | -34% | -64% | 16% of 11746 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17375 | 17336 | -17% | -43% | 17233 | -30% | -57% | 16759 | -33% | -62% | 18% of 17347 | +5379% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5363 | 5350 | -13% | -38% | 5317 | -39% | -60% | 5122 | -40% | -65% | 23% of 5354 | +17233% |
| pass | 12012 | 11986 | -19% | -44% | 11916 | -27% | -56% | 11637 | -30% | -61% | 16% of 11993 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13249 | 13217 | -19% | -51% | 13122 | -33% | -61% | 12716 | -35% | -65% | 17% of 13225 | +104% |
| yes | 4126 | 4119 | -10% | -2% | 4111 | -23% | -9% | 4043 | -26% | -17% | 23% of 4122 | +22220% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12697 | 12665 | -17% | -49% | 12575 | -31% | -59% | 12196 | -33% | -63% | 17% of 12676 | +104% |
| yes | 4652 | 4645 | -17% | -6% | 4632 | -30% | -29% | 4537 | -33% | -43% | 21% of 4645 | +19733% |
