# Coin tracker

Updated 2026-12-02 22:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3136 (each once, at first sight)
- Scam filter: 2197 pass, 939 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 424 | 406 | -3% | -30% | 367 | -44% | -62% | 270 | -44% | -66% | 33% of 410 | +91% |
| jup_trend | 1565 | 1547 | -8% | -0% | 1487 | -11% | -2% | 1278 | -12% | -2% | 8% of 1547 | +61308% |
| soltracker | 1245 | 1224 | -10% | -48% | 1119 | -11% | -59% | 820 | -38% | -62% | 12% of 1224 | +134% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3136 | 3083 | -9% | -4% | 2885 | -14% | -16% | 2303 | -24% | -21% | 12% of 3087 | +31659% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 939 | 927 | +1% | -1% | 879 | -20% | -3% | 720 | -17% | -5% | 15% of 927 | +103742% |
| pass | 2197 | 2156 | -13% | -8% | 2006 | -11% | -25% | 1583 | -27% | -34% | 11% of 2160 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1554 | 1525 | -12% | -50% | 1387 | -18% | -60% | 1022 | -40% | -64% | 15% of 1526 | +123% |
| yes | 1582 | 1558 | -6% | -0% | 1498 | -9% | -2% | 1281 | -10% | -1% | 10% of 1561 | +60858% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1571 | 1536 | -10% | -46% | 1398 | -17% | -58% | 1025 | -38% | -62% | 17% of 1540 | +123% |
| yes | 1565 | 1547 | -8% | -0% | 1487 | -11% | -2% | 1278 | -12% | -2% | 8% of 1547 | +61308% |
