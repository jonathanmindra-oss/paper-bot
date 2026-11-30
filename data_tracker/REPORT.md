# Coin tracker

Updated 2026-11-30 06:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 502 (each once, at first sight)
- Scam filter: 317 pass, 185 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 33 | 23 | -6% | -11% | 0 | - | - | 0 | - | - | 20% of 25 | - |
| jup_trend | 368 | 281 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 281 | - |
| soltracker | 106 | 93 | +18% | -6% | 0 | - | - | 0 | - | - | 10% of 93 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 502 | 393 | +3% | -0% | 0 | - | - | 0 | - | - | 4% of 395 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 185 | 155 | +12% | -0% | 0 | - | - | 0 | - | - | 5% of 155 | - |
| pass | 317 | 238 | -3% | -1% | 0 | - | - | 0 | - | - | 3% of 240 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 125 | 107 | +9% | -8% | 0 | - | - | 0 | - | - | 12% of 108 | - |
| yes | 377 | 286 | +1% | -0% | 0 | - | - | 0 | - | - | 0% of 287 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 134 | 112 | +14% | -7% | 0 | - | - | 0 | - | - | 11% of 114 | - |
| yes | 368 | 281 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 281 | - |
