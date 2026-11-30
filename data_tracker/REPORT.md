# Coin tracker

Updated 2026-11-30 04:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 365 (each once, at first sight)
- Scam filter: 219 pass, 146 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 22 | 12 | -26% | -12% | 0 | - | - | 0 | - | - | 14% of 14 | - |
| jup_trend | 265 | 144 | -0% | +0% | 0 | - | - | 0 | - | - | 1% of 144 | - |
| soltracker | 82 | 54 | +32% | -2% | 0 | - | - | 0 | - | - | 6% of 54 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 365 | 206 | +7% | -0% | 0 | - | - | 0 | - | - | 2% of 208 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 146 | 85 | +24% | +0% | 0 | - | - | 0 | - | - | 4% of 85 | - |
| pass | 219 | 121 | -5% | -0% | 0 | - | - | 0 | - | - | 2% of 123 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 95 | 59 | +23% | -3% | 0 | - | - | 0 | - | - | 8% of 60 | - |
| yes | 270 | 147 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 148 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 100 | 62 | +23% | -3% | 0 | - | - | 0 | - | - | 6% of 64 | - |
| yes | 265 | 144 | -0% | +0% | 0 | - | - | 0 | - | - | 1% of 144 | - |
