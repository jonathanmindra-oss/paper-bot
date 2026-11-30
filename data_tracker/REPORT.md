# Coin tracker

Updated 2026-11-30 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 425 (each once, at first sight)
- Scam filter: 262 pass, 163 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 27 | 17 | -29% | -14% | 0 | - | - | 0 | - | - | 16% of 19 | - |
| jup_trend | 309 | 225 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 225 | - |
| soltracker | 93 | 67 | +19% | -3% | 0 | - | - | 0 | - | - | 10% of 67 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 425 | 305 | +2% | -0% | 0 | - | - | 0 | - | - | 3% of 307 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 163 | 127 | +13% | -0% | 0 | - | - | 0 | - | - | 5% of 127 | - |
| pass | 262 | 178 | -6% | -0% | 0 | - | - | 0 | - | - | 2% of 180 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 109 | 77 | +10% | -6% | 0 | - | - | 0 | - | - | 12% of 78 | - |
| yes | 316 | 228 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 229 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 116 | 80 | +11% | -5% | 0 | - | - | 0 | - | - | 11% of 82 | - |
| yes | 309 | 225 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 225 | - |
