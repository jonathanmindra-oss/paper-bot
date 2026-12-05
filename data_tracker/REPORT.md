# Coin tracker

Updated 2026-12-05 22:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5582 (each once, at first sight)
- Scam filter: 4045 pass, 1537 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 945 | 934 | -7% | -7% | 891 | -32% | -29% | 810 | -41% | -51% | 34% of 938 | +65% |
| jup_trend | 2211 | 2203 | -10% | -1% | 2167 | -16% | -3% | 2011 | -20% | -6% | 11% of 2203 | +42085% |
| soltracker | 2565 | 2546 | -15% | -49% | 2462 | -24% | -59% | 2173 | -38% | -64% | 14% of 2549 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5582 | 5544 | -12% | -9% | 5387 | -21% | -35% | 4865 | -30% | -51% | 16% of 5551 | +16986% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1537 | 1528 | -5% | -2% | 1490 | -28% | -15% | 1360 | -30% | -33% | 17% of 1529 | +61188% |
| pass | 4045 | 4016 | -14% | -16% | 3897 | -18% | -41% | 3505 | -30% | -52% | 15% of 4022 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3240 | 3214 | -16% | -47% | 3098 | -27% | -59% | 2748 | -39% | -64% | 16% of 3218 | +109% |
| yes | 2342 | 2330 | -7% | -0% | 2289 | -13% | -3% | 2117 | -18% | -6% | 15% of 2333 | +39843% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3357 | 3327 | -13% | -40% | 3206 | -24% | -56% | 2840 | -37% | -62% | 19% of 3334 | +106% |
| yes | 2211 | 2203 | -10% | -1% | 2167 | -16% | -3% | 2011 | -20% | -6% | 11% of 2203 | +42085% |
