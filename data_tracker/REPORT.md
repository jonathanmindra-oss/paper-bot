# Coin tracker

Updated 2026-12-25 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17670 (each once, at first sight)
- Scam filter: 12196 pass, 5474 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4718 | 4708 | -17% | -7% | 4676 | -29% | -29% | 4604 | -34% | -44% | 21% of 4708 | +19549% |
| soltracker | 12001 | 11978 | -18% | -51% | 11854 | -32% | -60% | 11523 | -34% | -64% | 16% of 11985 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17670 | 17633 | -17% | -43% | 17482 | -31% | -57% | 17079 | -34% | -62% | 18% of 17644 | +5303% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5474 | 5466 | -13% | -38% | 5414 | -39% | -60% | 5248 | -40% | -65% | 23% of 5470 | +16925% |
| pass | 12196 | 12167 | -19% | -44% | 12068 | -27% | -56% | 11831 | -31% | -61% | 16% of 12174 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13497 | 13473 | -20% | -51% | 13342 | -33% | -61% | 12994 | -36% | -65% | 17% of 13481 | +103% |
| yes | 4173 | 4160 | -10% | -2% | 4140 | -23% | -9% | 4085 | -27% | -18% | 23% of 4163 | +22065% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12926 | 12899 | -17% | -49% | 12780 | -31% | -59% | 12449 | -34% | -63% | 17% of 12910 | +103% |
| yes | 4718 | 4708 | -17% | -7% | 4676 | -29% | -29% | 4604 | -34% | -44% | 21% of 4708 | +19549% |
