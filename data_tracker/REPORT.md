# Coin tracker

Updated 2026-12-19 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13735 (each once, at first sight)
- Scam filter: 9717 pass, 4018 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3957 | 3951 | -15% | -3% | 3941 | -27% | -15% | 3856 | -32% | -27% | 19% of 3951 | +23177% |
| soltracker | 8784 | 8752 | -19% | -51% | 8669 | -31% | -60% | 8373 | -36% | -64% | 16% of 8759 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13735 | 13693 | -17% | -38% | 13601 | -29% | -56% | 13225 | -35% | -61% | 18% of 13704 | +6787% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4018 | 4002 | -12% | -30% | 3963 | -39% | -60% | 3825 | -42% | -65% | 23% of 4006 | +23077% |
| pass | 9717 | 9691 | -19% | -40% | 9638 | -25% | -55% | 9400 | -32% | -60% | 16% of 9698 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10078 | 10042 | -20% | -51% | 9956 | -32% | -61% | 9640 | -38% | -65% | 17% of 10050 | +103% |
| yes | 3657 | 3651 | -9% | -1% | 3645 | -22% | -6% | 3585 | -26% | -13% | 22% of 3654 | +25049% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9752 | 9716 | -17% | -48% | 9634 | -30% | -59% | 9343 | -36% | -63% | 18% of 9727 | +103% |
| yes | 3957 | 3951 | -15% | -3% | 3941 | -27% | -15% | 3856 | -32% | -27% | 19% of 3951 | +23177% |
