# Coin tracker

Updated 2026-12-25 14:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17397 (each once, at first sight)
- Scam filter: 12024 pass, 5373 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4658 | 4652 | -17% | -6% | 4637 | -29% | -29% | 4546 | -33% | -43% | 21% of 4652 | +19712% |
| soltracker | 11783 | 11760 | -18% | -51% | 11672 | -32% | -60% | 11294 | -34% | -64% | 16% of 11767 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17397 | 17364 | -17% | -43% | 17261 | -30% | -57% | 16793 | -33% | -62% | 18% of 17375 | +5370% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5373 | 5359 | -13% | -38% | 5324 | -39% | -60% | 5133 | -40% | -65% | 23% of 5363 | +17210% |
| pass | 12024 | 12005 | -19% | -44% | 11937 | -27% | -56% | 11660 | -30% | -61% | 16% of 12012 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13267 | 13241 | -19% | -51% | 13146 | -33% | -61% | 12744 | -35% | -65% | 17% of 13249 | +104% |
| yes | 4130 | 4123 | -10% | -2% | 4115 | -23% | -9% | 4049 | -27% | -17% | 23% of 4126 | +22199% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12713 | 12686 | -17% | -49% | 12598 | -31% | -59% | 12221 | -33% | -63% | 17% of 12697 | +104% |
| yes | 4658 | 4652 | -17% | -6% | 4637 | -29% | -29% | 4546 | -33% | -43% | 21% of 4652 | +19712% |
