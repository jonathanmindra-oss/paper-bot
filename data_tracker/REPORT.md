# Coin tracker

Updated 2026-11-30 17:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1213 (each once, at first sight)
- Scam filter: 794 pass, 419 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 98 | 93 | -26% | -20% | 64 | -43% | -44% | 0 | - | - | 29% of 95 | +53% |
| jup_trend | 792 | 777 | -1% | -0% | 595 | -4% | -1% | 0 | - | - | 1% of 777 | +153164% |
| soltracker | 338 | 305 | -13% | -45% | 207 | -25% | -58% | 0 | - | - | 11% of 305 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1213 | 1160 | -6% | -1% | 855 | -11% | -2% | 0 | - | - | 6% of 1162 | +106612% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 419 | 405 | +2% | -0% | 310 | -9% | -1% | 0 | - | - | 9% of 405 | +294000% |
| pass | 794 | 755 | -10% | -2% | 545 | -13% | -3% | 0 | - | - | 4% of 757 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 403 | 364 | -17% | -46% | 246 | -28% | -58% | 0 | - | - | 12% of 365 | +81% |
| yes | 810 | 796 | -1% | -0% | 609 | -4% | -1% | 0 | - | - | 3% of 797 | +149645% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 421 | 383 | -16% | -42% | 260 | -28% | -57% | 0 | - | - | 16% of 385 | +81% |
| yes | 792 | 777 | -1% | -0% | 595 | -4% | -1% | 0 | - | - | 1% of 777 | +153164% |
