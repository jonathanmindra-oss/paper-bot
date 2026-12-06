# Coin tracker

Updated 2026-12-06 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6198 (each once, at first sight)
- Scam filter: 4470 pass, 1728 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1121 | 1113 | -9% | -10% | 1078 | -34% | -35% | 937 | -38% | -47% | 35% of 1117 | +68% |
| jup_trend | 2333 | 2325 | -10% | -1% | 2287 | -15% | -3% | 2210 | -20% | -6% | 12% of 2325 | +39882% |
| soltracker | 2907 | 2886 | -15% | -49% | 2808 | -27% | -60% | 2557 | -38% | -64% | 15% of 2889 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6198 | 6163 | -12% | -12% | 6021 | -22% | -40% | 5565 | -30% | -51% | 17% of 6170 | +15208% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1728 | 1719 | -6% | -2% | 1674 | -30% | -23% | 1532 | -30% | -33% | 19% of 1720 | +54481% |
| pass | 4470 | 4444 | -15% | -19% | 4347 | -20% | -44% | 4033 | -30% | -53% | 16% of 4450 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3710 | 3686 | -16% | -47% | 3580 | -28% | -59% | 3230 | -39% | -64% | 17% of 3690 | +108% |
| yes | 2488 | 2477 | -7% | -0% | 2441 | -14% | -3% | 2335 | -18% | -6% | 17% of 2480 | +37368% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3851 | 3824 | -14% | -40% | 3720 | -27% | -56% | 3341 | -37% | -61% | 20% of 3831 | +104% |
| yes | 2333 | 2325 | -10% | -1% | 2287 | -15% | -3% | 2210 | -20% | -6% | 12% of 2325 | +39882% |
