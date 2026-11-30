# Coin tracker

Updated 2026-11-30 07:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 538 (each once, at first sight)
- Scam filter: 339 pass, 199 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 38 | 29 | -9% | -11% | 0 | - | - | 0 | - | - | 19% of 31 | - |
| jup_trend | 391 | 344 | -0% | -0% | 0 | - | - | 0 | - | - | 0% of 344 | - |
| soltracker | 115 | 99 | +15% | -8% | 0 | - | - | 0 | - | - | 10% of 99 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 538 | 468 | +3% | -0% | 0 | - | - | 0 | - | - | 3% of 470 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 199 | 174 | +11% | -0% | 0 | - | - | 0 | - | - | 5% of 174 | - |
| pass | 339 | 294 | -3% | -1% | 0 | - | - | 0 | - | - | 3% of 296 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 137 | 116 | +6% | -11% | 0 | - | - | 0 | - | - | 12% of 117 | - |
| yes | 401 | 352 | +2% | -0% | 0 | - | - | 0 | - | - | 1% of 353 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 147 | 124 | +11% | -8% | 0 | - | - | 0 | - | - | 12% of 126 | - |
| yes | 391 | 344 | -0% | -0% | 0 | - | - | 0 | - | - | 0% of 344 | - |
