# Coin tracker

Updated 2026-11-30 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 357 (each once, at first sight)
- Scam filter: 213 pass, 144 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 20 | 11 | -20% | -11% | 0 | - | - | 0 | - | - | 8% of 13 | - |
| jup_trend | 259 | 133 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 133 | - |
| soltracker | 82 | 54 | +32% | -2% | 0 | - | - | 0 | - | - | 6% of 54 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 357 | 195 | +7% | +0% | 0 | - | - | 0 | - | - | 2% of 197 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 144 | 80 | +25% | +0% | 0 | - | - | 0 | - | - | 4% of 80 | - |
| pass | 213 | 115 | -5% | -0% | 0 | - | - | 0 | - | - | 1% of 117 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 93 | 58 | +25% | -3% | 0 | - | - | 0 | - | - | 7% of 59 | - |
| yes | 264 | 137 | -0% | +0% | 0 | - | - | 0 | - | - | 0% of 138 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 98 | 62 | +23% | -3% | 0 | - | - | 0 | - | - | 6% of 64 | - |
| yes | 259 | 133 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 133 | - |
