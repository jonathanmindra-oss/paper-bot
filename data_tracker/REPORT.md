# Coin tracker

Updated 2026-12-07 04:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6406 (each once, at first sight)
- Scam filter: 4639 pass, 1767 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1152 | 1141 | -9% | -9% | 1120 | -34% | -36% | 1001 | -40% | -49% | 35% of 1145 | +68% |
| jup_trend | 2388 | 2381 | -11% | -1% | 2336 | -15% | -3% | 2246 | -20% | -6% | 12% of 2381 | +39047% |
| soltracker | 3029 | 3014 | -15% | -49% | 2912 | -27% | -60% | 2664 | -39% | -64% | 15% of 3017 | +116% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6406 | 6373 | -13% | -13% | 6205 | -23% | -41% | 5766 | -31% | -51% | 17% of 6380 | +14760% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1767 | 1762 | -5% | -2% | 1728 | -30% | -24% | 1593 | -31% | -36% | 20% of 1763 | +52782% |
| pass | 4639 | 4611 | -16% | -20% | 4477 | -20% | -45% | 4173 | -31% | -53% | 16% of 4617 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3866 | 3844 | -16% | -47% | 3717 | -28% | -59% | 3376 | -40% | -64% | 17% of 3848 | +106% |
| yes | 2540 | 2529 | -7% | -0% | 2488 | -15% | -3% | 2390 | -18% | -6% | 17% of 2532 | +36663% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4004 | 3978 | -14% | -40% | 3855 | -28% | -56% | 3506 | -38% | -61% | 20% of 3985 | +103% |
| yes | 2388 | 2381 | -11% | -1% | 2336 | -15% | -3% | 2246 | -20% | -6% | 12% of 2381 | +39047% |
