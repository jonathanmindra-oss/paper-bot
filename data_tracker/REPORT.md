# Coin tracker

Updated 2026-12-25 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17600 (each once, at first sight)
- Scam filter: 12144 pass, 5456 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4698 | 4689 | -17% | -7% | 4664 | -29% | -29% | 4587 | -33% | -44% | 21% of 4689 | +19598% |
| soltracker | 11949 | 11916 | -18% | -51% | 11798 | -32% | -60% | 11477 | -34% | -64% | 16% of 11923 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17600 | 17555 | -17% | -43% | 17414 | -31% | -57% | 17017 | -34% | -62% | 18% of 17566 | +5324% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5456 | 5441 | -13% | -38% | 5375 | -39% | -60% | 5228 | -40% | -65% | 23% of 5445 | +17048% |
| pass | 12144 | 12114 | -19% | -44% | 12039 | -27% | -56% | 11789 | -31% | -61% | 16% of 12121 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13444 | 13408 | -19% | -51% | 13283 | -33% | -61% | 12940 | -36% | -65% | 17% of 13416 | +104% |
| yes | 4156 | 4147 | -10% | -2% | 4131 | -23% | -9% | 4077 | -27% | -18% | 23% of 4150 | +22113% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12876 | 12840 | -17% | -49% | 12724 | -31% | -59% | 12404 | -34% | -63% | 17% of 12851 | +104% |
| yes | 4698 | 4689 | -17% | -7% | 4664 | -29% | -29% | 4587 | -33% | -44% | 21% of 4689 | +19598% |
