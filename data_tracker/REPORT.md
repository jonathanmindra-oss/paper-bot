# Coin tracker

Updated 2026-11-30 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1451 (each once, at first sight)
- Scam filter: 960 pass, 491 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 130 | 119 | -27% | -25% | 92 | -46% | -53% | 0 | - | - | 28% of 121 | +47% |
| jup_trend | 914 | 899 | -3% | -0% | 772 | -3% | -1% | 0 | - | - | 2% of 899 | +118053% |
| soltracker | 442 | 420 | -18% | -44% | 305 | -32% | -59% | 0 | - | - | 11% of 420 | +78% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1451 | 1409 | -9% | -1% | 1155 | -14% | -3% | 0 | - | - | 7% of 1411 | +78930% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 491 | 482 | -1% | -0% | 403 | -10% | -1% | 0 | - | - | 9% of 482 | +226163% |
| pass | 960 | 927 | -13% | -2% | 752 | -16% | -5% | 0 | - | - | 5% of 929 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 530 | 502 | -22% | -46% | 364 | -34% | -60% | 0 | - | - | 12% of 503 | +75% |
| yes | 921 | 907 | -2% | -0% | 791 | -5% | -1% | 0 | - | - | 4% of 908 | +115217% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 537 | 510 | -20% | -42% | 383 | -35% | -59% | 0 | - | - | 15% of 512 | +72% |
| yes | 914 | 899 | -3% | -0% | 772 | -3% | -1% | 0 | - | - | 2% of 899 | +118053% |
