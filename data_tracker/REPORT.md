# Coin tracker

Updated 2026-12-05 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5583 (each once, at first sight)
- Scam filter: 4046 pass, 1537 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 946 | 935 | -7% | -7% | 892 | -32% | -29% | 811 | -41% | -51% | 34% of 939 | +65% |
| jup_trend | 2211 | 2206 | -10% | -1% | 2168 | -16% | -3% | 2013 | -20% | -6% | 11% of 2206 | +42065% |
| soltracker | 2565 | 2546 | -15% | -49% | 2462 | -24% | -59% | 2186 | -38% | -64% | 14% of 2549 | +121% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5583 | 5548 | -12% | -9% | 5389 | -21% | -35% | 4881 | -30% | -51% | 16% of 5555 | +16980% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1537 | 1529 | -5% | -2% | 1492 | -28% | -15% | 1361 | -30% | -33% | 17% of 1530 | +61106% |
| pass | 4046 | 4019 | -14% | -16% | 3897 | -18% | -41% | 3520 | -30% | -52% | 15% of 4025 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3241 | 3215 | -16% | -47% | 3099 | -27% | -59% | 2762 | -39% | -64% | 16% of 3219 | +109% |
| yes | 2342 | 2333 | -7% | -0% | 2290 | -13% | -3% | 2119 | -18% | -6% | 15% of 2336 | +39826% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3358 | 3328 | -13% | -40% | 3207 | -24% | -56% | 2854 | -37% | -62% | 19% of 3335 | +106% |
| yes | 2211 | 2206 | -10% | -1% | 2168 | -16% | -3% | 2013 | -20% | -6% | 11% of 2206 | +42065% |
