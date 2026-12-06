# Coin tracker

Updated 2026-12-06 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6159 (each once, at first sight)
- Scam filter: 4440 pass, 1719 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1117 | 1108 | -9% | -10% | 1062 | -33% | -34% | 932 | -38% | -47% | 35% of 1112 | +68% |
| jup_trend | 2323 | 2313 | -10% | -1% | 2280 | -15% | -3% | 2199 | -20% | -6% | 12% of 2313 | +40005% |
| soltracker | 2880 | 2857 | -15% | -49% | 2785 | -27% | -60% | 2535 | -38% | -64% | 15% of 2860 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6159 | 6119 | -12% | -12% | 5976 | -22% | -39% | 5528 | -30% | -51% | 17% of 6126 | +15322% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1719 | 1704 | -6% | -2% | 1661 | -30% | -22% | 1522 | -30% | -33% | 19% of 1705 | +54906% |
| pass | 4440 | 4415 | -15% | -19% | 4315 | -19% | -43% | 4006 | -30% | -52% | 16% of 4421 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3681 | 3653 | -16% | -47% | 3545 | -28% | -59% | 3202 | -39% | -64% | 17% of 3657 | +108% |
| yes | 2478 | 2466 | -7% | -0% | 2431 | -14% | -3% | 2326 | -18% | -6% | 17% of 2469 | +37521% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3822 | 3792 | -14% | -40% | 3682 | -27% | -56% | 3315 | -37% | -61% | 20% of 3799 | +104% |
| yes | 2323 | 2313 | -10% | -1% | 2280 | -15% | -3% | 2199 | -20% | -6% | 12% of 2313 | +40005% |
