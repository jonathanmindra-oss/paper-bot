# Coin tracker

Updated 2026-12-06 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6143 (each once, at first sight)
- Scam filter: 4432 pass, 1711 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1116 | 1107 | -9% | -10% | 1060 | -33% | -34% | 930 | -38% | -47% | 35% of 1111 | +68% |
| jup_trend | 2321 | 2312 | -10% | -1% | 2279 | -15% | -3% | 2198 | -20% | -6% | 11% of 2312 | +40022% |
| soltracker | 2867 | 2857 | -15% | -49% | 2777 | -27% | -60% | 2531 | -38% | -64% | 15% of 2860 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6143 | 6117 | -12% | -12% | 5965 | -22% | -39% | 5522 | -30% | -51% | 17% of 6124 | +15350% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1711 | 1703 | -5% | -2% | 1657 | -30% | -22% | 1521 | -30% | -33% | 19% of 1704 | +55038% |
| pass | 4432 | 4414 | -15% | -19% | 4308 | -19% | -43% | 4001 | -30% | -52% | 16% of 4420 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3666 | 3652 | -16% | -47% | 3536 | -28% | -59% | 3198 | -39% | -64% | 17% of 3656 | +108% |
| yes | 2477 | 2465 | -7% | -0% | 2429 | -14% | -3% | 2324 | -18% | -6% | 17% of 2468 | +37552% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3808 | 3791 | -14% | -40% | 3672 | -27% | -56% | 3310 | -37% | -61% | 20% of 3798 | +105% |
| yes | 2321 | 2312 | -10% | -1% | 2279 | -15% | -3% | 2198 | -20% | -6% | 11% of 2312 | +40022% |
