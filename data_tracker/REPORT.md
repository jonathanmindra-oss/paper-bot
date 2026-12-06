# Coin tracker

Updated 2026-12-06 11:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5917 (each once, at first sight)
- Scam filter: 4277 pass, 1640 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1047 | 1029 | -8% | -8% | 1009 | -33% | -32% | 870 | -39% | -47% | 35% of 1033 | +66% |
| jup_trend | 2267 | 2265 | -10% | -1% | 2250 | -16% | -3% | 2130 | -20% | -6% | 11% of 2265 | +40535% |
| soltracker | 2753 | 2743 | -15% | -50% | 2682 | -26% | -59% | 2386 | -39% | -64% | 14% of 2746 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5917 | 5888 | -12% | -11% | 5795 | -22% | -38% | 5254 | -30% | -51% | 17% of 5895 | +15796% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1640 | 1632 | -5% | -2% | 1603 | -29% | -19% | 1446 | -30% | -33% | 18% of 1633 | +56885% |
| pass | 4277 | 4256 | -15% | -18% | 4192 | -20% | -42% | 3808 | -30% | -52% | 16% of 4262 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3495 | 3473 | -16% | -47% | 3403 | -28% | -59% | 3007 | -40% | -64% | 17% of 3477 | +106% |
| yes | 2422 | 2415 | -7% | -0% | 2392 | -14% | -3% | 2247 | -18% | -6% | 16% of 2418 | +38131% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3636 | 3609 | -13% | -40% | 3531 | -26% | -56% | 3110 | -38% | -61% | 20% of 3616 | +103% |
| yes | 2267 | 2265 | -10% | -1% | 2250 | -16% | -3% | 2130 | -20% | -6% | 11% of 2265 | +40535% |
