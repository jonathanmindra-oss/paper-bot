# Coin tracker

Updated 2026-11-30 12:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 892 (each once, at first sight)
- Scam filter: 570 pass, 322 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 72 | 59 | -26% | -19% | 31 | -31% | -19% | 0 | - | - | 30% of 61 | +58% |
| jup_trend | 619 | 576 | -1% | -0% | 363 | -3% | -1% | 0 | - | - | 1% of 576 | +251047% |
| soltracker | 213 | 198 | -3% | -35% | 106 | -6% | -48% | 0 | - | - | 11% of 198 | +94% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 892 | 823 | -3% | -1% | 495 | -5% | -2% | 0 | - | - | 5% of 825 | +184124% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 322 | 297 | +4% | -0% | 184 | -0% | -1% | 0 | - | - | 8% of 297 | +495294% |
| pass | 570 | 526 | -7% | -1% | 311 | -8% | -2% | 0 | - | - | 3% of 528 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 257 | 233 | -9% | -37% | 124 | -12% | -51% | 0 | - | - | 12% of 234 | +89% |
| yes | 635 | 590 | -1% | -0% | 371 | -2% | -1% | 0 | - | - | 2% of 591 | +245635% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 273 | 247 | -8% | -32% | 132 | -10% | -45% | 0 | - | - | 15% of 249 | +88% |
| yes | 619 | 576 | -1% | -0% | 363 | -3% | -1% | 0 | - | - | 1% of 576 | +251047% |
