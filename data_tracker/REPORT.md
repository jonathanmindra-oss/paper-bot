# Coin tracker

Updated 2026-11-30 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 336 (each once, at first sight)
- Scam filter: 199 pass, 137 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 20 | 5 | -38% | -22% | 0 | - | - | 0 | - | - | 14% of 7 | - |
| jup_trend | 238 | 103 | -0% | +0% | 0 | - | - | 0 | - | - | 0% of 103 | - |
| soltracker | 82 | 54 | +32% | -2% | 0 | - | - | 0 | - | - | 4% of 54 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 336 | 161 | +9% | -0% | 0 | - | - | 0 | - | - | 2% of 163 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 137 | 65 | +31% | +0% | 0 | - | - | 0 | - | - | 3% of 65 | - |
| pass | 199 | 96 | -5% | -0% | 0 | - | - | 0 | - | - | 1% of 98 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 93 | 57 | +27% | -3% | 0 | - | - | 0 | - | - | 5% of 58 | - |
| yes | 243 | 104 | -1% | +0% | 0 | - | - | 0 | - | - | 0% of 105 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 98 | 58 | +26% | -3% | 0 | - | - | 0 | - | - | 5% of 60 | - |
| yes | 238 | 103 | -0% | +0% | 0 | - | - | 0 | - | - | 0% of 103 | - |
