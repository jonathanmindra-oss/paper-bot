# Coin tracker

Updated 2026-12-19 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13752 (each once, at first sight)
- Scam filter: 9725 pass, 4027 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3959 | 3956 | -16% | -3% | 3941 | -27% | -15% | 3861 | -32% | -27% | 19% of 3956 | +23177% |
| soltracker | 8799 | 8766 | -19% | -51% | 8676 | -31% | -60% | 8384 | -36% | -64% | 16% of 8773 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13752 | 13712 | -17% | -38% | 13608 | -29% | -56% | 13241 | -35% | -61% | 18% of 13723 | +6784% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4027 | 4007 | -12% | -30% | 3966 | -39% | -60% | 3831 | -42% | -65% | 23% of 4011 | +23060% |
| pass | 9725 | 9705 | -19% | -40% | 9642 | -25% | -55% | 9410 | -32% | -60% | 16% of 9712 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10095 | 10059 | -20% | -51% | 9963 | -32% | -61% | 9653 | -38% | -65% | 17% of 10067 | +103% |
| yes | 3657 | 3653 | -9% | -1% | 3645 | -22% | -6% | 3588 | -26% | -13% | 22% of 3656 | +25049% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9767 | 9730 | -18% | -48% | 9641 | -30% | -59% | 9354 | -36% | -63% | 18% of 9741 | +103% |
| yes | 3959 | 3956 | -16% | -3% | 3941 | -27% | -15% | 3861 | -32% | -27% | 19% of 3956 | +23177% |
