# Coin tracker

Updated 2026-11-30 05:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 412 (each once, at first sight)
- Scam filter: 253 pass, 159 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 26 | 16 | -25% | -12% | 0 | - | - | 0 | - | - | 17% of 18 | - |
| jup_trend | 297 | 207 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 207 | - |
| soltracker | 93 | 67 | +19% | -3% | 0 | - | - | 0 | - | - | 10% of 67 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 412 | 286 | +2% | -0% | 0 | - | - | 0 | - | - | 3% of 288 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 159 | 122 | +14% | -0% | 0 | - | - | 0 | - | - | 5% of 122 | - |
| pass | 253 | 164 | -7% | -0% | 0 | - | - | 0 | - | - | 2% of 166 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 108 | 76 | +10% | -7% | 0 | - | - | 0 | - | - | 12% of 77 | - |
| yes | 304 | 210 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 211 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 115 | 79 | +12% | -3% | 0 | - | - | 0 | - | - | 11% of 81 | - |
| yes | 297 | 207 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 207 | - |
