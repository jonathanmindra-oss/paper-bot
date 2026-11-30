# Coin tracker

Updated 2026-11-30 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1215 (each once, at first sight)
- Scam filter: 796 pass, 419 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 99 | 93 | -26% | -20% | 64 | -43% | -44% | 0 | - | - | 29% of 95 | +53% |
| jup_trend | 794 | 777 | -1% | -0% | 603 | -4% | -1% | 0 | - | - | 1% of 777 | +151132% |
| soltracker | 338 | 305 | -13% | -45% | 207 | -25% | -58% | 0 | - | - | 11% of 305 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1215 | 1160 | -6% | -1% | 863 | -11% | -2% | 0 | - | - | 6% of 1162 | +105624% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 419 | 405 | +2% | -0% | 312 | -9% | -1% | 0 | - | - | 9% of 405 | +292116% |
| pass | 796 | 755 | -10% | -2% | 551 | -13% | -4% | 0 | - | - | 4% of 757 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 403 | 364 | -17% | -46% | 246 | -28% | -58% | 0 | - | - | 12% of 365 | +81% |
| yes | 812 | 796 | -1% | -0% | 617 | -4% | -1% | 0 | - | - | 3% of 797 | +147705% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 421 | 383 | -16% | -42% | 260 | -28% | -57% | 0 | - | - | 16% of 385 | +81% |
| yes | 794 | 777 | -1% | -0% | 603 | -4% | -1% | 0 | - | - | 1% of 777 | +151132% |
