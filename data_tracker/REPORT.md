# Coin tracker

Updated 2026-12-20 20:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14424 (each once, at first sight)
- Scam filter: 10163 pass, 4261 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4076 | 4072 | -16% | -4% | 4048 | -28% | -17% | 3977 | -32% | -29% | 20% of 4072 | +22565% |
| soltracker | 9361 | 9328 | -19% | -51% | 9207 | -30% | -60% | 8862 | -34% | -64% | 16% of 9335 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14424 | 14384 | -17% | -39% | 14241 | -29% | -56% | 13828 | -33% | -61% | 18% of 14395 | +6487% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4261 | 4245 | -12% | -31% | 4202 | -37% | -60% | 4057 | -38% | -65% | 23% of 4249 | +21774% |
| pass | 10163 | 10139 | -19% | -41% | 10039 | -26% | -55% | 9771 | -31% | -60% | 16% of 10146 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10693 | 10657 | -20% | -51% | 10524 | -32% | -61% | 10160 | -35% | -65% | 17% of 10665 | +104% |
| yes | 3731 | 3727 | -10% | -1% | 3717 | -22% | -6% | 3668 | -26% | -14% | 22% of 3730 | +24565% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10322 | 10286 | -17% | -48% | 10167 | -30% | -59% | 9825 | -33% | -63% | 18% of 10297 | +104% |
| yes | 4076 | 4072 | -16% | -4% | 4048 | -28% | -17% | 3977 | -32% | -29% | 20% of 4072 | +22565% |
