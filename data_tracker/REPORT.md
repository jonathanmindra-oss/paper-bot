# Coin tracker

Updated 2026-11-30 04:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 345 (each once, at first sight)
- Scam filter: 203 pass, 142 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 20 | 8 | -17% | -7% | 0 | - | - | 0 | - | - | 10% of 10 | - |
| jup_trend | 247 | 123 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 123 | - |
| soltracker | 82 | 54 | +32% | -2% | 0 | - | - | 0 | - | - | 4% of 54 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 345 | 182 | +8% | +0% | 0 | - | - | 0 | - | - | 2% of 184 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 142 | 75 | +27% | +0% | 0 | - | - | 0 | - | - | 3% of 75 | - |
| pass | 203 | 107 | -4% | -0% | 0 | - | - | 0 | - | - | 1% of 109 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 93 | 57 | +27% | -3% | 0 | - | - | 0 | - | - | 5% of 58 | - |
| yes | 252 | 125 | -0% | +0% | 0 | - | - | 0 | - | - | 0% of 126 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 98 | 59 | +26% | -3% | 0 | - | - | 0 | - | - | 5% of 61 | - |
| yes | 247 | 123 | +0% | +0% | 0 | - | - | 0 | - | - | 0% of 123 | - |
