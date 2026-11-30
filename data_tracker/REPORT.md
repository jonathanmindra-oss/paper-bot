# Coin tracker

Updated 2026-11-30 04:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 316 (each once, at first sight)
- Scam filter: 185 pass, 131 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 20 | 3 | -42% | -22% | 0 | - | - | 0 | - | - | 25% of 4 | - |
| jup_trend | 233 | 63 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 63 | - |
| soltracker | 67 | 54 | +32% | -2% | 0 | - | - | 0 | - | - | 4% of 54 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 316 | 119 | +13% | +0% | 0 | - | - | 0 | - | - | 2% of 120 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 131 | 50 | +40% | +0% | 0 | - | - | 0 | - | - | 4% of 50 | - |
| pass | 185 | 69 | -6% | -0% | 0 | - | - | 0 | - | - | 1% of 70 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 78 | 56 | +29% | -2% | 0 | - | - | 0 | - | - | 5% of 57 | - |
| yes | 238 | 63 | -0% | +0% | 0 | - | - | 0 | - | - | 0% of 63 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 83 | 56 | +28% | -3% | 0 | - | - | 0 | - | - | 5% of 57 | - |
| yes | 233 | 63 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 63 | - |
