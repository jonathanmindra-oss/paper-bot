# Coin tracker

Updated 2026-12-26 05:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17777 (each once, at first sight)
- Scam filter: 12267 pass, 5510 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4745 | 4743 | -17% | -7% | 4713 | -29% | -30% | 4627 | -34% | -45% | 21% of 4743 | +19395% |
| soltracker | 12083 | 12061 | -18% | -51% | 11987 | -32% | -60% | 11626 | -34% | -64% | 16% of 12068 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17777 | 17749 | -17% | -43% | 17647 | -31% | -57% | 17205 | -34% | -62% | 18% of 17760 | +5255% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5510 | 5501 | -13% | -38% | 5467 | -39% | -61% | 5305 | -40% | -65% | 23% of 5505 | +16762% |
| pass | 12267 | 12248 | -19% | -44% | 12180 | -27% | -56% | 11900 | -31% | -61% | 16% of 12255 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13586 | 13562 | -20% | -51% | 13482 | -33% | -61% | 13100 | -36% | -65% | 17% of 13570 | +103% |
| yes | 4191 | 4187 | -10% | -2% | 4165 | -23% | -9% | 4105 | -27% | -18% | 23% of 4190 | +21933% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13006 | 12980 | -17% | -49% | 12908 | -31% | -59% | 12552 | -34% | -63% | 17% of 12991 | +103% |
| yes | 4745 | 4743 | -17% | -7% | 4713 | -29% | -30% | 4627 | -34% | -45% | 21% of 4743 | +19395% |
