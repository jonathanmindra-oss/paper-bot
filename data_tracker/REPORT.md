# Coin tracker

Updated 2026-11-30 05:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 395 (each once, at first sight)
- Scam filter: 240 pass, 155 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 25 | 13 | -18% | -11% | 0 | - | - | 0 | - | - | 13% of 15 | - |
| jup_trend | 281 | 171 | -1% | +0% | 0 | - | - | 0 | - | - | 1% of 171 | - |
| soltracker | 93 | 67 | +19% | -3% | 0 | - | - | 0 | - | - | 10% of 67 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 395 | 247 | +4% | -0% | 0 | - | - | 0 | - | - | 4% of 249 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 155 | 106 | +17% | +0% | 0 | - | - | 0 | - | - | 5% of 106 | - |
| pass | 240 | 141 | -7% | -0% | 0 | - | - | 0 | - | - | 3% of 143 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 108 | 74 | +12% | -5% | 0 | - | - | 0 | - | - | 12% of 75 | - |
| yes | 287 | 173 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 174 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 114 | 76 | +15% | -3% | 0 | - | - | 0 | - | - | 10% of 78 | - |
| yes | 281 | 171 | -1% | +0% | 0 | - | - | 0 | - | - | 1% of 171 | - |
