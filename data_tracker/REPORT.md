# Coin tracker

Updated 2026-11-30 05:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 401 (each once, at first sight)
- Scam filter: 244 pass, 157 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 26 | 14 | -23% | -12% | 0 | - | - | 0 | - | - | 12% of 16 | - |
| jup_trend | 286 | 190 | -1% | -0% | 0 | - | - | 0 | - | - | 1% of 190 | - |
| soltracker | 93 | 67 | +19% | -3% | 0 | - | - | 0 | - | - | 10% of 67 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 401 | 267 | +3% | -0% | 0 | - | - | 0 | - | - | 3% of 269 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 157 | 115 | +16% | +0% | 0 | - | - | 0 | - | - | 4% of 115 | - |
| pass | 244 | 152 | -7% | -0% | 0 | - | - | 0 | - | - | 3% of 154 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 108 | 75 | +11% | -6% | 0 | - | - | 0 | - | - | 12% of 76 | - |
| yes | 293 | 192 | -0% | -0% | 0 | - | - | 0 | - | - | 0% of 193 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 115 | 77 | +13% | -3% | 0 | - | - | 0 | - | - | 10% of 79 | - |
| yes | 286 | 190 | -1% | -0% | 0 | - | - | 0 | - | - | 1% of 190 | - |
