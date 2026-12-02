# Coin tracker

Updated 2026-12-02 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3149 (each once, at first sight)
- Scam filter: 2208 pass, 941 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 424 | 409 | -3% | -29% | 367 | -44% | -62% | 270 | -44% | -66% | 33% of 413 | +91% |
| jup_trend | 1565 | 1548 | -8% | -0% | 1487 | -11% | -2% | 1279 | -12% | -2% | 8% of 1548 | +61308% |
| soltracker | 1258 | 1236 | -11% | -49% | 1119 | -11% | -59% | 820 | -38% | -62% | 12% of 1236 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3149 | 3099 | -9% | -4% | 2885 | -14% | -16% | 2304 | -24% | -21% | 12% of 3103 | +31659% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 941 | 930 | +0% | -1% | 879 | -20% | -3% | 720 | -17% | -5% | 15% of 930 | +103742% |
| pass | 2208 | 2169 | -13% | -8% | 2006 | -11% | -25% | 1584 | -27% | -34% | 11% of 2173 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1567 | 1539 | -13% | -50% | 1387 | -18% | -60% | 1022 | -40% | -64% | 15% of 1540 | +123% |
| yes | 1582 | 1560 | -6% | -0% | 1498 | -9% | -2% | 1282 | -10% | -1% | 10% of 1563 | +60858% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1584 | 1551 | -10% | -46% | 1398 | -17% | -58% | 1025 | -38% | -62% | 17% of 1555 | +123% |
| yes | 1565 | 1548 | -8% | -0% | 1487 | -11% | -2% | 1279 | -12% | -2% | 8% of 1548 | +61308% |
