# Coin tracker

Updated 2026-12-26 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18099 (each once, at first sight)
- Scam filter: 12471 pass, 5628 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4794 | 4790 | -17% | -7% | 4768 | -30% | -31% | 4681 | -34% | -45% | 22% of 4790 | +19173% |
| soltracker | 12362 | 12341 | -19% | -51% | 12213 | -32% | -60% | 11884 | -35% | -64% | 16% of 12348 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18099 | 18070 | -18% | -43% | 17923 | -31% | -57% | 17516 | -34% | -62% | 18% of 18081 | +5175% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5628 | 5619 | -13% | -39% | 5562 | -39% | -61% | 5429 | -41% | -65% | 23% of 5623 | +16477% |
| pass | 12471 | 12451 | -19% | -44% | 12361 | -27% | -56% | 12087 | -31% | -61% | 16% of 12458 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13874 | 13851 | -20% | -51% | 13719 | -33% | -61% | 13372 | -36% | -65% | 17% of 13859 | +103% |
| yes | 4225 | 4219 | -11% | -2% | 4204 | -23% | -9% | 4144 | -27% | -18% | 23% of 4222 | +21731% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13279 | 13254 | -18% | -49% | 13129 | -31% | -59% | 12809 | -34% | -63% | 17% of 13265 | +103% |
| yes | 4794 | 4790 | -17% | -7% | 4768 | -30% | -31% | 4681 | -34% | -45% | 22% of 4790 | +19173% |
