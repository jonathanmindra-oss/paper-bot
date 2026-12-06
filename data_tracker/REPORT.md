# Coin tracker

Updated 2026-12-06 21:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6173 (each once, at first sight)
- Scam filter: 4452 pass, 1721 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1118 | 1112 | -9% | -10% | 1069 | -33% | -34% | 935 | -39% | -47% | 35% of 1116 | +69% |
| jup_trend | 2327 | 2321 | -10% | -1% | 2284 | -15% | -3% | 2206 | -20% | -6% | 12% of 2321 | +39935% |
| soltracker | 2889 | 2864 | -15% | -49% | 2794 | -27% | -60% | 2547 | -38% | -64% | 15% of 2867 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6173 | 6136 | -12% | -12% | 5995 | -22% | -39% | 5549 | -30% | -51% | 17% of 6143 | +15274% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1721 | 1710 | -6% | -2% | 1665 | -30% | -22% | 1529 | -30% | -33% | 19% of 1711 | +54774% |
| pass | 4452 | 4426 | -15% | -19% | 4330 | -19% | -43% | 4020 | -30% | -52% | 16% of 4432 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3692 | 3662 | -16% | -47% | 3561 | -28% | -59% | 3216 | -39% | -64% | 17% of 3666 | +108% |
| yes | 2481 | 2474 | -7% | -0% | 2434 | -14% | -3% | 2333 | -18% | -6% | 17% of 2477 | +37475% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3832 | 3801 | -14% | -40% | 3697 | -27% | -56% | 3329 | -37% | -61% | 20% of 3808 | +104% |
| yes | 2327 | 2321 | -10% | -1% | 2284 | -15% | -3% | 2206 | -20% | -6% | 12% of 2321 | +39935% |
