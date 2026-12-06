# Coin tracker

Updated 2026-12-06 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6245 (each once, at first sight)
- Scam filter: 4511 pass, 1734 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1129 | 1117 | -9% | -10% | 1090 | -34% | -36% | 945 | -39% | -47% | 35% of 1121 | +69% |
| jup_trend | 2348 | 2334 | -10% | -1% | 2292 | -15% | -3% | 2219 | -20% | -6% | 12% of 2334 | +39796% |
| soltracker | 2931 | 2904 | -15% | -49% | 2822 | -27% | -60% | 2576 | -38% | -64% | 15% of 2907 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6245 | 6192 | -13% | -12% | 6048 | -23% | -40% | 5600 | -30% | -51% | 17% of 6199 | +15141% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1734 | 1727 | -6% | -2% | 1683 | -30% | -23% | 1542 | -30% | -33% | 19% of 1728 | +54190% |
| pass | 4511 | 4465 | -15% | -19% | 4365 | -20% | -44% | 4058 | -30% | -53% | 16% of 4471 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3747 | 3707 | -16% | -47% | 3600 | -28% | -59% | 3252 | -39% | -64% | 17% of 3711 | +107% |
| yes | 2498 | 2485 | -7% | -0% | 2448 | -14% | -3% | 2348 | -18% | -6% | 17% of 2488 | +37261% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3883 | 3844 | -14% | -40% | 3742 | -27% | -56% | 3367 | -37% | -61% | 20% of 3851 | +104% |
| yes | 2348 | 2334 | -10% | -1% | 2292 | -15% | -3% | 2219 | -20% | -6% | 12% of 2334 | +39796% |
