# Coin tracker

Updated 2026-11-30 07:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 575 (each once, at first sight)
- Scam filter: 362 pass, 213 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 40 | 34 | -13% | -11% | 0 | - | - | 0 | - | - | 19% of 36 | - |
| jup_trend | 418 | 383 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 383 | - |
| soltracker | 124 | 115 | +7% | -16% | 0 | - | - | 0 | - | - | 11% of 115 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 575 | 526 | +0% | -0% | 0 | - | - | 0 | - | - | 4% of 528 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 213 | 195 | +8% | -0% | 0 | - | - | 0 | - | - | 6% of 195 | - |
| pass | 362 | 331 | -4% | -1% | 0 | - | - | 0 | - | - | 2% of 333 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 147 | 136 | -1% | -25% | 0 | - | - | 0 | - | - | 13% of 137 | - |
| yes | 428 | 390 | +1% | -0% | 0 | - | - | 0 | - | - | 1% of 391 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 157 | 143 | +3% | -16% | 0 | - | - | 0 | - | - | 13% of 145 | - |
| yes | 418 | 383 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 383 | - |
