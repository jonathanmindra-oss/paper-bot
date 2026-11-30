# Coin tracker

Updated 2026-11-30 08:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 623 (each once, at first sight)
- Scam filter: 398 pass, 225 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 44 | 37 | -11% | -11% | 0 | - | - | 0 | - | - | 18% of 39 | - |
| jup_trend | 455 | 398 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 398 | - |
| soltracker | 132 | 124 | +5% | -18% | 0 | - | - | 0 | - | - | 11% of 124 | - |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 623 | 552 | -0% | -0% | 0 | - | - | 0 | - | - | 4% of 554 | - |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 225 | 204 | +8% | -0% | 0 | - | - | 0 | - | - | 6% of 204 | - |
| pass | 398 | 348 | -5% | -1% | 0 | - | - | 0 | - | - | 3% of 350 | - |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 157 | 146 | -3% | -23% | 0 | - | - | 0 | - | - | 13% of 147 | - |
| yes | 466 | 406 | +1% | -0% | 0 | - | - | 0 | - | - | 0% of 407 | - |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 168 | 154 | +1% | -17% | 0 | - | - | 0 | - | - | 13% of 156 | - |
| yes | 455 | 398 | -1% | -0% | 0 | - | - | 0 | - | - | 0% of 398 | - |
