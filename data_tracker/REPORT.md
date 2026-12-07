# Coin tracker

Updated 2026-12-07 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6452 (each once, at first sight)
- Scam filter: 4679 pass, 1773 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1170 | 1149 | -9% | -9% | 1127 | -34% | -36% | 1009 | -40% | -49% | 36% of 1153 | +68% |
| jup_trend | 2398 | 2389 | -11% | -1% | 2352 | -15% | -3% | 2250 | -20% | -6% | 12% of 2389 | +38782% |
| soltracker | 3047 | 3026 | -15% | -49% | 2940 | -27% | -59% | 2682 | -39% | -64% | 15% of 3029 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6452 | 6401 | -13% | -13% | 6256 | -23% | -41% | 5795 | -31% | -51% | 17% of 6408 | +14640% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1773 | 1766 | -5% | -2% | 1736 | -30% | -24% | 1603 | -31% | -38% | 20% of 1767 | +52541% |
| pass | 4679 | 4635 | -16% | -20% | 4520 | -20% | -45% | 4192 | -31% | -53% | 16% of 4641 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3894 | 3862 | -16% | -47% | 3759 | -29% | -59% | 3403 | -40% | -64% | 17% of 3866 | +107% |
| yes | 2558 | 2539 | -7% | -0% | 2497 | -15% | -3% | 2392 | -18% | -6% | 17% of 2542 | +36531% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4040 | 3998 | -14% | -40% | 3890 | -28% | -56% | 3531 | -38% | -61% | 20% of 4005 | +103% |
| yes | 2398 | 2389 | -11% | -1% | 2352 | -15% | -3% | 2250 | -20% | -6% | 12% of 2389 | +38782% |
