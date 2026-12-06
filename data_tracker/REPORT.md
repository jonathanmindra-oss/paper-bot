# Coin tracker

Updated 2026-12-06 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6092 (each once, at first sight)
- Scam filter: 4399 pass, 1693 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1104 | 1092 | -9% | -9% | 1049 | -33% | -34% | 911 | -39% | -47% | 35% of 1096 | +67% |
| jup_trend | 2304 | 2293 | -10% | -1% | 2268 | -14% | -3% | 2180 | -20% | -6% | 11% of 2293 | +40216% |
| soltracker | 2841 | 2821 | -15% | -49% | 2754 | -26% | -60% | 2499 | -38% | -64% | 15% of 2824 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6092 | 6050 | -12% | -11% | 5921 | -22% | -39% | 5454 | -30% | -51% | 17% of 6057 | +15463% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1693 | 1684 | -5% | -2% | 1641 | -29% | -22% | 1508 | -30% | -32% | 19% of 1685 | +55572% |
| pass | 4399 | 4366 | -15% | -19% | 4280 | -19% | -43% | 3946 | -30% | -52% | 16% of 4372 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3630 | 3601 | -16% | -47% | 3501 | -27% | -59% | 3149 | -39% | -64% | 17% of 3605 | +107% |
| yes | 2462 | 2449 | -7% | -0% | 2420 | -14% | -3% | 2305 | -18% | -6% | 16% of 2452 | +37691% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3774 | 3743 | -14% | -40% | 3639 | -27% | -56% | 3260 | -37% | -61% | 20% of 3750 | +103% |
| yes | 2304 | 2293 | -10% | -1% | 2268 | -14% | -3% | 2180 | -20% | -6% | 11% of 2293 | +40216% |
