# Coin tracker

Updated 2026-12-26 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17693 (each once, at first sight)
- Scam filter: 12212 pass, 5481 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4723 | 4718 | -17% | -7% | 4681 | -29% | -29% | 4608 | -34% | -44% | 21% of 4718 | +19528% |
| soltracker | 12020 | 11994 | -18% | -51% | 11883 | -32% | -60% | 11538 | -34% | -64% | 16% of 12001 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17693 | 17659 | -17% | -43% | 17515 | -31% | -57% | 17098 | -34% | -62% | 18% of 17670 | +5294% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5481 | 5470 | -13% | -38% | 5428 | -39% | -60% | 5254 | -40% | -65% | 23% of 5474 | +16882% |
| pass | 12212 | 12189 | -19% | -44% | 12087 | -27% | -56% | 11844 | -31% | -61% | 16% of 12196 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13517 | 13489 | -20% | -51% | 13371 | -33% | -61% | 13010 | -36% | -65% | 17% of 13497 | +103% |
| yes | 4176 | 4170 | -10% | -2% | 4144 | -23% | -9% | 4088 | -27% | -18% | 23% of 4173 | +22044% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12944 | 12915 | -17% | -49% | 12808 | -31% | -59% | 12464 | -34% | -63% | 17% of 12926 | +103% |
| yes | 4723 | 4718 | -17% | -7% | 4681 | -29% | -29% | 4608 | -34% | -44% | 21% of 4718 | +19528% |
