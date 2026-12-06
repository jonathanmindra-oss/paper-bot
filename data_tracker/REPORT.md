# Coin tracker

Updated 2026-12-06 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6251 (each once, at first sight)
- Scam filter: 4517 pass, 1734 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1131 | 1120 | -10% | -10% | 1092 | -34% | -36% | 947 | -39% | -47% | 35% of 1124 | +69% |
| jup_trend | 2352 | 2336 | -10% | -1% | 2293 | -15% | -3% | 2221 | -20% | -6% | 12% of 2336 | +39778% |
| soltracker | 2931 | 2911 | -15% | -49% | 2822 | -27% | -60% | 2589 | -39% | -64% | 15% of 2914 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6251 | 6204 | -12% | -12% | 6051 | -23% | -40% | 5616 | -30% | -51% | 17% of 6211 | +15133% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1734 | 1728 | -6% | -2% | 1684 | -30% | -23% | 1548 | -30% | -34% | 19% of 1729 | +54158% |
| pass | 4517 | 4476 | -15% | -19% | 4367 | -20% | -44% | 4068 | -30% | -53% | 16% of 4482 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3751 | 3716 | -16% | -47% | 3602 | -28% | -59% | 3265 | -39% | -64% | 17% of 3720 | +107% |
| yes | 2500 | 2488 | -7% | -0% | 2449 | -14% | -3% | 2351 | -18% | -6% | 17% of 2491 | +37246% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3885 | 3854 | -14% | -40% | 3744 | -27% | -56% | 3381 | -37% | -61% | 20% of 3861 | +104% |
| yes | 2352 | 2336 | -10% | -1% | 2293 | -15% | -3% | 2221 | -20% | -6% | 12% of 2336 | +39778% |
