# Coin tracker

Updated 2026-12-21 12:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14797 (each once, at first sight)
- Scam filter: 10400 pass, 4397 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4139 | 4137 | -17% | -4% | 4127 | -28% | -18% | 4045 | -32% | -30% | 20% of 4137 | +22136% |
| soltracker | 9675 | 9647 | -18% | -51% | 9574 | -30% | -60% | 9175 | -32% | -64% | 16% of 9654 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14797 | 14763 | -17% | -39% | 14680 | -29% | -56% | 14206 | -32% | -61% | 18% of 14774 | +6296% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4397 | 4386 | -11% | -31% | 4357 | -37% | -60% | 4190 | -38% | -65% | 23% of 4390 | +21004% |
| pass | 10400 | 10377 | -19% | -41% | 10323 | -26% | -55% | 10016 | -30% | -60% | 16% of 10384 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11022 | 10993 | -19% | -51% | 10917 | -32% | -61% | 10491 | -34% | -65% | 17% of 11001 | +104% |
| yes | 3775 | 3770 | -10% | -1% | 3763 | -22% | -7% | 3715 | -27% | -14% | 23% of 3773 | +24266% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10632 | 10600 | -17% | -48% | 10527 | -30% | -59% | 10135 | -32% | -63% | 18% of 10611 | +104% |
| yes | 4139 | 4137 | -17% | -4% | 4127 | -28% | -18% | 4045 | -32% | -30% | 20% of 4137 | +22136% |
