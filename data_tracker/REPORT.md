# Coin tracker

Updated 2026-12-21 12:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14775 (each once, at first sight)
- Scam filter: 10385 pass, 4390 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4138 | 4134 | -16% | -4% | 4121 | -27% | -18% | 4043 | -32% | -30% | 20% of 4134 | +22168% |
| soltracker | 9654 | 9632 | -18% | -51% | 9570 | -30% | -60% | 9162 | -32% | -64% | 16% of 9639 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14775 | 14745 | -17% | -39% | 14671 | -29% | -56% | 14191 | -32% | -61% | 18% of 14756 | +6300% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4390 | 4383 | -11% | -31% | 4354 | -37% | -60% | 4183 | -38% | -65% | 23% of 4387 | +21019% |
| pass | 10385 | 10362 | -19% | -41% | 10317 | -26% | -55% | 10008 | -30% | -60% | 16% of 10369 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11001 | 10976 | -19% | -51% | 10911 | -32% | -61% | 10478 | -34% | -65% | 17% of 10984 | +104% |
| yes | 3774 | 3769 | -10% | -1% | 3760 | -22% | -7% | 3713 | -27% | -14% | 23% of 3772 | +24285% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10611 | 10585 | -17% | -48% | 10524 | -30% | -59% | 10122 | -32% | -63% | 18% of 10596 | +104% |
| yes | 4138 | 4134 | -16% | -4% | 4121 | -27% | -18% | 4043 | -32% | -30% | 20% of 4134 | +22168% |
