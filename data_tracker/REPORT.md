# Coin tracker

Updated 2026-12-26 01:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17712 (each once, at first sight)
- Scam filter: 12226 pass, 5486 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4729 | 4725 | -17% | -7% | 4689 | -29% | -29% | 4615 | -34% | -45% | 21% of 4725 | +19495% |
| soltracker | 12033 | 12013 | -18% | -51% | 11918 | -32% | -60% | 11568 | -34% | -64% | 16% of 12020 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17712 | 17684 | -17% | -43% | 17557 | -31% | -57% | 17135 | -34% | -62% | 18% of 17695 | +5281% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5486 | 5477 | -13% | -38% | 5441 | -39% | -60% | 5270 | -40% | -65% | 23% of 5481 | +16841% |
| pass | 12226 | 12207 | -19% | -44% | 12116 | -27% | -56% | 11865 | -31% | -61% | 16% of 12214 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13533 | 13510 | -19% | -51% | 13410 | -33% | -61% | 13041 | -36% | -65% | 17% of 13518 | +103% |
| yes | 4179 | 4174 | -10% | -2% | 4147 | -23% | -9% | 4094 | -27% | -18% | 23% of 4177 | +22028% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12957 | 12933 | -17% | -49% | 12842 | -31% | -59% | 12494 | -34% | -63% | 17% of 12944 | +103% |
| yes | 4729 | 4725 | -17% | -7% | 4689 | -29% | -29% | 4615 | -34% | -45% | 21% of 4725 | +19495% |
