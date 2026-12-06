# Coin tracker

Updated 2026-12-06 21:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6170 (each once, at first sight)
- Scam filter: 4450 pass, 1720 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1117 | 1112 | -9% | -10% | 1066 | -33% | -34% | 934 | -38% | -47% | 35% of 1116 | +69% |
| jup_trend | 2325 | 2318 | -10% | -1% | 2282 | -15% | -3% | 2203 | -20% | -6% | 12% of 2318 | +39970% |
| soltracker | 2889 | 2864 | -15% | -49% | 2794 | -27% | -60% | 2547 | -38% | -64% | 15% of 2867 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6170 | 6133 | -12% | -12% | 5991 | -22% | -39% | 5545 | -30% | -51% | 17% of 6140 | +15284% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1720 | 1708 | -6% | -2% | 1664 | -30% | -22% | 1528 | -30% | -33% | 19% of 1709 | +54807% |
| pass | 4450 | 4425 | -15% | -19% | 4327 | -19% | -43% | 4017 | -30% | -52% | 16% of 4431 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3690 | 3661 | -16% | -47% | 3558 | -28% | -59% | 3215 | -39% | -64% | 17% of 3665 | +108% |
| yes | 2480 | 2472 | -7% | -0% | 2433 | -14% | -3% | 2330 | -17% | -6% | 17% of 2475 | +37490% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3831 | 3801 | -14% | -40% | 3695 | -27% | -56% | 3328 | -37% | -61% | 20% of 3808 | +104% |
| yes | 2325 | 2318 | -10% | -1% | 2282 | -15% | -3% | 2203 | -20% | -6% | 12% of 2318 | +39970% |
