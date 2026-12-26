# Coin tracker

Updated 2026-12-26 03:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17759 (each once, at first sight)
- Scam filter: 12254 pass, 5505 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4742 | 4735 | -17% | -7% | 4705 | -29% | -30% | 4623 | -34% | -45% | 21% of 4735 | +19428% |
| soltracker | 12068 | 12045 | -18% | -51% | 11971 | -32% | -60% | 11607 | -34% | -64% | 16% of 12052 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17759 | 17726 | -17% | -43% | 17624 | -31% | -57% | 17182 | -34% | -62% | 18% of 17737 | +5261% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5505 | 5493 | -13% | -38% | 5463 | -39% | -60% | 5292 | -40% | -65% | 23% of 5497 | +16774% |
| pass | 12254 | 12233 | -19% | -44% | 12161 | -27% | -56% | 11890 | -31% | -61% | 16% of 12240 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13570 | 13547 | -20% | -51% | 13465 | -33% | -61% | 13081 | -36% | -65% | 17% of 13555 | +103% |
| yes | 4189 | 4179 | -10% | -2% | 4159 | -23% | -9% | 4101 | -27% | -18% | 23% of 4182 | +21965% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12991 | 12965 | -17% | -49% | 12893 | -31% | -59% | 12533 | -34% | -63% | 17% of 12976 | +103% |
| yes | 4742 | 4735 | -17% | -7% | 4705 | -29% | -30% | 4623 | -34% | -45% | 21% of 4735 | +19428% |
