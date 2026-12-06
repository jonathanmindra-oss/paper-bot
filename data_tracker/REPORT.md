# Coin tracker

Updated 2026-12-06 06:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5811 (each once, at first sight)
- Scam filter: 4205 pass, 1606 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1015 | 1006 | -8% | -8% | 949 | -32% | -30% | 843 | -39% | -49% | 34% of 1010 | +64% |
| jup_trend | 2251 | 2247 | -10% | -1% | 2225 | -16% | -3% | 2099 | -20% | -7% | 11% of 2247 | +40989% |
| soltracker | 2692 | 2670 | -15% | -50% | 2597 | -25% | -59% | 2321 | -38% | -64% | 14% of 2673 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5811 | 5777 | -12% | -10% | 5630 | -22% | -37% | 5132 | -30% | -51% | 16% of 5784 | +16256% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1606 | 1598 | -5% | -2% | 1551 | -28% | -18% | 1425 | -30% | -33% | 18% of 1599 | +58786% |
| pass | 4205 | 4179 | -15% | -18% | 4079 | -19% | -42% | 3707 | -30% | -52% | 16% of 4185 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3415 | 3386 | -16% | -47% | 3274 | -27% | -59% | 2927 | -39% | -64% | 17% of 3390 | +107% |
| yes | 2396 | 2391 | -7% | -0% | 2356 | -13% | -3% | 2205 | -18% | -6% | 16% of 2394 | +38712% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3546 | 3516 | -14% | -40% | 3391 | -25% | -56% | 3019 | -37% | -61% | 20% of 3523 | +104% |
| yes | 2251 | 2247 | -10% | -1% | 2225 | -16% | -3% | 2099 | -20% | -7% | 11% of 2247 | +40989% |
