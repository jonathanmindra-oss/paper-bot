# Coin tracker

Updated 2026-11-30 06:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 515 (each once, at first sight)
- Scam filter: 324 pass, 191 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 34 | 25 | -9% | -11% | 0 | - | - | 0 | - | - | 22% of 27 | - |
| jup_trend | 381 | 309 | -0% | -0% | 0 | - | - | 0 | - | - | 0% of 309 | - |
| soltracker | 106 | 93 | +18% | -6% | 0 | - | - | 0 | - | - | 10% of 93 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 515 | 423 | +3% | -0% | 0 | - | - | 0 | - | - | 4% of 425 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 191 | 163 | +12% | -0% | 0 | - | - | 0 | - | - | 5% of 163 | - |
| pass | 324 | 260 | -2% | -0% | 0 | - | - | 0 | - | - | 3% of 262 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 126 | 108 | +8% | -8% | 0 | - | - | 0 | - | - | 12% of 109 | - |
| yes | 389 | 315 | +2% | -0% | 0 | - | - | 0 | - | - | 1% of 316 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 134 | 114 | +13% | -7% | 0 | - | - | 0 | - | - | 12% of 116 | - |
| yes | 381 | 309 | -0% | -0% | 0 | - | - | 0 | - | - | 0% of 309 | - |
