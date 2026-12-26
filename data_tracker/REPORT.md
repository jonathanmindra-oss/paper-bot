# Coin tracker

Updated 2026-12-26 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17852 (each once, at first sight)
- Scam filter: 12310 pass, 5542 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4758 | 4756 | -17% | -7% | 4734 | -29% | -30% | 4638 | -34% | -44% | 22% of 4756 | +19310% |
| soltracker | 12146 | 12112 | -18% | -51% | 12038 | -32% | -60% | 11681 | -34% | -64% | 16% of 12119 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17852 | 17813 | -17% | -43% | 17718 | -31% | -57% | 17271 | -34% | -62% | 18% of 17824 | +5234% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5542 | 5524 | -13% | -38% | 5488 | -39% | -60% | 5328 | -40% | -65% | 23% of 5528 | +16698% |
| pass | 12310 | 12289 | -19% | -44% | 12230 | -27% | -56% | 11943 | -31% | -61% | 16% of 12296 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13651 | 13616 | -19% | -51% | 13539 | -33% | -61% | 13156 | -36% | -65% | 17% of 13624 | +103% |
| yes | 4201 | 4197 | -10% | -2% | 4179 | -23% | -9% | 4115 | -27% | -18% | 23% of 4200 | +21860% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13068 | 13031 | -17% | -49% | 12958 | -31% | -59% | 12607 | -34% | -63% | 17% of 13042 | +103% |
| yes | 4758 | 4756 | -17% | -7% | 4734 | -29% | -30% | 4638 | -34% | -44% | 22% of 4756 | +19310% |
