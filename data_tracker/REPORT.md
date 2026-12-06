# Coin tracker

Updated 2026-12-06 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6202 (each once, at first sight)
- Scam filter: 4474 pass, 1728 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1123 | 1114 | -9% | -10% | 1083 | -34% | -36% | 942 | -39% | -47% | 35% of 1118 | +68% |
| jup_trend | 2335 | 2327 | -10% | -1% | 2288 | -15% | -3% | 2211 | -20% | -6% | 12% of 2327 | +39865% |
| soltracker | 2907 | 2886 | -15% | -49% | 2808 | -27% | -60% | 2563 | -38% | -64% | 15% of 2889 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6202 | 6166 | -12% | -12% | 6027 | -22% | -40% | 5577 | -30% | -51% | 17% of 6173 | +15193% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1728 | 1720 | -6% | -2% | 1676 | -30% | -23% | 1536 | -30% | -33% | 19% of 1721 | +54416% |
| pass | 4474 | 4446 | -15% | -19% | 4351 | -20% | -44% | 4041 | -30% | -52% | 16% of 4452 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3712 | 3688 | -16% | -47% | 3583 | -28% | -59% | 3238 | -39% | -64% | 17% of 3692 | +107% |
| yes | 2490 | 2478 | -7% | -0% | 2444 | -14% | -3% | 2339 | -18% | -6% | 17% of 2481 | +37322% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3853 | 3825 | -14% | -40% | 3725 | -27% | -56% | 3352 | -37% | -61% | 20% of 3832 | +104% |
| yes | 2335 | 2327 | -10% | -1% | 2288 | -15% | -3% | 2211 | -20% | -6% | 12% of 2327 | +39865% |
