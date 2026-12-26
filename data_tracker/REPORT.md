# Coin tracker

Updated 2026-12-26 05:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17778 (each once, at first sight)
- Scam filter: 12268 pass, 5510 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4746 | 4743 | -17% | -7% | 4714 | -29% | -30% | 4628 | -34% | -44% | 21% of 4743 | +19391% |
| soltracker | 12083 | 12068 | -18% | -51% | 11987 | -32% | -60% | 11626 | -34% | -64% | 16% of 12075 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17778 | 17756 | -17% | -43% | 17648 | -31% | -57% | 17206 | -34% | -62% | 18% of 17767 | +5254% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5510 | 5503 | -13% | -38% | 5467 | -39% | -61% | 5306 | -40% | -65% | 23% of 5507 | +16762% |
| pass | 12268 | 12253 | -19% | -44% | 12181 | -27% | -56% | 11900 | -31% | -61% | 16% of 12260 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13586 | 13569 | -20% | -51% | 13482 | -33% | -61% | 13100 | -36% | -65% | 17% of 13577 | +103% |
| yes | 4192 | 4187 | -10% | -2% | 4166 | -23% | -9% | 4106 | -27% | -18% | 23% of 4190 | +21928% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13006 | 12987 | -17% | -49% | 12908 | -31% | -59% | 12552 | -34% | -63% | 17% of 12998 | +103% |
| yes | 4746 | 4743 | -17% | -7% | 4714 | -29% | -30% | 4628 | -34% | -44% | 21% of 4743 | +19391% |
