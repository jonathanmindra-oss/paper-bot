# Coin tracker

Updated 2026-12-07 00:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6291 (each once, at first sight)
- Scam filter: 4549 pass, 1742 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1134 | 1127 | -9% | -10% | 1103 | -34% | -36% | 957 | -39% | -47% | 35% of 1131 | +69% |
| jup_trend | 2362 | 2352 | -10% | -1% | 2305 | -15% | -3% | 2227 | -20% | -6% | 12% of 2352 | +39571% |
| soltracker | 2958 | 2939 | -15% | -49% | 2839 | -27% | -60% | 2605 | -39% | -64% | 15% of 2942 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6291 | 6255 | -12% | -12% | 6090 | -23% | -40% | 5648 | -30% | -51% | 17% of 6262 | +15037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1742 | 1736 | -5% | -2% | 1693 | -30% | -23% | 1556 | -30% | -34% | 20% of 1737 | +53870% |
| pass | 4549 | 4519 | -15% | -20% | 4397 | -20% | -44% | 4092 | -30% | -53% | 16% of 4525 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3781 | 3758 | -16% | -47% | 3629 | -28% | -59% | 3290 | -39% | -64% | 17% of 3762 | +107% |
| yes | 2510 | 2497 | -7% | -0% | 2461 | -15% | -3% | 2358 | -18% | -6% | 17% of 2500 | +37064% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3915 | 3889 | -14% | -40% | 3771 | -27% | -56% | 3407 | -37% | -61% | 20% of 3896 | +104% |
| yes | 2362 | 2352 | -10% | -1% | 2305 | -15% | -3% | 2227 | -20% | -6% | 12% of 2352 | +39571% |
