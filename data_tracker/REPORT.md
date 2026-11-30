# Coin tracker

Updated 2026-11-30 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1162 (each once, at first sight)
- Scam filter: 757 pass, 405 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 95 | 90 | -26% | -21% | 54 | -39% | -30% | 0 | - | - | 29% of 92 | +51% |
| jup_trend | 777 | 752 | -1% | -0% | 570 | -3% | -1% | 0 | - | - | 1% of 752 | +159881% |
| soltracker | 305 | 279 | -10% | -42% | 185 | -21% | -55% | 0 | - | - | 11% of 279 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1162 | 1108 | -5% | -1% | 800 | -10% | -2% | 0 | - | - | 6% of 1110 | +113937% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 405 | 392 | +2% | -0% | 286 | -6% | -1% | 0 | - | - | 9% of 392 | +318663% |
| pass | 757 | 716 | -9% | -1% | 514 | -12% | -3% | 0 | - | - | 4% of 718 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 365 | 335 | -15% | -44% | 217 | -25% | -56% | 0 | - | - | 12% of 336 | +78% |
| yes | 797 | 773 | -0% | -0% | 583 | -4% | -1% | 0 | - | - | 3% of 774 | +156317% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 385 | 356 | -14% | -39% | 230 | -25% | -54% | 0 | - | - | 16% of 358 | +77% |
| yes | 777 | 752 | -1% | -0% | 570 | -3% | -1% | 0 | - | - | 1% of 752 | +159881% |
