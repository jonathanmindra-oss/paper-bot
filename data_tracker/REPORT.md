# Coin tracker

Updated 2026-12-06 19:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6138 (each once, at first sight)
- Scam filter: 4430 pass, 1708 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1115 | 1105 | -10% | -10% | 1057 | -33% | -34% | 927 | -39% | -47% | 35% of 1109 | +67% |
| jup_trend | 2317 | 2306 | -10% | -1% | 2273 | -14% | -3% | 2197 | -20% | -6% | 11% of 2306 | +40128% |
| soltracker | 2867 | 2847 | -15% | -49% | 2777 | -27% | -60% | 2523 | -38% | -64% | 15% of 2850 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6138 | 6100 | -12% | -11% | 5956 | -22% | -39% | 5510 | -30% | -51% | 17% of 6107 | +15373% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1708 | 1697 | -6% | -2% | 1654 | -29% | -22% | 1520 | -30% | -33% | 19% of 1698 | +55138% |
| pass | 4430 | 4403 | -15% | -19% | 4302 | -19% | -43% | 3990 | -30% | -52% | 16% of 4409 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3665 | 3637 | -16% | -47% | 3534 | -28% | -59% | 3188 | -39% | -64% | 17% of 3641 | +108% |
| yes | 2473 | 2463 | -7% | -0% | 2422 | -14% | -3% | 2322 | -17% | -6% | 16% of 2466 | +37660% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3807 | 3780 | -14% | -40% | 3669 | -27% | -56% | 3299 | -37% | -61% | 20% of 3787 | +104% |
| yes | 2317 | 2306 | -10% | -1% | 2273 | -14% | -3% | 2197 | -20% | -6% | 11% of 2306 | +40128% |
