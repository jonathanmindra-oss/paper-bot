# Coin tracker

Updated 2026-12-25 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17524 (each once, at first sight)
- Scam filter: 12092 pass, 5432 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4681 | 4676 | -17% | -6% | 4651 | -29% | -29% | 4570 | -33% | -44% | 21% of 4676 | +19653% |
| soltracker | 11888 | 11852 | -18% | -51% | 11750 | -32% | -60% | 11402 | -34% | -64% | 16% of 11859 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17524 | 17480 | -17% | -43% | 17353 | -30% | -57% | 16925 | -34% | -62% | 18% of 17491 | +5342% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5432 | 5414 | -13% | -38% | 5354 | -39% | -60% | 5190 | -40% | -65% | 23% of 5418 | +17114% |
| pass | 12092 | 12066 | -19% | -44% | 11999 | -27% | -56% | 11735 | -31% | -61% | 16% of 12073 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13377 | 13340 | -19% | -51% | 13231 | -33% | -61% | 12859 | -36% | -65% | 17% of 13348 | +104% |
| yes | 4147 | 4140 | -10% | -2% | 4122 | -23% | -9% | 4066 | -27% | -17% | 23% of 4143 | +22161% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12817 | 12778 | -17% | -49% | 12676 | -31% | -59% | 12329 | -34% | -63% | 17% of 12789 | +104% |
| yes | 4681 | 4676 | -17% | -6% | 4651 | -29% | -29% | 4570 | -33% | -44% | 21% of 4676 | +19653% |
