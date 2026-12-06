# Coin tracker

Updated 2026-12-06 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6140 (each once, at first sight)
- Scam filter: 4431 pass, 1709 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1116 | 1107 | -9% | -10% | 1058 | -33% | -34% | 928 | -38% | -47% | 35% of 1111 | +67% |
| jup_trend | 2318 | 2307 | -10% | -1% | 2276 | -15% | -3% | 2198 | -20% | -6% | 11% of 2307 | +40075% |
| soltracker | 2867 | 2847 | -15% | -49% | 2777 | -27% | -60% | 2531 | -38% | -64% | 15% of 2850 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6140 | 6103 | -12% | -12% | 5960 | -22% | -39% | 5520 | -30% | -51% | 17% of 6110 | +15363% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1709 | 1698 | -6% | -2% | 1655 | -30% | -22% | 1521 | -30% | -33% | 19% of 1699 | +55104% |
| pass | 4431 | 4405 | -15% | -19% | 4305 | -19% | -43% | 3999 | -30% | -52% | 16% of 4411 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3665 | 3639 | -16% | -47% | 3535 | -28% | -59% | 3197 | -39% | -64% | 17% of 3643 | +108% |
| yes | 2475 | 2464 | -7% | -0% | 2425 | -14% | -3% | 2323 | -17% | -6% | 16% of 2467 | +37613% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3808 | 3782 | -14% | -40% | 3670 | -27% | -56% | 3308 | -37% | -61% | 20% of 3789 | +104% |
| yes | 2318 | 2307 | -10% | -1% | 2276 | -15% | -3% | 2198 | -20% | -6% | 11% of 2307 | +40075% |
