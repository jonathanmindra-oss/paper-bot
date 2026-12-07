# Coin tracker

Updated 2026-12-07 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6353 (each once, at first sight)
- Scam filter: 4597 pass, 1756 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1143 | 1133 | -9% | -9% | 1113 | -34% | -36% | 979 | -39% | -49% | 35% of 1137 | +69% |
| jup_trend | 2377 | 2370 | -10% | -1% | 2323 | -15% | -3% | 2237 | -20% | -6% | 12% of 2370 | +39265% |
| soltracker | 2996 | 2984 | -15% | -49% | 2878 | -27% | -60% | 2640 | -39% | -64% | 15% of 2987 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6353 | 6324 | -12% | -13% | 6153 | -23% | -41% | 5714 | -31% | -51% | 17% of 6331 | +14884% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1756 | 1751 | -5% | -2% | 1718 | -30% | -24% | 1580 | -31% | -36% | 20% of 1752 | +53089% |
| pass | 4597 | 4573 | -15% | -20% | 4435 | -20% | -44% | 4134 | -31% | -53% | 16% of 4579 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3825 | 3808 | -16% | -47% | 3678 | -28% | -59% | 3340 | -40% | -64% | 17% of 3812 | +107% |
| yes | 2528 | 2516 | -7% | -0% | 2475 | -15% | -3% | 2374 | -18% | -6% | 17% of 2519 | +36855% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3962 | 3940 | -14% | -40% | 3816 | -28% | -56% | 3463 | -38% | -61% | 20% of 3947 | +104% |
| yes | 2377 | 2370 | -10% | -1% | 2323 | -15% | -3% | 2237 | -20% | -6% | 12% of 2370 | +39265% |
