# Coin tracker

Updated 2026-12-26 02:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17737 (each once, at first sight)
- Scam filter: 12240 pass, 5497 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4735 | 4728 | -17% | -7% | 4696 | -29% | -29% | 4620 | -34% | -45% | 21% of 4728 | +19466% |
| soltracker | 12052 | 12026 | -18% | -51% | 11944 | -32% | -60% | 11588 | -34% | -64% | 16% of 12033 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17737 | 17700 | -17% | -43% | 17589 | -31% | -57% | 17160 | -34% | -62% | 18% of 17711 | +5272% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5497 | 5482 | -13% | -38% | 5451 | -39% | -60% | 5279 | -40% | -65% | 23% of 5486 | +16811% |
| pass | 12240 | 12218 | -19% | -44% | 12138 | -27% | -56% | 11881 | -31% | -61% | 16% of 12225 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13555 | 13525 | -20% | -51% | 13438 | -33% | -61% | 13062 | -36% | -65% | 17% of 13533 | +103% |
| yes | 4182 | 4175 | -10% | -2% | 4151 | -23% | -9% | 4098 | -27% | -18% | 23% of 4178 | +22007% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12976 | 12946 | -17% | -49% | 12867 | -31% | -59% | 12514 | -34% | -63% | 17% of 12957 | +103% |
| yes | 4735 | 4728 | -17% | -7% | 4696 | -29% | -29% | 4620 | -34% | -45% | 21% of 4728 | +19466% |
