# Coin tracker

Updated 2026-12-06 23:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6264 (each once, at first sight)
- Scam filter: 4527 pass, 1737 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1132 | 1123 | -10% | -10% | 1097 | -34% | -36% | 948 | -39% | -47% | 35% of 1127 | +68% |
| jup_trend | 2353 | 2343 | -10% | -1% | 2297 | -15% | -3% | 2223 | -20% | -6% | 12% of 2343 | +39709% |
| soltracker | 2942 | 2911 | -15% | -49% | 2831 | -27% | -60% | 2597 | -39% | -64% | 15% of 2914 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6264 | 6214 | -12% | -12% | 6068 | -23% | -40% | 5627 | -30% | -51% | 17% of 6221 | +15091% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1737 | 1728 | -6% | -2% | 1686 | -30% | -23% | 1549 | -30% | -34% | 19% of 1729 | +54094% |
| pass | 4527 | 4486 | -15% | -19% | 4382 | -20% | -44% | 4078 | -30% | -53% | 16% of 4492 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3762 | 3724 | -16% | -47% | 3615 | -28% | -59% | 3274 | -39% | -64% | 17% of 3728 | +107% |
| yes | 2502 | 2490 | -7% | -0% | 2453 | -15% | -3% | 2353 | -18% | -6% | 17% of 2493 | +37185% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3897 | 3857 | -14% | -40% | 3757 | -27% | -56% | 3390 | -37% | -61% | 20% of 3864 | +104% |
| yes | 2353 | 2343 | -10% | -1% | 2297 | -15% | -3% | 2223 | -20% | -6% | 12% of 2343 | +39709% |
