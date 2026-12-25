# Coin tracker

Updated 2026-12-25 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17581 (each once, at first sight)
- Scam filter: 12132 pass, 5449 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4692 | 4686 | -17% | -7% | 4661 | -29% | -29% | 4585 | -33% | -44% | 21% of 4686 | +19611% |
| soltracker | 11935 | 11904 | -18% | -51% | 11786 | -32% | -60% | 11461 | -34% | -64% | 16% of 11911 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17581 | 17541 | -17% | -43% | 17399 | -31% | -57% | 16999 | -34% | -62% | 18% of 17552 | +5328% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5449 | 5436 | -13% | -38% | 5372 | -39% | -60% | 5222 | -40% | -65% | 23% of 5440 | +17057% |
| pass | 12132 | 12105 | -19% | -44% | 12027 | -27% | -56% | 11777 | -31% | -61% | 16% of 12112 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13430 | 13394 | -19% | -51% | 13269 | -33% | -61% | 12924 | -36% | -65% | 17% of 13402 | +104% |
| yes | 4151 | 4147 | -10% | -2% | 4130 | -23% | -9% | 4075 | -27% | -18% | 23% of 4150 | +22118% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12863 | 12829 | -17% | -49% | 12712 | -31% | -59% | 12388 | -34% | -63% | 17% of 12840 | +104% |
| yes | 4692 | 4686 | -17% | -7% | 4661 | -29% | -29% | 4585 | -33% | -44% | 21% of 4686 | +19611% |
