# Coin tracker

Updated 2026-12-06 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5788 (each once, at first sight)
- Scam filter: 4188 pass, 1600 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1011 | 1001 | -8% | -8% | 946 | -32% | -30% | 841 | -39% | -49% | 35% of 1005 | +64% |
| jup_trend | 2250 | 2245 | -10% | -1% | 2221 | -16% | -3% | 2095 | -20% | -7% | 11% of 2245 | +41063% |
| soltracker | 2673 | 2655 | -15% | -49% | 2589 | -25% | -59% | 2318 | -38% | -64% | 14% of 2658 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5788 | 5756 | -12% | -10% | 5615 | -22% | -37% | 5123 | -30% | -51% | 16% of 5763 | +16300% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1600 | 1593 | -6% | -2% | 1547 | -28% | -18% | 1425 | -30% | -33% | 18% of 1594 | +58938% |
| pass | 4188 | 4163 | -15% | -17% | 4068 | -19% | -42% | 3698 | -30% | -52% | 16% of 4169 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3393 | 3367 | -16% | -47% | 3265 | -28% | -59% | 2921 | -39% | -64% | 17% of 3371 | +107% |
| yes | 2395 | 2389 | -7% | -0% | 2350 | -13% | -3% | 2202 | -18% | -6% | 16% of 2392 | +38810% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3524 | 3497 | -13% | -40% | 3380 | -26% | -56% | 3014 | -37% | -61% | 20% of 3504 | +104% |
| yes | 2250 | 2245 | -10% | -1% | 2221 | -16% | -3% | 2095 | -20% | -7% | 11% of 2245 | +41063% |
