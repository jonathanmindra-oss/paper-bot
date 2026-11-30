# Coin tracker

Updated 2026-11-30 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 448 (each once, at first sight)
- Scam filter: 278 pass, 170 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 30 | 18 | -27% | -12% | 0 | - | - | 0 | - | - | 15% of 20 | - |
| jup_trend | 323 | 247 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 247 | - |
| soltracker | 99 | 82 | +8% | -7% | 0 | - | - | 0 | - | - | 11% of 82 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 448 | 343 | -1% | -0% | 0 | - | - | 0 | - | - | 3% of 345 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 170 | 142 | +9% | -0% | 0 | - | - | 0 | - | - | 5% of 142 | - |
| pass | 278 | 201 | -8% | -1% | 0 | - | - | 0 | - | - | 2% of 203 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 116 | 92 | +1% | -9% | 0 | - | - | 0 | - | - | 12% of 93 | - |
| yes | 332 | 251 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 252 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 125 | 96 | +2% | -8% | 0 | - | - | 0 | - | - | 11% of 98 | - |
| yes | 323 | 247 | -2% | -0% | 0 | - | - | 0 | - | - | 0% of 247 | - |
