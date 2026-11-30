# Coin tracker

Updated 2026-11-30 12:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 869 (each once, at first sight)
- Scam filter: 556 pass, 313 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 68 | 55 | -24% | -19% | 28 | -32% | -22% | 0 | - | - | 28% of 57 | +63% |
| jup_trend | 605 | 573 | -1% | -0% | 339 | -3% | -1% | 0 | - | - | 1% of 573 | +268820% |
| soltracker | 207 | 198 | -3% | -35% | 99 | -3% | -46% | 0 | - | - | 11% of 198 | +99% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 869 | 817 | -3% | -1% | 462 | -4% | -1% | 0 | - | - | 5% of 819 | +197275% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 313 | 296 | +4% | -0% | 172 | +2% | -1% | 0 | - | - | 8% of 296 | +529849% |
| pass | 556 | 521 | -7% | -1% | 290 | -8% | -2% | 0 | - | - | 3% of 523 | +25% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 249 | 230 | -9% | -38% | 116 | -10% | -49% | 0 | - | - | 12% of 231 | +93% |
| yes | 620 | 587 | -0% | -0% | 346 | -3% | -1% | 0 | - | - | 2% of 588 | +263383% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 264 | 244 | -8% | -33% | 123 | -8% | -36% | 0 | - | - | 15% of 246 | +93% |
| yes | 605 | 573 | -1% | -0% | 339 | -3% | -1% | 0 | - | - | 1% of 573 | +268820% |
