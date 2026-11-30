# Coin tracker

Updated 2026-11-30 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 506 (each once, at first sight)
- Scam filter: 320 pass, 186 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 33 | 24 | -6% | -7% | 0 | - | - | 0 | - | - | 19% of 26 | - |
| jup_trend | 372 | 286 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 286 | - |
| soltracker | 106 | 93 | +18% | -6% | 0 | - | - | 0 | - | - | 10% of 93 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 506 | 399 | +3% | -0% | 0 | - | - | 0 | - | - | 3% of 401 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 186 | 157 | +12% | -0% | 0 | - | - | 0 | - | - | 4% of 157 | - |
| pass | 320 | 242 | -3% | -0% | 0 | - | - | 0 | - | - | 3% of 244 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 126 | 107 | +9% | -8% | 0 | - | - | 0 | - | - | 12% of 108 | - |
| yes | 380 | 292 | +1% | -0% | 0 | - | - | 0 | - | - | 0% of 293 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 134 | 113 | +14% | -6% | 0 | - | - | 0 | - | - | 11% of 115 | - |
| yes | 372 | 286 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 286 | - |
