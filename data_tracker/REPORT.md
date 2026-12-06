# Coin tracker

Updated 2026-12-06 19:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6129 (each once, at first sight)
- Scam filter: 4424 pass, 1705 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1113 | 1103 | -9% | -10% | 1057 | -33% | -34% | 922 | -39% | -46% | 35% of 1107 | +67% |
| jup_trend | 2315 | 2305 | -10% | -1% | 2273 | -14% | -3% | 2192 | -20% | -6% | 11% of 2305 | +40128% |
| soltracker | 2860 | 2838 | -15% | -49% | 2771 | -27% | -60% | 2523 | -38% | -64% | 15% of 2841 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6129 | 6089 | -12% | -11% | 5950 | -22% | -39% | 5500 | -30% | -51% | 17% of 6096 | +15389% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1705 | 1693 | -6% | -2% | 1653 | -30% | -22% | 1519 | -30% | -33% | 19% of 1694 | +55171% |
| pass | 4424 | 4396 | -15% | -19% | 4297 | -19% | -43% | 3981 | -30% | -52% | 16% of 4402 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3658 | 3628 | -16% | -47% | 3528 | -28% | -59% | 3185 | -39% | -64% | 17% of 3632 | +108% |
| yes | 2471 | 2461 | -7% | -0% | 2422 | -14% | -3% | 2315 | -17% | -6% | 16% of 2464 | +37660% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3800 | 3770 | -14% | -40% | 3663 | -27% | -56% | 3294 | -37% | -61% | 20% of 3777 | +104% |
| yes | 2315 | 2305 | -10% | -1% | 2273 | -14% | -3% | 2192 | -20% | -6% | 11% of 2305 | +40128% |
