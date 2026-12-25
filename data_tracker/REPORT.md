# Coin tracker

Updated 2026-12-25 17:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17491 (each once, at first sight)
- Scam filter: 12073 pass, 5418 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4676 | 4670 | -17% | -6% | 4643 | -29% | -29% | 4565 | -33% | -43% | 21% of 4670 | +19687% |
| soltracker | 11859 | 11819 | -18% | -51% | 11731 | -32% | -60% | 11364 | -34% | -64% | 16% of 11826 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17491 | 17441 | -17% | -43% | 17326 | -30% | -57% | 16882 | -33% | -62% | 18% of 17452 | +5351% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5418 | 5391 | -13% | -38% | 5345 | -39% | -60% | 5175 | -40% | -65% | 23% of 5395 | +17143% |
| pass | 12073 | 12050 | -19% | -44% | 11981 | -27% | -56% | 11707 | -31% | -61% | 16% of 12057 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13348 | 13306 | -19% | -51% | 13208 | -33% | -61% | 12819 | -36% | -65% | 17% of 13314 | +104% |
| yes | 4143 | 4135 | -10% | -2% | 4118 | -23% | -9% | 4063 | -27% | -17% | 23% of 4138 | +22182% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12789 | 12745 | -17% | -49% | 12657 | -31% | -59% | 12291 | -34% | -63% | 17% of 12756 | +104% |
| yes | 4676 | 4670 | -17% | -6% | 4643 | -29% | -29% | 4565 | -33% | -43% | 21% of 4670 | +19687% |
