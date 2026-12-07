# Coin tracker

Updated 2026-12-07 02:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6364 (each once, at first sight)
- Scam filter: 4605 pass, 1759 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1144 | 1133 | -9% | -9% | 1113 | -34% | -36% | 983 | -39% | -49% | 35% of 1137 | +69% |
| jup_trend | 2377 | 2371 | -10% | -1% | 2325 | -15% | -3% | 2237 | -20% | -6% | 12% of 2371 | +39232% |
| soltracker | 3006 | 2984 | -15% | -49% | 2887 | -27% | -60% | 2640 | -39% | -64% | 15% of 2987 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6364 | 6325 | -13% | -13% | 6164 | -23% | -41% | 5718 | -31% | -51% | 17% of 6332 | +14857% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1759 | 1752 | -5% | -2% | 1719 | -30% | -24% | 1583 | -31% | -35% | 20% of 1753 | +53058% |
| pass | 4605 | 4573 | -15% | -20% | 4445 | -20% | -45% | 4135 | -31% | -53% | 16% of 4579 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3835 | 3808 | -16% | -47% | 3687 | -28% | -59% | 3343 | -40% | -64% | 17% of 3812 | +107% |
| yes | 2529 | 2517 | -7% | -0% | 2477 | -15% | -3% | 2375 | -18% | -6% | 17% of 2520 | +36825% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3973 | 3940 | -14% | -40% | 3825 | -28% | -56% | 3467 | -38% | -61% | 20% of 3947 | +104% |
| yes | 2377 | 2371 | -10% | -1% | 2325 | -15% | -3% | 2237 | -20% | -6% | 12% of 2371 | +39232% |
