# Coin tracker

Updated 2026-12-06 23:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6249 (each once, at first sight)
- Scam filter: 4515 pass, 1734 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1130 | 1119 | -10% | -10% | 1091 | -34% | -36% | 946 | -39% | -47% | 35% of 1123 | +69% |
| jup_trend | 2351 | 2335 | -10% | -1% | 2293 | -15% | -3% | 2221 | -20% | -6% | 12% of 2335 | +39778% |
| soltracker | 2931 | 2904 | -15% | -49% | 2822 | -27% | -60% | 2589 | -39% | -64% | 15% of 2907 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6249 | 6195 | -13% | -12% | 6050 | -23% | -40% | 5615 | -30% | -51% | 17% of 6202 | +15136% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1734 | 1727 | -6% | -2% | 1683 | -30% | -23% | 1547 | -30% | -34% | 19% of 1728 | +54190% |
| pass | 4515 | 4468 | -15% | -19% | 4367 | -20% | -44% | 4068 | -30% | -53% | 16% of 4474 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3749 | 3708 | -16% | -47% | 3602 | -28% | -59% | 3265 | -39% | -64% | 17% of 3712 | +107% |
| yes | 2500 | 2487 | -7% | -0% | 2448 | -14% | -3% | 2350 | -18% | -6% | 17% of 2490 | +37261% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3884 | 3846 | -14% | -40% | 3743 | -27% | -56% | 3380 | -37% | -61% | 20% of 3853 | +104% |
| yes | 2351 | 2335 | -10% | -1% | 2293 | -15% | -3% | 2221 | -20% | -6% | 12% of 2335 | +39778% |
