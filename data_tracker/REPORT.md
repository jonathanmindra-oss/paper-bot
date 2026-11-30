# Coin tracker

Updated 2026-11-30 07:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 560 (each once, at first sight)
- Scam filter: 354 pass, 206 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 39 | 31 | -10% | -11% | 0 | - | - | 0 | - | - | 18% of 33 | - |
| jup_trend | 404 | 368 | -0% | -0% | 0 | - | - | 0 | - | - | 0% of 368 | - |
| soltracker | 124 | 106 | +12% | -11% | 0 | - | - | 0 | - | - | 10% of 106 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 560 | 500 | +2% | -0% | 0 | - | - | 0 | - | - | 3% of 502 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 206 | 185 | +9% | -0% | 0 | - | - | 0 | - | - | 5% of 185 | - |
| pass | 354 | 315 | -3% | -1% | 0 | - | - | 0 | - | - | 3% of 317 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 147 | 124 | +3% | -14% | 0 | - | - | 0 | - | - | 12% of 125 | - |
| yes | 413 | 376 | +1% | -0% | 0 | - | - | 0 | - | - | 1% of 377 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 156 | 132 | +8% | -11% | 0 | - | - | 0 | - | - | 12% of 134 | - |
| yes | 404 | 368 | -0% | -0% | 0 | - | - | 0 | - | - | 0% of 368 | - |
